"""商业海报脚本 · 明亮光感理工冲刺风（sprint / S01-S03 升级版）。

流程：读取 文案底稿.json → 子集字体并内嵌 → 生成 *_可编辑.html → 调用 poster_kit 核验并导出。
支持可选 hero_art（无字透明/独立主视觉）与 hero_bg（无字首屏光影背景）；留空时自动渲染内置 SVG 主视觉。
运行：python build.py
"""
import os
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _find_kit_dir() -> Path:
    candidates = [
        os.environ.get('POSTER_KIT_DIR'),
        ROOT.parent / '_工具箱',
        r'__SKILL_SCRIPTS__',
        ROOT.parent / '.workbuddy/skills/hanlin-marketing-design/scripts',
        Path.home() / '.workbuddy/skills/hanlin-marketing-design/scripts',
        ROOT.parent / '.agents/skills/hanlin-marketing-design/scripts',
        Path.home() / '.agents/skills/hanlin-marketing-design/scripts',
        Path.home() / '.gemini/config/skills/hanlin-marketing-design/scripts',
        Path.home() / '.codex/skills/hanlin-marketing-design/scripts',
        Path.home() / '.claude/skills/hanlin-marketing-design/scripts',
    ]
    for item in candidates:
        if not item:
            continue
        p = Path(item)
        if (p / 'poster_kit.py').is_file():
            return p
    raise SystemExit('找不到 poster_kit.py，请设置环境变量 POSTER_KIT_DIR 指向技能的 scripts 目录')


sys.path.insert(0, str(_find_kit_dir()))
import poster_kit as kit  # noqa: E402

kit._utf8_stdio()

NAME = '__NAME__'
A = ROOT / '素材'
C = kit.load_copy(ROOT / '文案底稿.json')
F = kit.flatten(C)
LOGO = kit.copy_official_logo(A, logo_path=A / kit.LOGO_FILENAME if (A / kit.LOGO_FILENAME).exists() else None)


def t(key, cls='', tag='div', html=None):
    """输出一个与底稿绑定的文字节点；html 用于局部加粗/换行但文字不变的情况。"""
    return f'<{tag} class="{cls}" data-copy="{key}">{escape(F[key]) if html is None else html}</{tag}>'


def asset_uri(rel_path):
    if not rel_path:
        return ''
    p = ROOT / rel_path
    return kit.data_uri(p) if p.is_file() else ''


def _has_alpha(rel_path) -> bool:
    if not rel_path:
        return False
    p = ROOT / rel_path
    if not p.is_file():
        return False
    try:
        from PIL import Image
        with Image.open(p) as im:
            if 'A' in im.getbands():
                lo, _ = im.getchannel('A').getextrema()
                return lo < 245
    except Exception:
        pass
    return False


def img(path, cls, alt):
    return f'<img class="{cls}" src="{kit.data_uri(ROOT / path)}" alt="{escape(alt)}">'


def heading(key, num):
    return (
        f'<div class="sec-head">'
        f'<span class="sec-num" aria-hidden="true">{num}</span>'
        f'{t(key, "", "h2")}'
        f'<span class="sec-line" aria-hidden="true"></span>'
        f'</div>'
    )


def event_font_size(text_val: str) -> int:
    n = len(text_val or '')
    if n <= 6:
        return 136
    if n <= 12:
        return 96
    return 66


