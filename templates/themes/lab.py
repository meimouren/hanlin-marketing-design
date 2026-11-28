"""商业海报脚本 · 白底学科手稿名师精英版（lab v2.0 / 对标实拍设计稿 R1600 & R1615 & R1573）。

特色：
  1. 纯净高亮度冷白工程底纹 + 全页科学手稿/分子式/坐标系线条贯穿；
  2. 「得意黑 Smiley Sans」红蓝撞色渐变描边立体标题 + 红蓝双色角带；
  3. 横向三列/双列立体图标特色栏（紧致少留白）、实景融合 `hero_art`（支持白底自动正片叠底溶底）；
  4. 学术精装课表、紧凑名师档案框与强对比红蓝行动收口。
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
            if min(rgb.getpixel((2, 2))) > 230:
                return 'hero-art multiply'
    except Exception:
        pass
    return 'hero-art carded'


def img(path, cls, alt):
    return f'<img class="{cls}" src="{kit.data_uri(ROOT / path)}" alt="{escape(alt)}">'


def event_size(val: str) -> int:
    n = len(val or '')
    if n <= 6:
        return 112
    if n <= 11:
        return 92
    return 66


def title_size(val: str) -> int:
    n = len(val or '')
    if n <= 6:
        return 100
    if n <= 10:
        return 84
    return 72


SCI_BG_SVG = '''
<svg class="sci-bg" viewBox="0 0 1080 2100" preserveAspectRatio="xMidYMin slice" fill="none" aria-hidden="true">
  <g stroke="#1466dc" stroke-opacity=".09" stroke-width="2" stroke-linecap="round">
    <ellipse cx="900" cy="210" rx="180" ry="62" transform="rotate(-28 900 210)"/>
    <ellipse cx="900" cy="210" rx="180" ry="62" transform="rotate(32 900 210)"/>
    <circle cx="900" cy="210" r="18" fill="#e83550" fill-opacity=".18" stroke="none"/>
    <polygon points="105,690 155,720 155,780 105,810 55,780 55,720"/>
    <polygon points="155,720 205,750 205,810 155,840"/>
    <circle cx="950" cy="1480" r="92" stroke-dasharray="7 6"/>
    <path d="M840 1480h220M950 1370v220"/>
  </g>
</svg>
'''

FEAT_ICONS = [
    '<svg viewBox="0 0 32 32" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="16" cy="16" r="10"/><circle cx="16" cy="16" r="3.5"/><path d="M16 3v3M16 26v3M3 16h3M26 16h3"/></svg>',
    '<svg viewBox="0 0 32 32" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 22l6-7 5 4 9-11"/><path d="M21 8h5v5"/></svg>',
    '<svg viewBox="0 0 32 32" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5h14v7a7 7 0 0 1-14 0V5z"/><path d="M16 19v6M11 25h10"/></svg>',
    '<svg viewBox="0 0 32 32" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="6" width="20" height="20" rx="4"/><path d="M11 16l3.5 3.5L21 13"/></svg>',
]


CSS = '''
__FONTS__
__DISPLAY_FONT__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#f4f8ff}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei',sans-serif;color:#17325c;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;overflow:hidden;
  background-color:#fafdff;
  background-image:linear-gradient(#c6defa38 1px,transparent 1px),linear-gradient(90deg,#c6defa38 1px,transparent 1px),linear-gradient(180deg,#ffffff 0%,#f1f7ff 100%);
  background-size:42px 42px,42px 42px,100% 100%}
.sci-bg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.top-stripe{position:relative;z-index:2;height:12px;background:linear-gradient(90deg,#e83550 0 28%,#1466dc 28% 100%)}
.hero{position:relative;z-index:2;padding:20px 44px 24px;background:__HERO_BG__}
.hero-top{display:flex;align-items:center;justify-content:space-between}
.logo{display:block;width:258px;height:auto}
.stamp-tag{background:#e83550;color:#fff;font-family:PosterDisplay,Arial,sans-serif;font-size:32px;line-height:1.15;padding:7px 24px;border-radius:999px;box-shadow:0 5px 14px #e8355040;white-space:nowrap}
.hero-stage{margin-top:12px;display:flex;flex-direction:column;align-items:center;text-align:center}
.hero-stage.with-art{display:grid;grid-template-columns:1fr 270px;gap:18px;align-items:center;text-align:left}
.hero-copy{display:flex;flex-direction:column;align-items:center}
.hero-stage.with-art .hero-copy{align-items:flex-start}
.eyebrow{font-family:Arial,Poster,sans-serif;font-size:22px;line-height:1.3;font-weight:700;letter-spacing:2.5px;color:#5578a1;margin-bottom:4px}
.hero-event{font-family:PosterDisplay,Arial,sans-serif;font-size:__EVENT_SIZE__px;line-height:1;color:#1466dc;letter-spacing:-1px}
.hero-title{position:relative;display:inline-block;margin-top:4px;font-family:PosterDisplay,Poster,sans-serif;font-size:__TITLE_SIZE__px;line-height:1.14;letter-spacing:3px}
.hero-title .art-stroke{position:absolute;inset:0;padding:4px 18px;color:#fff;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 6px 0 #1454ba,0 12px 20px rgba(18,75,168,.24)}
.hero-title .art-fill{position:relative;z-index:1;display:inline-block;padding:4px 18px;background:linear-gradient(180deg,#e83550 0%,#c71c3a 100%);-webkit-background-clip:text;color:transparent}
.sub-ribbon{margin-top:14px;display:inline-block;width:100%;max-width:860px;background:linear-gradient(90deg,#1466dc,#2586f5);color:#fff;padding:10px 26px;border-radius:10px;border-bottom:4px solid #e83550;font-size:30px;line-height:1.35;font-weight:800;text-align:center}
.hero-art{display:block;width:260px;max-height:260px;object-fit:contain;justify-self:center;filter:drop-shadow(0 14px 22px #1466dc2e)}
.hero-art.multiply{mix-blend-mode:multiply;border-radius:14px;filter:none}
.hero-art.carded{width:244px;background:#fff;padding:10px;border-radius:16px;border:2px solid #96c2fa;box-shadow:0 12px 24px #1466dc22;filter:none}
.main{position:relative;z-index:2;padding:0 44px}
.hl-banner{background:#eef5ff;border:1.5px solid #bfd8fb;border-left:6px solid #e83550;border-radius:14px;padding:14px 22px;display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
.hl-text{font-size:28px;line-height:1.4;font-weight:900;color:#1452ab;min-width:0}
.tags{display:flex;gap:8px;flex-wrap:wrap}
.tag{font-size:23px;line-height:1.3;font-weight:700;color:#e83550;background:#fff;border:1.5px solid #f7bcc6;border-radius:8px;padding:4px 14px}
.stats-bar{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-top:16px}
.stat-box{background:#fff;border:1.5px solid #c6defb;border-top:5px solid #1466dc;border-radius:14px;padding:12px 18px;text-align:center}
.stat-box:nth-child(2){border-top-color:#e83550}
.stat-num{font-family:PosterDisplay,Arial,sans-serif;font-size:52px;line-height:1.05;color:#1466dc}
.stat-box:nth-child(2) .stat-num{color:#e83550}
.stat-unit{font-size:24px;font-weight:800;color:#274870;margin-left:4px}
.stat-lbl{font-size:23px;line-height:1.35;font-weight:700;color:#3d5678;margin-top:4px}
.sec{margin-top:20px;background:#fffffffa;border:1.5px solid #c8def9;border-radius:18px;padding:20px 24px 22px;box-shadow:0 8px 20px #1466dc0d}
.sec-tag{display:inline-block;background:linear-gradient(90deg,#e83550,#f75d3b);color:#fff;font-size:27px;line-height:1.3;font-weight:900;padding:6px 24px;border-radius:999px;margin-bottom:14px}
.sec-tag.blue{background:linear-gradient(90deg,#1466dc,#2f8cf7)}
.icon-strip{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.icon-strip.two{grid-template-columns:1fr 1fr}
.icon-col{background:#f7fbff;border:1.5px solid #d5e6fb;border-radius:14px;padding:16px 14px;text-align:center;min-width:0}
.icon-badge{width:54px;height:54px;border-radius:14px;background:linear-gradient(135deg,#1466dc,#3697f9);display:grid;place-items:center;margin:0 auto 10px;box-shadow:0 6px 14px #1466dc29}
.icon-col:nth-child(2) .icon-badge{background:linear-gradient(135deg,#e83550,#ff6642)}
.icon-badge svg{width:30px;height:30px}
.icon-col h3{font-size:27px;line-height:1.35;font-weight:900;color:#134ea6;margin-bottom:6px}
.icon-col:nth-child(2) h3{color:#c9243d}
.icon-col p{font-size:23px;line-height:1.5;font-weight:500;color:#2c4a75}
.aud-list{display:grid;gap:8px}
.aud-row{display:flex;gap:12px;align-items:flex-start}
.aud-dot{flex:0 0 30px;height:30px;border-radius:8px;background:#edf5ff;color:#1466dc;font-family:Arial,sans-serif;font-weight:900;font-size:20px;display:grid;place-items:center;margin-top:4px;border:1px solid #b5d4fa}
.aud-txt{font-size:26px;line-height:1.55;font-weight:600;color:#1d3b66;min-width:0;flex:1}
.tbl-wrap{border:1.5px solid #bed8fa;border-radius:14px;overflow:hidden}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:25px;line-height:1.4}
th{background:#eaf3ff;color:#1354b0;font-weight:900;padding:13px 8px;text-align:center;border-bottom:2px solid #bfd9fc}
td{padding:13px 8px;text-align:center;border-bottom:1px solid #e3effd;font-weight:600;color:#1c3b68}
tr:last-child td{border-bottom:0}
td:first-child{color:#1466dc;font-weight:900}
.price-bar{margin-top:14px;background:#fff4f5;border:1.5px solid #f7bcc6;border-radius:12px;padding:12px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.price{font-family:PosterDisplay,Arial,sans-serif;font-size:46px;line-height:1.1;color:#e83550;white-space:nowrap}
.price-note{font-size:24px;line-height:1.4;font-weight:700;color:#9e2235;text-align:right;min-width:0}
.bonus-bar{margin-top:16px;background:#fff;border:1.5px solid #96bef8;border-left:6px solid #1466dc;border-radius:12px;padding:12px 18px;display:flex;align-items:center;gap:14px}
.bonus-pill{flex:none;background:#e83550;color:#fff;font-size:23px;font-weight:800;padding:6px 16px;border-radius:8px;white-space:nowrap}
.bonus-txt{font-size:25px;line-height:1.45;font-weight:700;color:#173b6e;min-width:0;flex:1}
.t-card{display:flex;gap:18px;align-items:center;background:#f7fbff;border:1.5px solid #d1e3fb;border-radius:14px;padding:14px 18px}
.t-card+.t-card{margin-top:12px}
.portrait{flex:0 0 132px;width:132px;height:152px;border-radius:12px;object-fit:cover;border:3px solid #1466dc}
.t-info{flex:1;min-width:0}
.t-name{font-size:28px;line-height:1.35;font-weight:900;color:#1354b0;margin-bottom:6px}
.bio{font-size:24px;line-height:1.52;font-weight:500;color:#27466e}
.bio+.bio{margin-top:4px}
.bio:before{content:'■';color:#e83550;font-size:14px;margin-right:8px;vertical-align:middle}
.footer{position:relative;z-index:2;margin-top:22px;padding:24px 44px 28px;background:linear-gradient(100deg,#125cd1,#1e7ef0);border-top:6px solid #e83550;color:#fff;display:flex;align-items:center;gap:22px}
.footer-copy{flex:1;min-width:0}
.cta-main{font-family:PosterDisplay,Poster,sans-serif;font-size:44px;line-height:1.25;letter-spacing:1.5px;color:#fff}
.cta-pill{display:inline-block;margin-top:10px;background:#e83550;color:#fff;padding:8px 24px;border-radius:999px;font-size:24px;line-height:1.35;font-weight:800}
.qr-wrap{flex:0 0 156px;background:#fff;padding:10px;border-radius:12px}
.qr{display:block;width:136px;height:136px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster"><div class="top-stripe"></div>' + SCI_BG_SVG]
    b.append('<header class="hero"><div class="hero-top">')
    b.append('<img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO">')
    if F.get('hero_stamp'):
        b.append(t('hero_stamp', 'stamp-tag'))
    b.append('</div>')

    art_path = C.get('hero_art')
    art_uri = asset_uri(art_path)
    art_html = f'<img class="{_art_cls(art_path)}" src="{art_uri}" alt="学科实验室主视觉">' if art_uri else ''
    st_cls = 'hero-stage with-art' if art_html else 'hero-stage'

    b.append(f'<div class="{st_cls}"><div class="hero-copy">')
    if F.get('eyebrow'):
        b.append(t('eyebrow', 'eyebrow'))
    b.append(t('event', 'hero-event'))
    b.append(kit.art_title_html('title', F['title'], cls='hero-title', tag='h1'))
    if F.get('subtitle'):
        b.append(t('subtitle', 'sub-ribbon'))
    b.append(f'</div>{art_html}</div></header>')

    b.append('<main class="main">')

    if F.get('highlight') or C.get('tags'):
        b.append('<div class="hl-banner">')
        if F.get('highlight'):
            b.append(t('highlight', 'hl-text'))
        if C.get('tags'):
            b.append('<div class="tags">' + ''.join(t(f'tags.{i}', 'tag') for i in range(len(C['tags']))) + '</div>')
        b.append('</div>')

    stats = [s for s in (C.get('stats') or []) if isinstance(s, dict) and s.get('num')]
    if stats:
        b.append('<section class="stats-bar">')
        for i, _ in enumerate(stats):
            unit = t(f'stats.{i}.unit', 'stat-unit', 'span') if F.get(f'stats.{i}.unit') else ''
            lbl = t(f'stats.{i}.label', 'stat-lbl') if F.get(f'stats.{i}.label') else ''
            b.append(f'<div class="stat-box"><div>{t(f"stats.{i}.num", "stat-num", "span")}{unit}</div>{lbl}</div>')
        b.append('</section>')

    if C.get('features'):
        feats = C['features']
        strip_cls = 'icon-strip' if len(feats) % 3 == 0 else 'icon-strip two'
        b.append('<section class="sec">' + t('features_heading', 'sec-tag', 'h2') + f'<div class="{strip_cls}">')
        for i, _ in enumerate(feats):
            ic = FEAT_ICONS[i % len(FEAT_ICONS)]
            b.append(f'<article class="icon-col"><div class="icon-badge">{ic}</div>{t(f"features.{i}.title", "", "h3")}{t(f"features.{i}.text", "", "p")}</article>')
        b.append('</div></section>')

    if C.get('audience'):
        b.append('<section class="sec">' + t('audience_heading', 'sec-tag blue', 'h2') + '<div class="aud-list">')
        for i in range(len(C['audience'])):
            b.append(f'<div class="aud-row"><span class="aud-dot" aria-hidden="true">0{i + 1}</span>{t(f"audience.{i}", "aud-txt")}</div>')
        b.append('</div></section>')

    if C.get('schedule'):
        b.append('<section class="sec schedule">' + t('schedule_heading', 'sec-tag blue', 'h2') + '<div class="tbl-wrap"><table><thead><tr>')
        b.append(''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
        for r, row in enumerate(C['schedule']):
            b.append('<tr>' + ''.join(
                t(f'schedule.{r}.{c}', '', 'td', html=escape(v).replace('（', '<br>（')) for c, v in enumerate(row)) + '</tr>')
        b.append('</tbody></table></div>')
        if F.get('price'):
            note = t('price_note', 'price-note') if F.get('price_note') else ''
            b.append(f'<div class="price-bar">{t("price", "price")}{note}</div>')
        b.append('</section>')

    bonus = C.get('bonus')
    if isinstance(bonus, dict) and F.get('bonus.text'):
        lbl = t('bonus.label', 'bonus-pill') if F.get('bonus.label') else '<div class="bonus-pill" aria-hidden="true">报名加赠</div>'
        b.append(f'<section class="bonus-bar">{lbl}{t("bonus.text", "bonus-txt")}</section>')
    elif isinstance(bonus, str) and F.get('bonus'):
        b.append(f'<section class="bonus-bar"><div class="bonus-pill" aria-hidden="true">报名加赠</div>{t("bonus", "bonus-txt")}</section>')

    if C.get('teachers'):
        b.append('<section class="sec">' + t('teacher_heading', 'sec-tag', 'h2'))
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            bios = ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j, val in enumerate(teacher.get('bio', [])) if val)
            b.append(f'<article class="t-card">{photo}<div class="t-info">{t(f"teachers.{i}.name", "t-name", "h3")}{bios}</div></article>')
        b.append('</section>')

    b.append('</main>')

    qr = f'<div class="qr-wrap">{img(C["qr"], "qr", "咨询二维码")}</div>' if C.get('qr') else ''
    cta_note = t('cta_note', 'cta-pill') if F.get('cta_note') else ''
    b.append(f'<footer class="footer"><div class="footer-copy">{t("cta", "cta-main")}{cta_note}</div>{qr}</footer>')
    b.append('</div>')
    return ''.join(b)


def main():
    text_pool = kit.copy_text(C) + NAME
    fonts = kit.font_faces_css(text_pool, A)
    disp = kit.display_font_css(text_pool, A, style='smiley')
    bg_uri = asset_uri(C.get('hero_bg'))
    hero_bg_css = f"linear-gradient(120deg,#ffffffde,#eef6ffd8),url('{bg_uri}') center/cover no-repeat" if bg_uri else 'transparent'
    css = (
        CSS.replace('__FONTS__', fonts)
        .replace('__DISPLAY_FONT__', disp)
        .replace('__HERO_BG__', hero_bg_css)
        .replace('__EVENT_SIZE__', str(event_size(C.get('event', ''))))
        .replace('__TITLE_SIZE__', str(title_size(C.get('title', ''))))
    )
    html = (f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=1080">'
            f'<title>{escape(NAME)}</title><style>{css}</style></head><body>{build_body()}</body></html>')
    html = html.replace('__LOGO__', kit.data_uri(LOGO))
    source = ROOT / f'{NAME}_可编辑.html'
    source.write_text(html, encoding='utf-8')
    record = kit.render(source, name=NAME, copy=C, crops=[('.schedule', '课表'), ('.hero', '首屏艺术字')],
                        qr_expect=[C['qr_target']] if C.get('qr_target') else None, logo_path=LOGO)
    sys.exit(0 if record['passed'] else 1)


if __name__ == '__main__':
    main()
