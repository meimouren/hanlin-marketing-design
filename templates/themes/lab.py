"""商业海报脚本 · 学院实验室现代风（lab / 灵感源自 CCC 蓝红实验室版 & 赛事报名简章）。

流程：读取 文案底稿.json → 子集字体并内嵌 → 生成 *_可编辑.html → 调用 poster_kit 核验并导出。
支持可选 hero_art（如冷蓝实验室 3D 玻璃器皿）与 hero_bg（无字首屏背景）；留空时自动渲染内置实验室分子烧瓶 SVG。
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
    return f'<{tag} class="{cls}" data-copy="{key}">{escape(F[key]) if html is None else html}</{tag}>'


def asset_uri(rel_path):
    if not rel_path:
        return ''
    p = ROOT / rel_path
    return kit.data_uri(p) if p.is_file() else ''


def _art_cls(rel_path) -> str:
    if not rel_path:
        return 'hero-art'
    p = ROOT / rel_path
    try:
        from PIL import Image
        with Image.open(p) as im:
            if 'A' in im.getbands() and im.getchannel('A').getextrema()[0] < 245:
                return 'hero-art'
            rgb = im.convert('RGB')
            tl = rgb.getpixel((2, 2))
            if min(tl) > 235:
                return 'hero-art multiply'
    except Exception:
        pass
    return 'hero-art carded'


def img(path, cls, alt):
    return f'<img class="{cls}" src="{kit.data_uri(ROOT / path)}" alt="{escape(alt)}">'


def heading(key, num):
    return (
        f'<div class="sec-head">'
        f'<span class="sec-idx" aria-hidden="true">{num}</span>'
        f'{t(key, "", "h2")}'
        f'<span class="sec-rule" aria-hidden="true"></span>'
        f'</div>'
    )


def event_font_size(text_val: str) -> int:
    n = len(text_val or '')
    if n <= 6:
        return 144
    if n <= 12:
        return 98
    return 66


HERO_LAB_SVG = '''
<svg class="hero-svg" viewBox="0 0 360 360" fill="none" aria-hidden="true">
  <circle cx="195" cy="175" r="144" fill="#d3ecff88" stroke="#92c9fa" stroke-width="2"/>
  <circle cx="195" cy="175" r="112" stroke="#1466dc33" stroke-width="2" stroke-dasharray="8 7"/>
  <path d="M168 62h54M177 62v68l-56 108c-6 12 2 26 16 26h116c14 0 22-14 16-26l-56-108V62" fill="#ffffffcc" stroke="#1466dc" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M142 198c24-12 46 10 74-2 10-4 20-4 28 2l22 42c5 10-2 20-13 20H139c-11 0-18-10-13-20z" fill="#3ba5f7" opacity=".88"/>
  <circle cx="176" cy="222" r="8" fill="#ffffffcc"/>
  <circle cx="208" cy="236" r="5" fill="#ffffffcc"/>
  <circle cx="196" cy="180" r="6" fill="#70cbff"/>
  <path d="M84 128l48 30M132 158l-24 54M84 128l-28 28M270 108l38-28M270 108l28 42" stroke="#1466dc" stroke-width="3.5" stroke-linecap="round"/>
  <circle cx="84" cy="128" r="17" fill="#e83550"/>
  <circle cx="132" cy="158" r="13" fill="#1466dc"/>
  <circle cx="56" cy="156" r="10" fill="#ffffff" stroke="#1466dc" stroke-width="3"/>
  <circle cx="108" cy="212" r="11" fill="#63c2ff"/>
  <circle cx="270" cy="108" r="15" fill="#1466dc"/>
  <circle cx="308" cy="80" r="12" fill="#e83550"/>
  <circle cx="298" cy="150" r="9" fill="#ffffff" stroke="#e83550" stroke-width="3"/>
</svg>
'''


CSS = '''
__FONTS__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#f4f9ff}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif;color:#17355c;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;overflow:hidden;background:#f4f9ff}
.topline{height:10px;background:linear-gradient(90deg,#1466dc 0 76%,#e83550 76% 100%)}
.header{background:#fff;padding:22px 56px;display:flex;align-items:center;justify-content:space-between;border-bottom:1.5px solid #d5e6fc}
.logo{display:block;width:348px;height:auto}
.season-tag{font-size:24px;line-height:1.4;font-weight:800;color:#1466dc;border-bottom:4px solid #e83550;padding:4px 2px;letter-spacing:1.5px;white-space:nowrap}
.hero{position:relative;padding:42px 56px 46px;isolation:isolate;overflow:hidden;background:__HERO_BG__}
.hero:before{content:'';position:absolute;inset:0;background-image:linear-gradient(#9cc8f730 1px,transparent 1px),linear-gradient(90deg,#9cc8f730 1px,transparent 1px);background-size:48px 48px;z-index:0}
.hero:after{content:'';position:absolute;width:440px;height:440px;right:-110px;top:-80px;border-radius:50%;border:1.5px solid #9dd5fa;box-shadow:0 0 0 36px #e6f4ff99,0 0 0 37.5px #c1e0ff;z-index:0}
.hero-grid{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:28px}
.hero-left{flex:1;min-width:0}
.eyebrow{font-family:Arial,Poster,sans-serif;font-size:24px;line-height:1.35;font-weight:700;letter-spacing:2.5px;color:#4f739a;margin-bottom:8px}
.hero-event{font-family:Arial,Poster,sans-serif;font-size:__EVENT_SIZE__px;line-height:1.02;font-weight:900;letter-spacing:-4px;color:#1466dc;padding-right:10px}
.title{margin-top:8px;font-size:90px;line-height:1.18;font-weight:900;letter-spacing:3px;color:#e83550}
.subtitle{margin-top:18px;font-size:38px;line-height:1.45;font-weight:800;color:#183e70}
.hero-right{flex:0 0 350px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}
.hero-stamp{position:relative;z-index:3;align-self:flex-end;margin-bottom:-20px;margin-right:6px;padding:9px 24px;background:#e83550;color:#fff;border-radius:10px;font-family:Arial,Poster,sans-serif;font-size:40px;line-height:1.15;font-weight:900;box-shadow:0 8px 20px #e8355044;white-space:nowrap}
.hero-art{display:block;width:350px;max-height:350px;object-fit:contain;position:relative;z-index:2;filter:drop-shadow(0 16px 26px #1466dc2e)}
.hero-art.multiply{mix-blend-mode:multiply;border-radius:20px;filter:contrast(1.03)}
.hero-art.carded{width:326px;max-height:326px;background:#fff;padding:12px;border-radius:18px;border:2px solid #96c3f8;box-shadow:0 16px 32px #1466dc24;filter:none}
.hero-svg{display:block;width:350px;height:350px;position:relative;z-index:2}
.ribbon{background:#1466dc;color:#fff;padding:24px 56px 26px;border-bottom:6px solid #e83550;text-align:center}
.highlight{font-size:36px;line-height:1.45;font-weight:800;color:#fff}
.tags{display:flex;gap:14px;margin-top:16px;justify-content:center;flex-wrap:wrap}
.tag{font-size:26px;line-height:1.35;font-weight:700;color:#fff;background:#ffffff24;border:1.5px solid #ffffff55;border-radius:8px;padding:6px 20px}
.main{padding:0 56px}
.sec{margin-top:42px}
.sec-head{display:flex;align-items:center;gap:16px;margin-bottom:22px}
.sec-idx{display:inline-flex;align-items:center;justify-content:center;width:52px;height:52px;border-radius:10px;background:#e83550;color:#fff;font-family:Arial,sans-serif;font-size:25px;font-weight:900;flex:none}
.sec-head h2{font-size:44px;line-height:1.3;font-weight:900;color:#145bb9;white-space:nowrap}
.sec-rule{flex:1;height:2px;background:#c5ddfc}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:36px}
.stat-card{background:#fff;border:1.5px solid #cce0fa;border-radius:14px;padding:22px 24px}
.stat-card:first-child{border:2px solid #74aaf6;background:#eaf3ff}
.stat-val{display:flex;align-items:baseline;gap:8px;white-space:nowrap}
.stat-num{font-family:Arial,sans-serif;font-size:96px;line-height:1.05;font-weight:900;letter-spacing:-4px;color:#1466dc}
.stat-unit{font-size:30px;font-weight:800;color:#e83550}
.stat-label{margin-top:8px;font-size:28px;line-height:1.5;font-weight:600;color:#274870}
.audience-rail{background:#fff;border:1.5px solid #cde0fa;border-left:6px solid #e83550;border-radius:14px;padding:24px 30px}
.row{display:flex;gap:18px;align-items:flex-start}
.row+.row{margin-top:18px;padding-top:18px;border-top:1px solid #e2eefc}
.dot{flex:0 0 40px;height:40px;border-radius:8px;background:#edf5ff;border:1.5px solid #a8ccf8;color:#1466dc;display:grid;place-items:center;font-family:Arial,sans-serif;font-weight:900;font-size:23px;margin-top:4px}
.body{font-size:31px;line-height:1.65;font-weight:500;color:#1b3a66;min-width:0;flex:1}
.mod-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.mod{background:#fff;border:1.5px solid #c9dff9;border-top:5px solid #1466dc;border-radius:14px;padding:24px 26px;min-width:0}
.mod:nth-child(even){border-top-color:#e83550;background:linear-gradient(135deg,#fff,#f5f9ff)}
.mod.wide{grid-column:1/-1;background:linear-gradient(110deg,#eaf3ff,#ffffff);border-color:#8cb9f8;border-top-color:#1466dc}
.mod-top{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:10px}
.mod-top h3{font-size:34px;line-height:1.35;font-weight:900;color:#1354b0;min-width:0}
.mod:nth-child(even) .mod-top h3{color:#d12742}
.mod-num{font-family:Arial,sans-serif;font-size:24px;font-weight:900;color:#1466dc;background:#edf5ff;padding:5px 12px;border-radius:6px;flex:none}
.mod:nth-child(even) .mod-num{color:#e83550;background:#ffeef1}
.exam-panel{background:#fff;border:1.5px solid #bdd7f8;border-top:6px solid #1466dc;border-radius:14px;overflow:hidden}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:29px;line-height:1.45}
th{background:#eaf3ff;color:#145bb9;font-weight:800;padding:17px 10px;text-align:center;border-bottom:1.5px solid #c3dcfb}
td{padding:19px 10px;text-align:center;border-bottom:1px solid #e3effd;font-weight:600;color:#1d3a66}
tr:nth-child(even) td{background:#f8fbff}
td:first-child{color:#1466dc;font-weight:800}
.exam-price{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:22px 28px;background:#eaf3ff;border-top:2px solid #bed7f7}
.price{font-family:Arial,Poster,sans-serif;font-size:56px;line-height:1.15;font-weight:900;color:#e83550;white-space:nowrap}
.price-note{font-size:27px;line-height:1.45;font-weight:700;color:#1852a4;text-align:right;min-width:0}
.bonus-bar{margin-top:34px;background:#fff;border:1.5px solid #96bef8;border-left:6px solid #1466dc;border-radius:14px;padding:20px 26px;display:flex;align-items:center;gap:20px}
.bonus-pill{flex:none;background:#e83550;color:#fff;font-size:27px;font-weight:800;padding:8px 20px;border-radius:8px;white-space:nowrap}
.bonus-text{font-size:30px;line-height:1.55;font-weight:700;color:#173b6e;min-width:0;flex:1}
.teacher-card{background:#fff;border:1.5px solid #cce0fa;border-left:6px solid #1466dc;border-radius:14px;padding:26px 30px;display:flex;gap:26px;align-items:flex-start}
.teacher-card+.teacher-card{margin-top:20px}
.portrait{flex:0 0 182px;width:182px;height:182px;border-radius:50%;object-fit:cover;border:5px solid #1466dc;box-shadow:0 0 0 5px #e8f3ff}
.teacher-info{flex:1;min-width:0}
.teacher-info h3{font-size:36px;line-height:1.4;font-weight:900;color:#1354b0;margin-bottom:10px}
.bio{font-size:29px;line-height:1.65;color:#27466e;font-weight:500}
.bio+.bio{margin-top:8px}
.bio:before{content:'';display:inline-block;width:10px;height:10px;border-radius:2px;background:#e83550;margin-right:12px;vertical-align:middle}
.footer{margin-top:46px;padding:36px 56px 40px;background:#1466dc;border-top:6px solid #e83550;color:#fff;display:flex;align-items:center;gap:28px}
.footer-copy{flex:1;min-width:0}
.cta-main{font-size:50px;line-height:1.3;font-weight:900;letter-spacing:1px}
.cta-pill{display:inline-block;margin-top:16px;background:#e83550;color:#fff;padding:12px 28px;border-radius:10px;font-size:29px;line-height:1.4;font-weight:800}
.qr-wrap{flex:0 0 220px;background:#fff;padding:14px;border-radius:14px}
.qr{display:block;width:192px;height:192px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster"><div class="topline"></div>']
    b.append(
        '<header class="header">'
        '<img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO">'
        '<div class="season-tag" aria-hidden="true">LAB SERIES · 官方课程体系</div>'
        '</header>'
    )

    art_path = C.get('hero_art')
    art_uri = asset_uri(art_path)
    visual = (
        f'<img class="{_art_cls(art_path)}" src="{art_uri}" alt="学科实验室主视觉">'
        if art_uri else HERO_LAB_SVG
    )
    stamp = t('hero_stamp', 'hero-stamp') if F.get('hero_stamp') else ''

    b.append('<section class="hero"><div class="hero-grid"><div class="hero-left">')
    if F.get('eyebrow'):
        b.append(t('eyebrow', 'eyebrow'))
    b.append(t('event', 'hero-event'))
    b.append(t('title', 'title', 'h1'))
    if F.get('subtitle'):
        b.append(t('subtitle', 'subtitle'))
    b.append(f'</div><div class="hero-right">{stamp}{visual}</div></div></section>')

    if F.get('highlight') or C.get('tags'):
        b.append('<div class="ribbon">')
        if F.get('highlight'):
            b.append(t('highlight', 'highlight'))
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
        for i, _ in enumerate(stats):
            unit = t(f'stats.{i}.unit', 'stat-unit', 'span') if F.get(f'stats.{i}.unit') else ''
            lbl = t(f'stats.{i}.label', 'stat-label') if F.get(f'stats.{i}.label') else ''
            b.append(f'<article class="stat-card"><div class="stat-val">{t(f"stats.{i}.num", "stat-num", "span")}{unit}</div>{lbl}</article>')
        b.append('</section>')

    if C.get('audience'):
        b.append('<section class="sec">' + heading('audience_heading', num()) + '<div class="audience-rail">')
        for i in range(len(C['audience'])):
            b.append(f'<div class="row"><span class="dot" aria-hidden="true">0{i + 1}</span>{t(f"audience.{i}", "body")}</div>')
        b.append('</div></section>')

    if C.get('features'):
        feats = C['features']
        odd = len(feats) % 2 == 1
        b.append('<section class="sec">' + heading('features_heading', num()) + '<div class="mod-grid">')
        for i, _ in enumerate(feats):
            wide = ' wide' if (odd and i == len(feats) - 1) else ''
            b.append(
                f'<article class="mod{wide}">'
                f'<div class="mod-top">{t(f"features.{i}.title", "", "h3")}<span class="mod-num" aria-hidden="true">{i + 1:02d}</span></div>'
                f'{t(f"features.{i}.text", "body")}'
                f'</article>'
            )
        b.append('</div></section>')

    if C.get('schedule'):
        b.append('<section class="sec schedule">' + heading('schedule_heading', num()) + '<div class="exam-panel"><table><thead><tr>')
        b.append(''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
        for r, row in enumerate(C['schedule']):
            b.append('<tr>' + ''.join(
                t(f'schedule.{r}.{c}', '', 'td', html=escape(v).replace('（', '<br>（')) for c, v in enumerate(row)) + '</tr>')
        b.append('</tbody></table>')
        if F.get('price'):
            note = t('price_note', 'price-note') if F.get('price_note') else ''
            b.append(f'<div class="exam-price">{t("price", "price")}{note}</div>')
        b.append('</div></section>')

    bonus = C.get('bonus')
    if isinstance(bonus, dict) and F.get('bonus.text'):
        lbl = t('bonus.label', 'bonus-pill') if F.get('bonus.label') else ''
        b.append(f'<section class="bonus-bar">{lbl}{t("bonus.text", "bonus-text")}</section>')
    elif isinstance(bonus, str) and F.get('bonus'):
        b.append(f'<section class="bonus-bar"><div class="bonus-pill" aria-hidden="true">报名加赠</div>{t("bonus", "bonus-text")}</section>')

    if C.get('teachers'):
        b.append('<section class="sec">' + heading('teacher_heading', num()))
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            bios = ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j, val in enumerate(teacher.get('bio', [])) if val)
            b.append(f'<article class="teacher-card">{photo}<div class="teacher-info">{t(f"teachers.{i}.name", "", "h3")}{bios}</div></article>')
        b.append('</section>')

    b.append('</main>')

    qr = f'<div class="qr-wrap">{img(C["qr"], "qr", "咨询二维码")}</div>' if C.get('qr') else ''
    cta_note = t('cta_note', 'cta-pill') if F.get('cta_note') else ''
    b.append(f'<footer class="footer"><div class="footer-copy">{t("cta", "cta-main")}{cta_note}</div>{qr}</footer>')
    b.append('</div>')
    return ''.join(b)


def main():
    fonts = kit.font_faces_css(kit.copy_text(C) + NAME, A)
    bg_uri = asset_uri(C.get('hero_bg'))
    hero_bg_css = (
        f"linear-gradient(120deg,#ffffffd8,#e8f4ffd0),url('{bg_uri}') center/cover no-repeat"
        if bg_uri else
        'linear-gradient(125deg,#ffffff 20%,#e8f4ff 76%,#d6ecff 100%)'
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