HERO_SVG = '''
<svg class="hero-svg" viewBox="0 0 360 360" fill="none" aria-hidden="true">
  <circle cx="195" cy="175" r="142" stroke="#ffffff33" stroke-width="2" stroke-dasharray="10 8"/>
  <ellipse cx="195" cy="175" rx="146" ry="58" transform="rotate(-24 195 175)" stroke="#ffffff66" stroke-width="2.5"/>
  <ellipse cx="195" cy="175" rx="132" ry="48" transform="rotate(28 195 175)" stroke="#ffd65988" stroke-width="2"/>
  <g transform="translate(110 82)">
    <polygon points="85,12 162,56 162,144 85,188 8,144 8,56" fill="#ffffff1f" stroke="#ffffffaa" stroke-width="3"/>
    <polygon points="85,12 162,56 85,100 8,56" fill="#ffffff42"/>
    <polygon points="85,100 162,56 162,144 85,188" fill="#0d4eb855"/>
    <polygon points="8,56 85,100 85,188 8,144" fill="#89dcff44"/>
    <path d="M85 12v176M8 56l154 88M162 56L8 144" stroke="#ffffff88" stroke-width="2"/>
  </g>
  <g transform="translate(226 196)">
    <rect x="0" y="54" width="22" height="46" rx="6" fill="#ffd84f"/>
    <rect x="30" y="34" width="22" height="66" rx="6" fill="#ffffffcc"/>
    <rect x="60" y="10" width="22" height="90" rx="6" fill="#ffd84f"/>
    <path d="M4 46L38 22L72 2" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>
    <polygon points="78,0 60,1 72,14" fill="#fff"/>
  </g>
  <path d="M72 90l7 17 17 7-17 7-7 17-7-17-17-7 17-7z" fill="#ffe169"/>
  <path d="M312 68l5 12 12 5-12 5-5 12-5-12-12-5 12-5z" fill="#ffffff"/>
  <circle cx="88" cy="274" r="10" fill="#ffd84f"/>
  <circle cx="322" cy="146" r="7" fill="#a8ecff"/>
</svg>
'''

FEAT_ICONS = [
    '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="16" cy="16" r="12"/><circle cx="16" cy="16" r="5"/><path d="M16 4v4M16 24v4M4 16h4M24 16h4"/></svg>',
    '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 24l7-8 5 5 10-13"/><path d="M21 8h6v6"/></svg>',
    '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6h14v7a7 7 0 0 1-14 0V6z"/><path d="M9 9H5v3a4 4 0 0 0 4 4M23 9h4v3a4 4 0 0 1-4 4M16 20v6M11 26h10"/></svg>',
    '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="16,4 28,11 28,21 16,28 4,21 4,11"/><path d="M16 4v24M4 11l24 10M28 11L4 21"/></svg>',
]


