"""工作区审计与作品总览：python scripts/workspace_audit.py [--root .] [--logo path]

扫描每个海报项目，生成：
  作品总览.html   —— 根目录，缩略图卡片墙，可搜索/按赛事筛选，点击打开原图
  审计报告.json   —— 每个项目的 LOGO 合规、底稿、核验、亮度、体积、脚本硬编码路径等
审计只读，不修改任何项目文件。
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import html
import io
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

from PIL import Image

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
import poster_kit as kit  # noqa: E402

SKIP_DIRS = {'素材', '核验', '分析素材', '工具依赖', '__pycache__', 'node_modules'}
NON_POSTER = re.compile(r'^(_|\.|assets$|agents$|docs$|references$|scripts$|templates$|海报风格库|技能优化|preview-)')
CHECK_IMG = re.compile(r'检查|放大|蒙版|原像素|手机|用户提供|讲师形象|自然半身|底部文字|未通过|200%|整图')
VARIANT_SUFFIX = re.compile(r'[_-]?(高清|分享|预览|海报)$')
Image.MAX_IMAGE_PIXELS = None


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def walk(project: Path):
    for p in project.rglob('*'):
        if p.is_file() and not (set(p.relative_to(project).parts[:-1]) & SKIP_DIRS):
            yield p


def deliverables(project: Path) -> list[dict]:
    groups: dict[tuple, list[Path]] = {}
    for p in walk(project):
        if p.suffix.lower() in ('.png', '.jpg', '.jpeg') and not CHECK_IMG.search(p.stem):
            groups.setdefault((p.parent, VARIANT_SUFFIX.sub('', p.stem)), []).append(p)
    out = []
    for (_, base), files in groups.items():
        rank = lambda f: ('高清' in f.stem, f.suffix.lower() == '.png', f.stat().st_size)
        best = max(files, key=rank)
        sub = files[0].parent.relative_to(project).as_posix()
        out.append({'title': base if sub == '.' else f'{base} · {sub}', 'file': best, 'variants': sorted(files, key=lambda f: f.name),
                    'mtime': max(f.stat().st_mtime for f in files)})
    return sorted(out, key=lambda d: d['mtime'], reverse=True)


def _has_official_logo(h: Path, logo_b64_head: str, logo_sha: str) -> bool:
    text = h.read_text(encoding='utf-8', errors='ignore')
    if logo_b64_head in text:
        return True
    for ref in re.findall(r'''(?:src=|url\()["']?([^"')>\s]+\.(?:jpg|jpeg|png))''', text, re.I):
        f = (h.parent / ref.replace('%20', ' ')).resolve()
        if f.exists() and sha(f) == logo_sha:
            return True
    return False


def logo_status(project: Path, logo_b64_head: str, logo_sha: str) -> dict:
    htmls = [p for p in walk(project) if p.suffix.lower() == '.html']
    non_tpl = []
    for h in htmls:
        if re.search(r'template|模板', h.stem, re.I):
            continue
        t = h.read_text(encoding='utf-8', errors='ignore')
        if 'src="{{' in t or "url('{{" in t:
            continue
        non_tpl.append(h)
    if not non_tpl:
        return {'status': '无源文件', 'detail': '没有可编辑 HTML，无法自动核对'}
    groups: dict[Path, list[Path]] = {}
    for h in non_tpl:
        groups.setdefault(h.parent, []).append(h)
    ok, bad, superseded = [], [], []
    for _, grp in sorted(groups.items(), key=lambda kv: str(kv[0])):
        latest = max(grp, key=lambda p: p.stat().st_mtime)
        superseded.extend(p.relative_to(project).as_posix() for p in grp if p != latest)
        hit = _has_official_logo(latest, logo_b64_head, logo_sha)
        (ok if hit else bad).append(latest.relative_to(project).as_posix())
    note = f'（另含 {len(superseded)} 个旧版草稿：{"、".join(superseded)}）' if superseded else ''
    if not bad:
        return {'status': '合规', 'detail': f'{len(ok)} 个最新 HTML 均直接置入官方 LOGO 原文件{note}'}
    if ok:
        return {'status': '部分合规', 'detail': '最新 HTML 未检出官方 LOGO：' + '、'.join(bad) + note}
    return {'status': '未检出', 'detail': '最新 HTML 未检出官方 LOGO 原文件（可能使用了裁切/重绘版本）：' + '、'.join(bad) + note}


def dark_ratio(img: Path) -> float:
    with Image.open(img) as im:
        g = im.convert('L')
        g.thumbnail((200, 2000))
        h = g.histogram()
        return round(sum(h[:56]) / sum(h), 3)


def thumb(img: Path, width=360, max_h=560) -> str:
    with Image.open(img) as im:
        im = im.convert('RGB')
        h = round(im.height * width / im.width)
        im = im.resize((width, h), Image.LANCZOS)
        if h > max_h:
            im = im.crop((0, 0, width, max_h))
        buf = io.BytesIO()
        im.save(buf, 'JPEG', quality=78, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()


def subject(name: str) -> str:
    m = re.match(r'([A-Za-z]+)', name)
    if not m:
        return '其他'
    s = m.group(1).upper()
    return {'UKCHO': 'UKChO'}.get(s, s)


def date_of(name: str, mtime: float) -> str:
    m = re.search(r'(20\d{6})', name)
    return f'{m.group(1)[:4]}-{m.group(1)[4:6]}-{m.group(1)[6:]}' if m else datetime.fromtimestamp(mtime).strftime('%Y-%m-%d')


def audit(root: Path, logo_path: Path) -> list[dict]:
    logo_b64 = base64.b64encode(logo_path.read_bytes()).decode()[:3000]
    logo_sha = sha(logo_path)
    projects = []
    for d in sorted(p for p in root.iterdir() if p.is_dir() and not NON_POSTER.match(p.name)):
        files = list(d.rglob('*'))
        items = deliverables(d)
        scripts = [p for p in walk(d) if p.suffix in ('.py', '.cjs', '.js')]
        hard = [p.relative_to(d).as_posix() for p in scripts
                if re.search(r'''node_modules[/\\]playwright|\.cache[/\\][^'"]*runtime''',
                             p.read_text(encoding='utf-8', errors='ignore'))]
        uses_kit = any('poster_kit' in p.read_text(encoding='utf-8', errors='ignore') for p in scripts)
        htmls = sorted((p for p in walk(d) if p.suffix == '.html'), key=lambda p: p.stat().st_size, reverse=True)
        cover = items[0]['file'] if items else None
        rec = {
            'name': d.name, 'subject': subject(d.name),
            'date': date_of(d.name, max((f.stat().st_mtime for f in files if f.is_file()), default=0)),
            'size_mb': round(sum(f.stat().st_size for f in files if f.is_file()) / 2**20, 1),
            'largest_html_mb': round(htmls[0].stat().st_size / 2**20, 1) if htmls else 0,
            'logo': logo_status(d, logo_b64, logo_sha),
            'has_copy_sheet': any(re.search(r'底稿', p.name) for p in files),
            'has_qa': (d / '核验').is_dir() or any('检查' in p.name for p in files),
            'qa_record': next((p.relative_to(d).as_posix() for p in d.rglob('核验记录.json')), None),
            'uses_kit': uses_kit, 'hardcoded_paths': hard,
            'cover_dark_ratio': dark_ratio(cover) if cover else None,
            'deliverables': [{'title': i['title'], 'file': i['file'].relative_to(root).as_posix(),
                              'variants': [v.relative_to(root).as_posix() for v in i['variants']]} for i in items],
        }
        rec['_items'] = items
        projects.append(rec)
    return projects


CSS = '''
:root{--blue:#1677e6;--sky:#e8f5ff;--orange:#ff8a1f;--ink:#17325c;--muted:#5c7393;--ok:#11a36b;--warn:#e58a00;--bad:#e5484d}
*{box-sizing:border-box}body{margin:0;font-family:'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei','Noto Sans CJK SC',system-ui,sans-serif;color:var(--ink);background:linear-gradient(180deg,#d9efff,#f6fbff 420px)}
header.top{display:flex;flex-wrap:wrap;align-items:center;gap:20px 28px;padding:22px clamp(16px,4vw,48px);background:#fff;box-shadow:0 6px 24px #0e5bb51a;position:sticky;top:0;z-index:5}
header.top img{height:46px;width:auto}
header.top h1{margin:0;font-size:clamp(22px,2.6vw,30px);font-weight:800;color:var(--blue)}
.stats{display:flex;gap:10px;flex-wrap:wrap;color:var(--muted);font-size:14px}.stats b{color:var(--orange);font-size:18px}
.tools{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-left:auto}
input[type=search]{font:inherit;font-size:15px;padding:9px 14px;border:2px solid #cfe4fa;border-radius:999px;min-width:220px;outline-color:var(--blue)}
.chips{display:flex;gap:8px;flex-wrap:wrap;padding:18px clamp(16px,4vw,48px) 0}
.chips label{cursor:pointer}.chips input{position:absolute;opacity:0;pointer-events:none}
.chips span{display:inline-block;padding:6px 14px;border-radius:999px;background:#fff;border:2px solid transparent;font-size:14px;font-weight:700;color:var(--blue)}
.chips label:has(:checked) span{border-color:var(--orange);color:var(--orange)}
.chips label:has(:focus-visible) span{outline:2px solid var(--blue);outline-offset:2px}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:22px;padding:22px clamp(16px,4vw,48px) 60px}
.card{position:relative;display:grid;grid-template-rows:auto auto 1fr auto;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 8px 24px #0e5bb51c;transition:transform .15s,box-shadow .15s}
.card:has(a.card-link:hover),.card:has(a.card-link:focus-visible){transform:translateY(-3px);box-shadow:0 14px 30px #0e5bb533}
.card:has(a.card-link:focus-visible){outline:3px solid var(--orange);outline-offset:2px}
.card>img{width:100%;aspect-ratio:9/14;object-fit:cover;object-position:top;display:block;background:var(--sky)}
.card header{padding:14px 16px 4px}.card h2{margin:0;font-size:17px;line-height:1.4}
.card h2 a{color:inherit;text-decoration:none}.card a.card-link:focus-visible{outline:none}
.card a.card-link::after{content:'';position:absolute;inset:0}
.meta{color:var(--muted);font-size:13px;margin-top:4px}
.card ul{list-style:none;margin:0;padding:6px 16px 10px;display:flex;flex-wrap:wrap;gap:6px;align-content:flex-start;align-items:flex-start}
.badge{font-size:12px;font-weight:700;padding:3px 9px;border-radius:999px;background:#eef6ff;color:var(--muted)}
.badge.ok{background:#e3f8ef;color:var(--ok)}.badge.warn{background:#fff3df;color:var(--warn)}.badge.bad{background:#ffe9ea;color:var(--bad)}
.card footer{padding:10px 16px 14px;border-top:1px solid #eef3f8;display:flex;flex-wrap:wrap;gap:6px 10px;font-size:13px}
.card footer a{position:relative;z-index:1;color:var(--blue);text-decoration:none}.card footer a:hover{text-decoration:underline}
.card[hidden]{display:none}
.empty{grid-column:1/-1;text-align:center;color:var(--muted);padding:40px}
'''

JS = '''
const q = document.querySelector('#q'), cards = [...document.querySelectorAll('.card')], empty = document.querySelector('.empty');
function apply(){
  const s = q.value.trim().toLowerCase(), sub = document.querySelector('[name=sub]:checked').value;
  let n = 0;
  for (const c of cards){ const show = (!s || c.dataset.text.includes(s)) && (sub === '全部' || c.dataset.sub === sub); c.hidden = !show; n += show; }
  empty.hidden = n > 0;
}
q.addEventListener('input', apply); document.querySelectorAll('[name=sub]').forEach(r => r.addEventListener('change', apply));
'''


def href(rel: str) -> str:
    return quote(rel, safe='/')


def variant_label(v: Path) -> str:
    m = VARIANT_SUFFIX.search(v.stem)
    return f"{m.group(1) if m else '成品'} {v.suffix[1:].upper()}"


def badge(text, cls=''):
    return f'<li class="badge {cls}">{html.escape(text)}</li>'


def gallery(projects: list[dict], root: Path, logo_path: Path) -> str:
    cards, subjects = [], []
    projects = sorted(projects, key=lambda p: p['date'], reverse=True)
    total_imgs = 0
    for p in projects:
        for idx, item in enumerate(p['_items']):
            total_imgs += 1
            if p['subject'] not in subjects:
                subjects.append(p['subject'])
            b = []
            lg = p['logo']['status']
            b.append(badge('LOGO ' + lg, 'ok' if lg == '合规' else 'bad' if lg == '未检出' else 'warn'))
            b.append(badge('有底稿', 'ok') if p['has_copy_sheet'] else badge('无底稿', 'warn'))
            b.append(badge('有核验', 'ok') if p['has_qa'] else badge('无核验', 'warn'))
            if idx == 0 and p['cover_dark_ratio'] is not None and p['cover_dark_ratio'] > 0.35:
                b.append(badge(f"偏暗 {p['cover_dark_ratio']:.0%}", 'warn'))
            if p['uses_kit']:
                b.append(badge('工具箱构建', 'ok'))
            rel = item['file'].relative_to(root).as_posix()
            links = ''.join(f'<a href="{href(v.relative_to(root).as_posix())}" target="_blank">{html.escape(variant_label(v))}</a>' for v in item['variants'])
            folder = href(item['file'].parent.relative_to(root).as_posix())
            text = f"{p['name']} {item['title']} {p['subject']}".lower()
            cards.append(
                f'<article class="card" data-sub="{html.escape(p["subject"])}" data-text="{html.escape(text)}">'
                f'<img src="{thumb(item["file"])}" alt="{html.escape(item["title"])} 缩略图" loading="lazy">'
                f'<header><h2><a class="card-link" href="{href(rel)}" target="_blank">{html.escape(item["title"])}</a></h2>'
                f'<div class="meta">{html.escape(p["name"])} · {p["date"]}</div></header>'
                f'<ul>{"".join(b)}</ul>'
                f'<footer>{links}<a href="{folder}" target="_blank">打开文件夹</a></footer></article>')
            print(f'  缩略图 {total_imgs}: {rel}', file=sys.stderr)
    chips = ''.join(f'<label><input type="radio" name="sub" value="{html.escape(s)}"{" checked" if s == "全部" else ""}><span>{html.escape(s)}</span></label>'
                    for s in ['全部'] + sorted(subjects))
    logo = 'data:image/jpeg;base64,' + base64.b64encode(logo_path.read_bytes()).decode()
    bad = sum(p['logo']['status'] != '合规' for p in projects)
    return (f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>翰林海报作品总览</title><style>{CSS}</style></head><body>'
            f'<header class="top"><img src="{logo}" alt="翰林国际教育官方LOGO"><h1>海报作品总览</h1>'
            f'<div class="stats"><span><b>{len(projects)}</b> 个项目</span><span><b>{total_imgs}</b> 张成品</span>'
            f'<span><b>{bad}</b> 个项目 LOGO 待核</span><span>更新于 {datetime.now():%Y-%m-%d %H:%M}</span></div>'
            f'<div class="tools"><input id="q" type="search" placeholder="搜索赛事、课程、版本…" aria-label="搜索作品"></div></header>'
            f'<nav class="chips" aria-label="按赛事筛选">{chips}</nav>'
            f'<main>{"".join(cards)}<p class="empty" hidden>没有匹配的作品</p></main><script>{JS}</script></body></html>')


def main(argv=None):
    kit._utf8_stdio()
    ap = argparse.ArgumentParser(description='工作区海报审计与作品总览生成')
    ap.add_argument('--root', default='.', help='海报工作区根目录（默认当前目录）')
    ap.add_argument('--logo', help='可选，官方 LOGO 文件路径')
    ap.add_argument('--out-html', help='输出总览 HTML 路径（默认 <root>/作品总览.html）')
    ap.add_argument('--out-json', help='输出审计 JSON 路径（默认 <root>/_工具箱/审计报告.json 或 <root>/审计报告.json）')
    a = ap.parse_args(argv)

    root = Path(a.root).resolve()
    logo_path = kit.resolve_logo(a.logo, workspace=root)
    out_html = Path(a.out_html).resolve() if a.out_html else root / '作品总览.html'
    if a.out_json:
        out_json = Path(a.out_json).resolve()
    elif (root / '_工具箱').is_dir():
        out_json = root / '_工具箱' / '审计报告.json'
    else:
        out_json = root / '审计报告.json'

    projects = audit(root, logo_path)
    out_html.write_text(gallery(projects, root, logo_path), encoding='utf-8')
    report = [{k: v for k, v in p.items() if not k.startswith('_')} for p in projects]
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps({'time': datetime.now().isoformat(timespec='seconds'), 'projects': report},
                                   ensure_ascii=False, indent=2), encoding='utf-8')
    print(f"{'项目':<40}{'LOGO':<8}{'底稿':<5}{'核验':<5}{'近黑':>6}{'体积MB':>8}{'最大HTML':>9}  硬编码路径")
    for p in report:
        dark = f"{p['cover_dark_ratio']:.0%}" if p['cover_dark_ratio'] is not None else '-'
        print(f"{p['name']:<40}{p['logo']['status']:<8}{'✓' if p['has_copy_sheet'] else '·':<5}{'✓' if p['has_qa'] else '·':<5}"
              f"{dark:>6}{p['size_mb']:>8}{p['largest_html_mb']:>9}  {len(p['hardcoded_paths']) or ''}")
    print(f'\n已生成 {out_html}\n审计详情 {out_json}')


if __name__ == '__main__':
    main()
