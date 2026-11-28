"""翰林海报跨平台工具箱：字体子集、素材内嵌、渲染导出、交付核验与环境自检。

作为库使用（在项目 build.py 中）::

    import poster_kit as kit
    copy = kit.load_copy('文案底稿.json')
    css_fonts = kit.font_faces_css(kit.copy_text(copy), out_dir='素材')
    ...生成 HTML...
    kit.render('海报_可编辑.html', name='某某海报', copy=copy)

作为命令行使用::

    python scripts/poster_kit.py check-env
    python scripts/poster_kit.py render 项目/海报_可编辑.html --copy 项目/文案底稿.json
    python scripts/poster_kit.py render 项目/海报_可编辑.html --crop ".schedule:课表" --qr-expect https://...

render 先做核验，全部通过才导出 `<名称>_高清.png`（2 倍像素）与 `<名称>_分享.jpg`，
并在 `核验/` 写入手机 390 宽预览、局部原像素/200% 检查图与 `核验记录.json`。
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import html as htmllib
import importlib.metadata
import json
import mimetypes
import os
import platform
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlparse

KIT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = KIT_DIR.parent
DEFAULT_LOGO = SKILL_ROOT / 'assets' / '翰林国际教育-LOGO-02.jpg'
LOGO_FILENAME = '翰林国际教育-LOGO-02.jpg'
FONTS_DIR = SKILL_ROOT / 'assets' / 'fonts'
DISPLAY_FONTS = {
    'smiley': 'SmileySans-Oblique.woff2',
    'kuaile': 'ZCOOLKuaiLe-Regular.woff2',
    'brush': 'MaShanZheng-Regular.woff2',
}

# 常用于排版但不一定出现在底稿里的字符，保证子集字体不缺字
EXTRA_CHARS = (
    ''.join(chr(c) for c in range(0x20, 0x7F))
    + '０１２３４５６７８９，。、；：？！“”‘’（）【】《》〈〉—–…·•￥¥％＋－×÷→←↑↓↗★☆●○■□▲△◆◇✓✔①②③④⑤⑥⑦⑧⑨⑩'
    + '年月日周一二三四五六七八九十百千万元课时班型导师上课日期时间地点价格咨询扫码报名适合学生亮点安排'
)

for ext, mime in {'.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.otf': 'font/otf',
                  '.svg': 'image/svg+xml', '.webp': 'image/webp'}.items():
    mimetypes.add_type(mime, ext)


def _utf8_stdio():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            try:
                stream.reconfigure(encoding='utf-8')
            except Exception:
                pass


def resolve_logo(logo_path=None, workspace=None) -> Path:
    """按优先级解析官方 LOGO 路径：显式参数 -> 环境变量 -> 工作区根目录 -> 当前目录 -> 技能内置资产。"""
    candidates = []
    if logo_path:
        candidates.append(Path(logo_path))
    env_logo = os.environ.get('POSTER_LOGO_PATH')
    if env_logo:
        candidates.append(Path(env_logo))
    if workspace:
        candidates.append(Path(workspace) / LOGO_FILENAME)
    candidates.append(Path.cwd() / LOGO_FILENAME)
    candidates.append(DEFAULT_LOGO)
    for p in candidates:
        if p.exists() and p.is_file():
            return p.resolve()
    return DEFAULT_LOGO


OFFICIAL_LOGO = resolve_logo()


# ---------------------------------------------------------------- 文案底稿

def load_copy(path) -> dict:
    return json.loads(Path(path).read_text(encoding='utf-8'))


# 这些键存放素材路径或二维码目标，不是画面文字
ASSET_KEYS = {'photo', 'qr', 'qr_target', 'image', 'background', 'logo', 'hero_bg', 'hero_art', 'contest_logo', 'art'}


def flatten(data, prefix: str = '') -> dict:
    """把嵌套底稿压平成 {'schedule.0.date': '...'}。

    以下划线开头的键视为备注、ASSET_KEYS 视为素材路径，空字符串视为缺省，三者都不参与核对。"""
    out = {}
    if isinstance(data, dict):
        items = data.items()
    elif isinstance(data, list):
        items = ((str(i), v) for i, v in enumerate(data))
    else:
        return {prefix: str(data)} if prefix else {}
    for key, value in items:
        if str(key).startswith('_') or str(key) in ASSET_KEYS:
            continue
        full = f'{prefix}.{key}' if prefix else str(key)
        if isinstance(value, (dict, list)):
            out.update(flatten(value, full))
        elif value is not None and str(value) != '':
            out[full] = str(value)
    return out


def copy_text(copy) -> str:
    return ''.join(flatten(copy).values()) if isinstance(copy, (dict, list)) else str(copy)


def normalize(text: str) -> str:
    return re.sub(r'[\s（）()]', '', text or '')


# ---------------------------------------------------------------- 跨平台字体与素材

def data_uri(path, mime: str | None = None) -> str:
    path = Path(path)
    mime = mime or mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
    return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode('ascii')


def _system_font_dirs() -> list[Path]:
    sys_name = platform.system()
    dirs: list[Path] = []
    if sys_name == 'Windows':
        windir = Path(os.environ.get('WINDIR', r'C:\Windows'))
        dirs.append(windir / 'Fonts')
        local = os.environ.get('LOCALAPPDATA')
        if local:
            dirs.append(Path(local) / 'Microsoft' / 'Windows' / 'Fonts')
    elif sys_name == 'Darwin':
        dirs.extend([
            Path('/Library/Fonts'),
            Path.home() / 'Library' / 'Fonts',
            Path('/System/Library/Fonts'),
            Path('/System/Library/Fonts/Supplemental'),
        ])
    else:
        dirs.extend([
            Path('/usr/share/fonts'),
            Path('/usr/local/share/fonts'),
            Path.home() / '.local' / 'share' / 'fonts',
        ])
    return [d for d in dirs if d.exists() and d.is_dir()]


def _locate_font_file(dirs: list[Path], filename: str) -> Path | None:
    for d in dirs:
        direct = d / filename
        if direct.is_file():
            return direct
    for d in dirs:
        try:
            for hit in d.rglob(filename):
                if hit.is_file():
                    return hit
        except OSError:
            continue
    return None


def _find_font_candidates() -> list[dict]:
    """跨平台发现可用于子集化的中文字体方案，按可变字重 -> 多字重静态 -> TTC 排序。"""
    dirs = _system_font_dirs()
    candidates: list[dict] = []

    for vf in ('NotoSansSC-VF.ttf', 'SourceHanSansSC-VF.ttf', 'SourceHanSansCN-VF.ttf'):
        p = _locate_font_file(dirs, vf)
        if p:
            candidates.append({'kind': 'variable', 'label': vf, 'entries': [('100 900', p)]})

    for group_name, pairs in [
        ('HarmonyOS Sans SC', [('400', 'HarmonyOS_Sans_SC_Regular.ttf'),
                               ('500', 'HarmonyOS_Sans_SC_Medium.ttf'),
                               ('700', 'HarmonyOS_Sans_SC_Bold.ttf')]),
        ('Noto Sans SC', [('400', 'NotoSansSC-Regular.ttf'),
                          ('500', 'NotoSansSC-Medium.ttf'),
                          ('700', 'NotoSansSC-Bold.ttf')]),
        ('Source Han Sans SC', [('400', 'SourceHanSansSC-Regular.otf'),
                                ('700', 'SourceHanSansSC-Bold.otf')]),
    ]:
        found = []
        for weight, fname in pairs:
            p = _locate_font_file(dirs, fname)
            if p:
                found.append((weight, p))
        if found:
            candidates.append({'kind': 'static', 'label': group_name, 'entries': found})

    for group_name, pairs in [
        ('Microsoft YaHei', [('400', 'msyh.ttc'), ('700', 'msyhbd.ttc')]),
        ('PingFang SC', [('400', 'PingFang.ttc')]),
        ('Noto Sans CJK', [('400', 'NotoSansCJK-Regular.ttc'), ('700', 'NotoSansCJK-Bold.ttc')]),
    ]:
        found = []
        for weight, fname in pairs:
            p = _locate_font_file(dirs, fname)
            if p:
                found.append((weight, p))
        if found:
            candidates.append({'kind': 'ttc', 'label': group_name, 'entries': found})

    return candidates


def subset_font(text: str, out_path, source, font_number: int = 0) -> Path:
    from fontTools import subset
    from fontTools.ttLib import TTFont

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    src = str(source)
    font = TTFont(src, fontNumber=font_number) if src.lower().endswith('.ttc') else TTFont(src)
    options = subset.Options()
    options.flavor = 'woff2'
    options.layout_features = ['*']
    sub = subset.Subsetter(options=options)
    sub.populate(text=text + EXTRA_CHARS)
    sub.subset(font)
    font.flavor = 'woff2'
    font.save(str(out_path))
    return out_path


def font_faces_css(text: str, out_dir, family: str = 'Poster') -> str:
    """按文案生成内嵌子集字体的 @font-face。跨平台探测字体，失败时回退系统字体栈。"""
    out_dir = Path(out_dir)
    for cand in _find_font_candidates():
        try:
            if cand['kind'] == 'variable':
                weight, path = cand['entries'][0]
                f = subset_font(text, out_dir / f'{path.stem}-subset.woff2', path)
                return (f"@font-face{{font-family:{family};src:url('{data_uri(f)}') format('woff2');"
                        f"font-weight:{weight};font-display:block}}")
            faces = []
            for weight, path in cand['entries']:
                f = subset_font(text, out_dir / f'font-{weight}.woff2', path)
                faces.append(f"@font-face{{font-family:{family};src:url('{data_uri(f)}') format('woff2');"
                             f"font-weight:{weight};font-display:block}}")
            if faces:
                return '\n'.join(faces)
        except Exception as exc:
            print(f"⚠ 字体子集化失败（{cand['label']}）：{exc}，尝试下一个候选字体", file=sys.stderr)
    print('⚠ 未找到可子集化的中文字体，将回退至系统默认字体栈', file=sys.stderr)
    return ''


def resolve_display_font(style: str = 'smiley') -> Path | None:
    """定位内置开源商业艺术字体（smiley/kuaile/brush）或系统学术宋体（serif）。"""
    if style == 'serif':
        dirs = _system_font_dirs()
        for fname in ('NotoSerifSC-VF.ttf', 'SourceHanSerifSC-VF.ttf', 'SourceHanSerifCN-VF.ttf',
                      'NotoSerifSC-Bold.ttf', 'STSONG.TTF', 'simsun.ttc'):
            hit = _locate_font_file(dirs, fname)
            if hit:
                return hit
        return None
    fname = DISPLAY_FONTS.get(style)
    if not fname:
        return None
    for base in (FONTS_DIR, KIT_DIR / 'fonts'):
        p = base / fname
        if p.is_file():
            return p
    return None


def display_font_css(text: str, out_dir, style: str = 'smiley', family: str = 'PosterDisplay') -> str:
    """按标题文案子集化商业海报艺术字体（得意黑/站酷快乐体/马善政毛笔/学术宋体）并输出 @font-face。"""
    src = resolve_display_font(style)
    if not src:
        print(f'⚠ 未找到商业艺术字体 {style}，将回退至正文字体栈', file=sys.stderr)
        return ''
    out_dir = Path(out_dir)
    try:
        f = subset_font(text, out_dir / f'display-{style}-subset.woff2', src)
        weight = '100 900' if '-VF' in src.name else '400 900'
        return (f"@font-face{{font-family:{family};src:url('{data_uri(f)}') format('woff2');"
                f"font-weight:{weight};font-style:normal;font-display:block}}")
    except Exception as exc:
        print(f'⚠ 商业艺术字子集化失败（{style} / {src.name}）：{exc}', file=sys.stderr)
        return ''


def art_title_html(key: str, text: str, cls: str = 'art-title', tag: str = 'h1', html: str | None = None) -> str:
    """输出双层 PS 级立体艺术字：底层负责粗白描边与 3D 挤出阴影，顶层负责渐变/高亮填色并绑定 data-copy。"""
    inner = htmllib.escape(text) if html is None else html
    return (
        f'<{tag} class="{cls}">'
        f'<span class="art-stroke" aria-hidden="true">{inner}</span>'
        f'<span class="art-fill" data-copy="{htmllib.escape(key)}">{inner}</span>'
        f'</{tag}>'
    )


def fill(template: str, copy: dict | None = None, assets: dict | None = None) -> str:
    """{{key}} 替换为转义后的底稿文字（支持 a.0.b 路径），__NAME__ 替换为素材 data URI。"""
    flat = flatten(copy or {})
    for key, value in flat.items():
        template = template.replace('{{' + key + '}}', htmllib.escape(value))
    for key, path in (assets or {}).items():
        template = template.replace('__' + key + '__', data_uri(path))
    left = re.findall(r'\{\{[^}]+\}\}', template)
    if left:
        raise ValueError(f'模板仍有未替换的占位符: {sorted(set(left))[:10]}')
    return template


def sha256(path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def copy_official_logo(dest_dir, logo_path=None) -> Path:
    """把固定官方 LOGO 原文件复制到项目素材目录（逐字节相同，不做任何处理）。"""
    src = resolve_logo(logo_path)
    dest = Path(dest_dir) / src.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists() or sha256(dest) != sha256(src):
        dest.write_bytes(src.read_bytes())
    return dest


# ---------------------------------------------------------------- 跨平台浏览器

def _browser_executable_candidates() -> list[Path]:
    sys_name = platform.system()
    paths: list[Path] = []
    if sys_name == 'Windows':
        for env_key in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA'):
            base = os.environ.get(env_key)
            if not base:
                continue
            b = Path(base)
            paths.extend([
                b / 'Google' / 'Chrome' / 'Application' / 'chrome.exe',
                b / 'Microsoft' / 'Edge' / 'Application' / 'msedge.exe',
            ])
    elif sys_name == 'Darwin':
        paths.extend([
            Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'),
            Path('/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge'),
            Path('/Applications/Chromium.app/Contents/MacOS/Chromium'),
        ])
    else:
        for cmd in ('google-chrome', 'chromium', 'chromium-browser', 'microsoft-edge'):
            found = shutil.which(cmd)
            if found:
                paths.append(Path(found))
    return [p for p in paths if p.exists()]


def launch(p):
    try:
        return p.chromium.launch()
    except Exception:
        for exe in _browser_executable_candidates():
            try:
                return p.chromium.launch(executable_path=str(exe))
            except Exception:
                continue
        raise


_PREPARE_JS = """async () => {
  document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
  await document.fonts.ready;
  await Promise.all([...document.images].map(i => i.decode().catch(() => null)));
}"""

_QA_JS = r"""(sel) => {
  const root = document.querySelector(sel);
  if (!root) return {error: '找不到画布元素 ' + sel};
  const R = root.getBoundingClientRect();
  const ignored = e => !!e.closest('[data-qa-ignore],[aria-hidden=true]');
  const label = e => (e.dataset.copy ? '[' + e.dataset.copy + '] ' : (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/).join('.') + ' ' : e.tagName.toLowerCase() + ' ')) + (e.innerText || '').trim().slice(0, 24);
  const ownText = e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
  const issues = [];
  let minFont = null;
  const fontSizes = {};
  for (const e of root.querySelectorAll('*')) {
    if (!e.getClientRects().length || ignored(e) || !ownText(e)) continue;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || +cs.opacity === 0) continue;
    const r = e.getBoundingClientRect();
    const fs = parseFloat(cs.fontSize);
    fontSizes[Math.round(fs)] = (fontSizes[Math.round(fs)] || 0) + 1;
    if (!minFont || fs < minFont.size) minFont = {size: fs, where: label(e)};
    if (r.left < R.left - 1 || r.right > R.right + 1 || r.top < R.top - 1 || r.bottom > R.bottom + 1)
      issues.push({type: '文字超出画布', where: label(e)});
    if (cs.display !== 'inline' && e.clientWidth > 0 && e.scrollWidth > e.clientWidth + 2)
      issues.push({type: '文字横向溢出', where: label(e), box: e.clientWidth, content: e.scrollWidth});
    if (cs.display !== 'inline' && e.clientHeight > 0 && ['hidden', 'clip'].includes(cs.overflowY) && e.scrollHeight > e.clientHeight + 2)
      issues.push({type: '文字纵向被裁切', where: label(e)});
    for (let a = e.parentElement; a && a !== root.parentElement; a = a.parentElement) {
      const acs = getComputedStyle(a);
      if (acs.overflow === 'visible' && acs.overflowX === 'visible' && acs.overflowY === 'visible') continue;
      const ar = a.getBoundingClientRect();
      if (r.left < ar.left - 1 || r.right > ar.right + 1 || r.top < ar.top - 1 || r.bottom > ar.bottom + 1)
        issues.push({type: '文字被父容器裁切', where: label(e), container: label(a).slice(0, 30)});
      break;
    }
  }
  const copy = [...root.querySelectorAll('[data-copy]')].map(e => ({key: e.dataset.copy, text: e.innerText}));
  const images = [...document.images].map(i => {
    const r = i.getBoundingClientRect();
    return {alt: i.alt, srcLen: i.currentSrc.length, head: i.currentSrc.slice(0, 600), src: i.currentSrc.startsWith('data:') ? '' : i.currentSrc,
            nw: i.naturalWidth, nh: i.naturalHeight, w: r.width, h: r.height, fit: getComputedStyle(i).objectFit,
            ok: i.complete && i.naturalWidth > 0, visible: r.width > 0 && r.height > 0};
  });
  const faces = [...document.fonts].map(f => ({family: f.family, weight: f.weight, status: f.status}));
  return {width: R.width, height: Math.ceil(R.height), left: R.left, issues, minFont, fontSizes, copy, images, faces};
}"""


def _logo_check(images: list, official_logo: Path) -> dict:
    logo_b64 = base64.b64encode(official_logo.read_bytes()).decode('ascii')
    logo_sha = sha256(official_logo)
    hits = []
    for img in images:
        match = False
        if img['head'].startswith('data:'):
            b64 = img['head'].split(',', 1)[1] if ',' in img['head'] else ''
            header_len = img['head'].find(',') + 1
            match = bool(b64) and logo_b64.startswith(b64) and img['srcLen'] - header_len == len(logo_b64)
        elif img['src'].startswith('file:'):
            raw_path = unquote(urlparse(img['src']).path)
            if platform.system() == 'Windows' and raw_path.startswith('/') and len(raw_path) > 2 and raw_path[2] == ':':
                raw_path = raw_path[1:]
            p = Path(raw_path)
            match = p.exists() and sha256(p) == logo_sha
        if match and img['visible']:
            hits.append(img)
    result = {'official_sha256': logo_sha, 'found': len(hits), 'problems': []}
    if not hits:
        result['problems'].append(f'未检测到固定官方 LOGO 原文件（需直接置入 {official_logo.name}）')
    for img in hits:
        natural, shown = img['nw'] / img['nh'], img['w'] / img['h']
        if img['fit'] in ('cover', 'none', 'scale-down') and abs(natural - shown) / natural > 0.01:
            result['problems'].append(f"LOGO 使用 object-fit:{img['fit']} 且显示比例不同，可能被裁切")
        elif img['fit'] == 'fill' and abs(natural - shown) / natural > 0.015:
            result['problems'].append(f'LOGO 被拉伸变形：原比例 {natural:.3f}，显示 {shown:.3f}')
        result.setdefault('rendered', []).append({'w': round(img['w']), 'h': round(img['h'])})
    return result


def _brightness(png: Path) -> dict:
    from PIL import Image, ImageStat
    im = Image.open(png).convert('L')
    im.thumbnail((270, 4000))
    hist = im.histogram()
    total = sum(hist)
    dark = sum(hist[:56]) / total
    return {'mean_luminance': round(ImageStat.Stat(im).mean[0], 1), 'dark_ratio': round(dark, 3)}


def _decode_qr(png: Path) -> list:
    try:
        import zxingcpp
        from PIL import Image
    except ImportError:
        return ['（未安装 zxingcpp，未解码）']
    im = Image.open(png).convert('RGB')
    return [r.text for r in zxingcpp.read_barcodes(im)]


# ---------------------------------------------------------------- 渲染与核验

def render(html_path, name: str | None = None, out_dir=None, copy=None, selector: str = '.poster',
           width: int = 1080, scale: int = 2, crops: list | None = None, qr_expect: list | None = None,
           allow_missing: bool = False, force: bool = False, jpg_quality: int = 92, quiet: bool = False,
           logo_path=None) -> dict:
    """核验并导出。copy 可为 dict 或底稿路径；crops 为 [('选择器', '名称')]。返回核验记录。"""
    from playwright.sync_api import sync_playwright

    html_path = Path(html_path).resolve()
    out_dir = Path(out_dir).resolve() if out_dir else html_path.parent
    qa_dir = out_dir / '核验'
    qa_dir.mkdir(parents=True, exist_ok=True)
    name = name or re.sub(r'_?可编辑$', '', html_path.stem)
    official_logo = resolve_logo(logo_path, workspace=out_dir.parent)
    if isinstance(copy, (str, Path)):
        copy = load_copy(copy)
    expected = flatten(copy) if copy else {}

    errors, warnings = [], []
    record = {'time': datetime.now().isoformat(timespec='seconds'), 'source': str(html_path), 'selector': selector}
    with sync_playwright() as p:
        browser = launch(p)
        page = browser.new_page(viewport={'width': width, 'height': 1600}, device_scale_factor=scale)
        page_errors = []
        page.on('pageerror', lambda e: page_errors.append(str(e)))
        page.goto(html_path.as_uri())
        page.evaluate(_PREPARE_JS)
        height = page.evaluate('() => Math.ceil(document.documentElement.scrollHeight)')
        page.set_viewport_size({'width': width, 'height': max(height, 200)})
        page.evaluate(_PREPARE_JS)
        qa = page.evaluate(_QA_JS, selector)
        if 'error' in qa:
            browser.close()
            raise SystemExit(qa['error'])

        # 1) 文案逐项核对
        shown = {}
        for item in qa['copy']:
            shown.setdefault(item['key'], []).append(item['text'])
        mismatch = []
        for key, texts in shown.items():
            if key in expected and not any(normalize(t) == normalize(expected[key]) for t in texts):
                mismatch.append({'key': key, 'expected': expected[key], 'shown': texts[0]})
        unknown = sorted(k for k in shown if expected and k not in expected)
        missing = sorted(k for k in expected if k not in shown)
        if mismatch:
            errors.append(f'文案与底稿不一致 {len(mismatch)} 处')
        if missing:
            (warnings if allow_missing else errors).append(f'底稿中有 {len(missing)} 项未出现在画面上')
        if unknown:
            warnings.append(f'画面上有 {len(unknown)} 个 data-copy 键不在底稿中')
        if not expected:
            warnings.append('未提供文案底稿，跳过逐项核对（建议用 --copy 指定）')

        # 2) 排版、字体、图片
        if qa['issues']:
            errors.append(f"排版问题 {len(qa['issues'])} 处（溢出/裁切/超出画布）")
        failed_faces = [f for f in qa['faces'] if f['status'] == 'error']
        if failed_faces:
            errors.append(f'字体加载失败: {failed_faces}')
        broken = [i['alt'] or i['head'][:60] for i in qa['images'] if not i['ok']]
        if broken:
            errors.append(f'图片未加载: {broken}')
        if page_errors:
            errors.append(f'页面脚本错误: {page_errors[:3]}')
        if qa['minFont'] and qa['minFont']['size'] < 22 and width >= 1000:
            warnings.append(f"最小字号 {qa['minFont']['size']}px < 22px：{qa['minFont']['where']}")
        if abs(qa['width'] - width) > 1:
            warnings.append(f"画布宽 {qa['width']}px 与目标 {width}px 不一致")

        # 3) 固定官方 LOGO
        logo = _logo_check(qa['images'], official_logo)
        errors.extend(logo['problems'])

        passed = not errors
        png, jpg = out_dir / f'{name}_高清.png', out_dir / f'{name}_分享.jpg'
        canvas = page.locator(selector).first
        if passed or force:
            canvas.screenshot(path=str(png))
            canvas.screenshot(path=str(jpg), type='jpeg', quality=jpg_quality)
            target = png
        else:
            target = qa_dir / '未通过预览.png'
            canvas.screenshot(path=str(target))

        # 4) 局部检查图：指定区域 + 自动选取最小字号文字
        crop_list = list(crops or [])
        crop_files = []
        if passed or force:
            page.evaluate("""() => {
              let best = null;
              for (const e of document.querySelectorAll('[data-copy]')) {
                if (e.closest('[data-qa-ignore]') || !e.getClientRects().length) continue;
                const s = parseFloat(getComputedStyle(e).fontSize);
                if (!best || s < best.s) best = {e, s};
              }
              if (best) best.e.setAttribute('data-qa-densest', '');
            }""")
            if page.locator('[data-qa-densest]').count():
                crop_list.append(('[data-qa-densest]', '最小字号文字'))
            hi = browser.new_page(viewport={'width': width, 'height': max(height, 200)}, device_scale_factor=scale * 2)
            hi.goto(html_path.as_uri())
            hi.evaluate(_PREPARE_JS)
            if any(s == '[data-qa-densest]' for s, _ in crop_list):
                hi.evaluate("""(key) => { const e = [...document.querySelectorAll('[data-copy]')].find(x => x.dataset.copy === key); if (e) e.setAttribute('data-qa-densest',''); }""",
                            page.locator('[data-qa-densest]').first.get_attribute('data-copy'))
            for sel, label in crop_list:
                for pg, suffix in ((page, '原像素'), (hi, '200%')):
                    loc = pg.locator(sel).first
                    if loc.count():
                        f = qa_dir / f'{label}_{suffix}.png'
                        loc.screenshot(path=str(f))
                        crop_files.append(f.name)
                    elif suffix == '原像素':
                        warnings.append(f'检查区域不存在: {sel}')
            hi.close()
        browser.close()

    # 5) 实际文件尺寸、手机预览、亮度、二维码
    from PIL import Image
    with Image.open(target) as im:
        actual = list(im.size)
        mobile = im.convert('RGB').resize((390, round(im.height * 390 / im.width)), Image.LANCZOS)
        mobile.save(qa_dir / '手机390宽预览.png')
    if (passed or force) and actual[0] < width * scale - 2:
        errors.append(f'导出宽度 {actual[0]}px 低于目标 {width * scale}px')
    light = _brightness(target)
    if light['dark_ratio'] > 0.35:
        warnings.append(f"画面偏暗（近黑像素占 {light['dark_ratio']:.0%}）。工作区默认明亮风格，除非用户明确指定")
    qr = _decode_qr(target)
    for want in qr_expect or []:
        if want not in qr:
            errors.append(f'二维码未解出预期内容: {want}')

    passed = not errors
    record.update({
        'passed': passed, 'errors': errors, 'warnings': warnings,
        'outputs': {'png': png.name if passed or force else None, 'jpg': jpg.name if passed or force else None,
                    'actual_png_size': actual, 'logical_size': [round(qa['width']), qa['height']], 'scale': scale},
        'copy_check': {'fields': len(expected), 'checked': len(shown), 'mismatch': mismatch, 'missing': missing, 'unknown_keys': unknown},
        'layout_issues': qa['issues'][:50], 'min_font': qa['minFont'], 'font_sizes': qa['fontSizes'],
        'fonts': qa['faces'], 'logo': logo, 'brightness': light, 'qr_decoded': qr, 'check_images': crop_files + ['手机390宽预览.png'],
    })
    (qa_dir / '核验记录.json').write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    if not quiet:
        _print_summary(record, out_dir)
    return record


def _print_summary(r: dict, out_dir: Path):
    mark = '✅ 核验通过' if r['passed'] else '❌ 核验未通过'
    print(f"\n{mark}  {r['outputs']['actual_png_size'][0]}×{r['outputs']['actual_png_size'][1]} px"
          f"（逻辑 {r['outputs']['logical_size'][0]}×{r['outputs']['logical_size'][1]}，{r['outputs']['scale']}x）")
    print(f"  文案：底稿 {r['copy_check']['fields']} 项 / 画面 {r['copy_check']['checked']} 项"
          f"，不一致 {len(r['copy_check']['mismatch'])}，缺失 {len(r['copy_check']['missing'])}")
    print(f"  LOGO：检出 {r['logo']['found']} 处；最小字号 {r['min_font']['size'] if r['min_font'] else '-'}px；"
          f"近黑占比 {r['brightness']['dark_ratio']:.0%}；二维码 {r['qr_decoded'] or '无'}")
    for e in r['errors']:
        print('  ✗', e)
    for m in r['copy_check']['mismatch'][:10]:
        print(f"      [{m['key']}] 期望「{m['expected']}」 实际「{m['shown']}」")
    for i in r['layout_issues'][:10]:
        print(f"      {i['type']}: {i['where']}")
    for w in r['warnings']:
        print('  ⚠', w)
    if r['outputs']['png']:
        print(f"  输出：{out_dir / r['outputs']['png']}\n        {out_dir / r['outputs']['jpg']}")
    print(f"  核验：{out_dir / '核验'}")


# ---------------------------------------------------------------- 环境自检

def check_env(logo_path=None) -> int:
    print(f'系统：{platform.platform()}')
    print(f'Python：{sys.version.split()[0]}')
    ok = True

    pkgs = [('playwright', 'playwright'), ('Pillow', 'pillow'), ('fonttools', 'fonttools'),
            ('brotli', 'brotli'), ('zxing-cpp', 'zxing-cpp')]
    for label, dist in pkgs:
        try:
            ver = importlib.metadata.version(dist)
            print(f'  ✓ {label}: {ver}')
        except importlib.metadata.PackageNotFoundError:
            print(f'  ✗ 缺少依赖 {label}（请运行 pip install -r scripts/requirements.txt）')
            ok = False

    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = launch(p)
            b.close()
        print('  ✓ 浏览器：Chromium/Chrome 启动正常')
    except Exception as exc:
        print(f'  ✗ 浏览器启动失败：{exc}（可运行 python -m playwright install chromium）')
        ok = False

    cands = _find_font_candidates()
    if cands:
        top = cands[0]
        print(f"  ✓ 中文字体：{top['label']}（{', '.join(str(e[1]) for e in top['entries'])}）")
    else:
        print('  ⚠ 未发现预设中文字体文件，渲染时将回退系统默认字体栈')

    ready_disp = [k for k in DISPLAY_FONTS if resolve_display_font(k)]
    if len(ready_disp) == len(DISPLAY_FONTS):
        print(f"  ✓ 商业艺术字：已内置 {len(ready_disp)} 套 SIL OFL 1.1 标题字体（{', '.join(ready_disp)}）")
    else:
        print(f'  ⚠ 商业艺术字缺失部分字体，当前可用：{ready_disp}')

    logo = resolve_logo(logo_path)
    if logo.exists():
        print(f'  ✓ 官方 LOGO：{logo} (sha256: {sha256(logo)[:16]}...)')
    else:
        print(f'  ✗ 未找到官方 LOGO：{logo}')
        ok = False

    return 0 if ok else 1


def main(argv=None):
    _utf8_stdio()
    ap = argparse.ArgumentParser(description='翰林海报渲染与核验')
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('render', help='核验并导出 PNG/JPG')
    r.add_argument('html')
    r.add_argument('--copy', help='文案底稿 JSON')
    r.add_argument('--name', help='输出文件名前缀，默认取 HTML 文件名')
    r.add_argument('--out', help='输出目录，默认与 HTML 同目录')
    r.add_argument('--logo', help='可选，覆盖默认官方 LOGO 路径')
    r.add_argument('--selector', default='.poster', help='画布根元素选择器')
    r.add_argument('--width', type=int, default=1080)
    r.add_argument('--scale', type=int, default=2)
    r.add_argument('--crop', action='append', default=[], metavar='选择器:名称')
    r.add_argument('--qr-expect', action='append', default=[], metavar='内容')
    r.add_argument('--allow-missing', action='store_true', help='底稿项未全部上画面时只警告')
    r.add_argument('--force', action='store_true', help='核验未通过也导出（仅调试用）')

    f = sub.add_parser('font', help='按底稿生成子集字体')
    f.add_argument('copy')
    f.add_argument('--out', default='素材')

    ce = sub.add_parser('check-env', help='检查运行环境、浏览器、字体与官方 LOGO')
    ce.add_argument('--logo', help='可选，指定 LOGO 路径进行检查')

    a = ap.parse_args(argv)
    if a.cmd == 'render':
        crops = [tuple(c.rsplit(':', 1)) if ':' in c else (c, re.sub(r'\W+', '_', c).strip('_')) for c in a.crop]
        rec = render(a.html, a.name, a.out, a.copy, a.selector, a.width, a.scale, crops, a.qr_expect,
                     a.allow_missing, a.force, logo_path=a.logo)
        sys.exit(0 if rec['passed'] else 1)
    if a.cmd == 'font':
        css = font_faces_css(copy_text(load_copy(a.copy)), a.out)
        print(f'已生成子集字体到 {a.out}（CSS {len(css) // 1024} KB）')
    if a.cmd == 'check-env':
        sys.exit(check_env(a.logo))


if __name__ == '__main__':
    main()