CSS = '''
__FONTS__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#eef7ff}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif;color:#122b54;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;overflow:hidden;background:#eef7ff}
.topline{height:10px;background:linear-gradient(90deg,#0958cf 0 72%,#ff9b1c 72% 100%)}
.brandbar{background:#fff;padding:20px 56px;display:flex;align-items:center;justify-content:space-between;border-bottom:1.5px solid #d5e8fb}
.logo{display:block;width:348px;height:auto}
.brand-folio{font-family:Arial,Poster,sans-serif;font-size:28px;line-height:1.2;font-weight:900;letter-spacing:1px;color:#6e2d00;background:linear-gradient(110deg,#ffe05a,#ffb124);border:2px solid #f7c74a;padding:8px 22px;border-radius:999px;white-space:nowrap}
.hero{position:relative;padding:42px 56px 94px;color:#fff;overflow:hidden;isolation:isolate;
  background:__HERO_BG__}
.hero:before{content:'';position:absolute;width:620px;height:620px;right:-210px;top:-220px;border-radius:50%;
  border:2px solid #ffffff29;box-shadow:0 0 0 42px #ffffff0a,0 0 0 44px #ffffff24;z-index:0}
.hero:after{content:'';position:absolute;left:-60px;right:-60px;bottom:-88px;height:140px;background:#eef7ff;border-radius:50%;transform:rotate(-1.8deg);z-index:1}
.hero-grid{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:28px}
.hero-copy{flex:1;min-width:0}
.eyebrow{font-family:Arial,Poster,sans-serif;font-size:24px;line-height:1.35;font-weight:700;letter-spacing:3px;color:#c9ecff;margin-bottom:10px}
.hero-event{font-family:Arial,Poster,sans-serif;font-size:__EVENT_SIZE__px;line-height:1.02;font-weight:900;letter-spacing:-3px;color:#fff;text-shadow:0 6px 0 #0848aa;padding-right:10px}
.title{margin-top:10px;font-size:88px;line-height:1.18;font-weight:900;letter-spacing:2px;color:#fff;text-shadow:0 6px 0 #0744a6,0 16px 32px #05327b44}
.subtitle{margin-top:18px;font-size:40px;line-height:1.4;font-weight:700;color:#fff4c2;text-shadow:0 3px 0 #094bad}
.hero-stage{position:relative;flex:0 0 340px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.hero-stamp{position:relative;z-index:3;align-self:flex-end;margin-bottom:-24px;margin-right:8px;padding:10px 26px;background:linear-gradient(110deg,#ffe05a,#ffb124);color:#6e2d00;border:2.5px solid #fff;border-radius:14px;font-family:Arial,Poster,sans-serif;font-size:44px;line-height:1.15;font-weight:900;box-shadow:6px 7px 0 #0744a6;transform:rotate(4deg);white-space:nowrap}
.hero-art{display:block;width:336px;max-height:340px;object-fit:contain;position:relative;z-index:2;filter:drop-shadow(0 18px 28px #0530754d);transform:rotate(3deg)}
.hero-art.carded{width:318px;max-height:318px;background:#fff;padding:12px;border-radius:24px;border:3px solid #ffffffe8;box-shadow:0 20px 38px #042e7444;filter:none;transform:rotate(3.5deg)}
.hero-svg{display:block;width:340px;height:340px;position:relative;z-index:2}
.bridge{position:relative;z-index:4;margin:-48px 56px 0;background:#fff;border:2px solid #ffd166;border-radius:22px;padding:24px 32px 26px;box-shadow:0 16px 36px #0a57b526}
.highlight-bar{background:linear-gradient(100deg,#ffd548,#ff9d1c);color:#692a00;border-radius:14px;padding:14px 24px;font-size:35px;line-height:1.4;font-weight:900;text-align:center;box-shadow:0 5px 0 #e07b08}
.tags{display:flex;gap:14px;margin-top:20px;flex-wrap:wrap;justify-content:center}
.tag{font-size:27px;line-height:1.35;font-weight:700;color:#0b56ba;background:#eaf4ff;border:1.5px solid #bddbff;border-radius:999px;padding:7px 22px}
.main{padding:34px 56px 0}
.sec{margin-top:38px}
.sec-head{display:flex;align-items:center;gap:16px;margin-bottom:22px}
.sec-num{font-family:Arial,sans-serif;font-size:24px;font-weight:900;color:#fff;background:#0b64dc;border-radius:10px;padding:7px 14px;line-height:1}
.sec-head h2{font-size:42px;line-height:1.35;font-weight:900;color:#0a4ca8;letter-spacing:1.5px;white-space:nowrap}
.sec-line{flex:1;height:2.5px;background:linear-gradient(90deg,#ffad2c,#64b8ff 55%,transparent)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:34px}
.stat-card{background:#fff;border:1.5px solid #cbe2fb;border-top:6px solid #0c6ae2;border-radius:18px;padding:22px 24px;box-shadow:0 10px 24px #0e5bb512}
.stat-card:nth-child(2){border-top-color:#ff9c1a}
.stat-val{display:flex;align-items:baseline;gap:8px;white-space:nowrap}
.stat-num{font-family:Arial,sans-serif;font-size:96px;line-height:1.04;font-weight:900;letter-spacing:-4px;color:#0957c9}
.stat-card:nth-child(2) .stat-num{color:#f0740a}
.stat-unit{font-size:32px;font-weight:800;color:#274c7e}
.stat-label{margin-top:8px;font-size:28px;line-height:1.5;font-weight:700;color:#2b4b75}
.audience-band{border-top:2.5px solid #b5d5f8;border-bottom:2.5px solid #b5d5f8;padding:24px 6px;background:linear-gradient(90deg,#ffffffc8,#f4faff88)}
.row{display:flex;gap:20px;align-items:flex-start}
.row+.row{margin-top:18px;padding-top:18px;border-top:1.5px dashed #b9d7f5}
.dot{flex:0 0 42px;height:42px;border-radius:12px;background:#ff9a1c;color:#fff;display:grid;place-items:center;font-family:Arial,sans-serif;font-weight:900;font-size:24px;margin-top:4px;box-shadow:0 4px 0 #d97606}
.body{font-size:31px;line-height:1.65;font-weight:500;color:#1d3a66;min-width:0;flex:1}
.bento{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.bento-card{position:relative;background:#fff;border:1.5px solid #c6e0fb;border-top:6px solid #0c6ce3;border-radius:20px;padding:26px 26px 28px;box-shadow:0 10px 24px #0b59b512;min-width:0}
.bento-card:nth-child(even){background:#f3fffc;border-color:#bce8de;border-top-color:#0ca69a}
.bento-card.wide{grid-column:1/-1;display:flex;align-items:center;gap:24px;background:linear-gradient(110deg,#e7f3ff,#ffffff)}
.bento-icon{width:54px;height:54px;border-radius:15px;background:#e4f1ff;color:#0a60d1;display:grid;place-items:center;margin-bottom:16px;flex:none}
.bento-card:nth-child(even) .bento-icon{background:#d8f7ef;color:#068b80}
.bento-card.wide .bento-icon{margin-bottom:0;width:64px;height:64px}
.bento-icon svg{width:30px;height:30px}
.bento-card h3{font-size:35px;line-height:1.38;font-weight:900;color:#094ba4;margin-bottom:8px}
.bento-card:nth-child(even) h3{color:#05756c}
.bento-card .body{font-size:29px;line-height:1.6}
.sheet{background:#fff;border:1.5px solid #bdd9fa;border-top:7px solid #0a63db;border-radius:20px;overflow:hidden;box-shadow:0 12px 28px #0a56ad14}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:29px;line-height:1.45}
th{background:#eaf4ff;color:#094aa3;font-weight:900;padding:17px 10px;text-align:center;border-bottom:2px solid #c3ddfc}
td{padding:20px 10px;text-align:center;border-bottom:1px solid #dfeeff;font-weight:600;color:#1e3a66}
tr:nth-child(even) td{background:#f7fbff}
td:first-child{color:#0952b8;font-weight:900}
.price-strip{position:relative;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:22px 30px;background:linear-gradient(100deg,#fff3d2,#ffe2a3);border-top:2px dashed #e2b45e}
.price-strip:before,.price-strip:after{content:'';position:absolute;top:-13px;width:24px;height:24px;border-radius:50%;background:#eef7ff;border:1.5px solid #bdd9fa}
.price-strip:before{left:-13px}.price-strip:after{right:-13px}
.price{font-family:Arial,Poster,sans-serif;font-size:56px;line-height:1.15;font-weight:900;color:#dd5700;white-space:nowrap}
.price-note{font-size:27px;line-height:1.45;font-weight:700;color:#8a4906;text-align:right;min-width:0}
.bonus-ticket{margin-top:34px;display:flex;align-items:center;gap:22px;background:#fff;border:2px solid #ffad2e;border-radius:18px;padding:20px 26px;box-shadow:6px 6px 0 #ffe1a8}
.bonus-tag{flex:none;background:#ff8c1a;color:#fff;font-size:28px;font-weight:900;padding:10px 22px;border-radius:12px;white-space:nowrap}
.bonus-text{font-size:31px;line-height:1.55;font-weight:700;color:#1a3a6b;min-width:0;flex:1}
.teacher-band{margin-top:42px;padding:38px 56px 42px;background:linear-gradient(180deg,#ddeeff,#e8f4ff);border-top:2px solid #b6d6fa;border-bottom:2px solid #b6d6fa}
.teacher-card{background:#fff;border:1.5px solid #c3defa;border-left:6px solid #0b64dc;border-radius:20px;padding:28px 32px;display:flex;gap:28px;align-items:flex-start}
.teacher-card+.teacher-card{margin-top:20px}
.portrait{flex:0 0 184px;width:184px;height:184px;border-radius:50%;object-fit:cover;border:5px solid #ffaf29;box-shadow:0 0 0 6px #e6f3ff}
.teacher-info{flex:1;min-width:0}
.teacher-info h3{font-size:36px;line-height:1.4;font-weight:900;color:#094ba4;margin-bottom:10px}
.bio{font-size:29px;line-height:1.65;color:#27446d;font-weight:500}
.bio+.bio{margin-top:8px}
.bio:before{content:'';display:inline-block;width:10px;height:10px;border-radius:50%;background:#ff991a;margin-right:12px;vertical-align:middle}
.cta{display:flex;align-items:center;gap:30px;padding:38px 56px 42px;color:#fff;
  background:linear-gradient(115deg,#0854cc 0%,#0f7de4 60%,#199df4 100%)}
.cta-text{flex:1;min-width:0}
.cta-main{font-size:50px;line-height:1.3;font-weight:900;letter-spacing:1.5px;text-shadow:0 4px 0 #073e9a}
.cta-note{margin-top:14px;display:inline-block;font-size:29px;line-height:1.45;font-weight:800;color:#6b2c00;background:linear-gradient(100deg,#ffe059,#ffb229);padding:10px 26px;border-radius:999px;box-shadow:0 5px 0 #c97305}
.qr-wrap{flex:0 0 220px;background:#fff;padding:14px;border-radius:18px;box-shadow:0 12px 26px #06327944}
.qr{display:block;width:192px;height:192px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster"><div class="topline"></div>']
    stamp = t('hero_stamp', 'brand-folio') if F.get('hero_stamp') else ''
    b.append(
        '<header class="brandbar">'
        '<img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO">'
        f'{stamp}</header>'
    )

    art_path = C.get('hero_art')
    art_uri = asset_uri(art_path)
    art_cls = 'hero-art' if _has_alpha(art_path) else 'hero-art carded'
    visual = (
        f'<img class="{art_cls}" src="{art_uri}" alt="课程主视觉插画">'
        if art_uri else HERO_SVG
    )

    b.append('<section class="hero"><div class="hero-grid"><div class="hero-copy">')
    if F.get('eyebrow'):
        b.append(t('eyebrow', 'eyebrow'))
    b.append(t('event', 'hero-event'))
    b.append(t('title', 'title', 'h1'))
    if F.get('subtitle'):
        b.append(t('subtitle', 'subtitle'))
    b.append(f'</div><div class="hero-stage">{visual}</div></div></section>')

    if F.get('highlight') or C.get('tags'):
        b.append('<div class="bridge">')
        if F.get('highlight'):
            b.append(t('highlight', 'highlight-bar'))
        if C.get('tags'):
            b.append('<div class="tags">' + ''.join(t(f'tags.{i}', 'tag') for i in range(len(C['tags']))) + '</div>')
        b.append('</div>')

    n = 0

    def num():
        nonlocal n
        n += 1
        return f'{n:02d}'

    b.append('<main class="main">')

    stats = [s for s in (C.get('stats') or []) if isinstance(s, dict) and s.get('num')]
    if stats:
        b.append('<section class="stats">')
        for i, st in enumerate(stats):
            unit = t(f'stats.{i}.unit', 'stat-unit', 'span') if F.get(f'stats.{i}.unit') else ''
            lbl = t(f'stats.{i}.label', 'stat-label') if F.get(f'stats.{i}.label') else ''
            b.append(f'<article class="stat-card"><div class="stat-val">{t(f"stats.{i}.num", "stat-num", "span")}{unit}</div>{lbl}</article>')
        b.append('</section>')

    if C.get('audience'):
        b.append('<section class="sec">' + heading('audience_heading', num()) + '<div class="audience-band">')
        for i in range(len(C['audience'])):
            b.append(f'<div class="row"><span class="dot" aria-hidden="true">{i + 1}</span>{t(f"audience.{i}", "body")}</div>')
        b.append('</div></section>')

    if C.get('features'):
        feats = C['features']
        odd = len(feats) % 2 == 1
        b.append('<section class="sec">' + heading('features_heading', num()) + '<div class="bento">')
        for i, _ in enumerate(feats):
            wide = ' wide' if (odd and i == len(feats) - 1) else ''
            icon_svg = FEAT_ICONS[i % len(FEAT_ICONS)]
            b.append(
                f'<article class="bento-card{wide}">'
                f'<div class="bento-icon" aria-hidden="true">{icon_svg}</div>'
                f'<div style="min-width:0;flex:1">{t(f"features.{i}.title", "", "h3")}{t(f"features.{i}.text", "body")}</div>'
                f'</article>'
            )
        b.append('</div></section>')

    if C.get('schedule'):
        b.append('<section class="sec schedule">' + heading('schedule_heading', num()) + '<div class="sheet"><table><thead><tr>')
        b.append(''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
        for r, row in enumerate(C['schedule']):
            b.append('<tr>' + ''.join(
                t(f'schedule.{r}.{c}', '', 'td', html=escape(v).replace('（', '<br>（')) for c, v in enumerate(row)) + '</tr>')
        b.append('</tbody></table>')
        if F.get('price'):
            note = t('price_note', 'price-note') if F.get('price_note') else ''
            b.append(f'<div class="price-strip">{t("price", "price")}{note}</div>')
        b.append('</div></section>')

    bonus = C.get('bonus')
    if isinstance(bonus, dict) and F.get('bonus.text'):
        lbl = t('bonus.label', 'bonus-tag') if F.get('bonus.label') else ''
        b.append(f'<section class="bonus-ticket">{lbl}{t("bonus.text", "bonus-text")}</section>')
    elif isinstance(bonus, str) and F.get('bonus'):
        b.append(f'<section class="bonus-ticket"><div class="bonus-tag" aria-hidden="true">报名加赠</div>{t("bonus", "bonus-text")}</section>')

    b.append('</main>')

    if C.get('teachers'):
        b.append('<section class="teacher-band">' + heading('teacher_heading', num()))
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            bios = ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j, val in enumerate(teacher.get('bio', [])) if val)
            b.append(f'<article class="teacher-card">{photo}<div class="teacher-info">{t(f"teachers.{i}.name", "", "h3")}{bios}</div></article>')
        b.append('</section>')

    qr = f'<div class="qr-wrap">{img(C["qr"], "qr", "咨询二维码")}</div>' if C.get('qr') else ''
    cta_note = t('cta_note', 'cta-note') if F.get('cta_note') else ''
    b.append(f'<footer class="cta"><div class="cta-text">{t("cta", "cta-main")}{cta_note}</div>{qr}</footer>')
    b.append('</div>')
    return ''.join(b)


def main():
    fonts = kit.font_faces_css(kit.copy_text(C) + NAME, A)
    bg_uri = asset_uri(C.get('hero_bg'))
    hero_bg_css = (
        f"linear-gradient(125deg,#0754ccba,#148ff288),url('{bg_uri}') center/cover no-repeat"
        if bg_uri else
        'radial-gradient(circle at 86% 18%,#68d8ff66 0,transparent 46%),linear-gradient(135deg,#0756ce 0%,#138af2 56%,#37befc 100%)'
    )
    css = (
        CSS.replace('__FONTS__', fonts)
        .replace('__HERO_BG__', hero_bg_css)
        .replace('__EVENT_SIZE__', str(event_font_size(C.get('event', ''))))
    )
    html = (f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=1080">'
            f'<title>{escape(NAME)}</title><style>{css}</style></head><body>{build_body()}</body></html>')
    html = html.replace('__LOGO__', kit.data_uri(LOGO))
    source = ROOT / f'{NAME}_可编辑.html'
    source.write_text(html, encoding='utf-8')
    record = kit.render(source, name=NAME, copy=C, crops=[('.schedule', '课表')],
                        qr_expect=[C['qr_target']] if C.get('qr_target') else None, logo_path=LOGO)
    sys.exit(0 if record['passed'] else 1)


if __name__ == '__main__':
    main()
