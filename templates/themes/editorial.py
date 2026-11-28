"""商业海报脚本 · 活页手账体验/高颜值杂志版（editorial v2.0 / 对标实拍设计稿 R1605 & R1553）。

特色：
  1. 暖阳亮橙黄纸面配色 + 左上角紧凑官方 LOGO；
  2. 「站酷快乐体 ZCOOL KuaiLe」粗白描边 + 渐变立体主标题 + 对话框眉标 + 荧光笔高光副标题；
  3. 逼真金色 6 组双环螺旋金属装订圈压入圆角手账白纸主卡片；
  4. 橙色立体胶囊栏目头 + 爆炸星形价签 + 紧凑手账导师卡。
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


def img(path, cls, alt):
    return f'<img class="{cls}" src="{kit.data_uri(ROOT / path)}" alt="{escape(alt)}">'


def title_size(val: str) -> int:
    n = len(val or '')
    if n <= 6:
        return 104
    if n <= 10:
        return 88
    return 74


# 逼真金色双环螺旋装订圈（每3组一组，对标 R1605）
RINGS_SVG = '''
<svg class="spiral-rings" viewBox="0 0 920 68" fill="none" aria-hidden="true">
  <defs>
    <linearGradient id="rg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f7b733"/><stop offset="45%" stop-color="#fff4b8"/><stop offset="100%" stop-color="#d47d08"/>
    </linearGradient>
  </defs>
  <g>
    <!-- Left 3 rings -->
    <circle cx="150" cy="52" r="9" fill="#5e471a"/><rect x="143" y="8" width="14" height="46" rx="7" fill="url(#rg)" stroke="#5e471a" stroke-width="2.5"/>
    <circle cx="205" cy="52" r="9" fill="#5e471a"/><rect x="198" y="8" width="14" height="46" rx="7" fill="url(#rg)" stroke="#5e471a" stroke-width="2.5"/>
    <circle cx="260" cy="52" r="9" fill="#5e471a"/><rect x="253" y="8" width="14" height="46" rx="7" fill="url(#rg)" stroke="#5e471a" stroke-width="2.5"/>
    <!-- Right 3 rings -->
    <circle cx="660" cy="52" r="9" fill="#5e471a"/><rect x="653" y="8" width="14" height="46" rx="7" fill="url(#rg)" stroke="#5e471a" stroke-width="2.5"/>
    <circle cx="715" cy="52" r="9" fill="#5e471a"/><rect x="708" y="8" width="14" height="46" rx="7" fill="url(#rg)" stroke="#5e471a" stroke-width="2.5"/>
    <circle cx="770" cy="52" r="9" fill="#5e471a"/><rect x="763" y="8" width="14" height="46" rx="7" fill="url(#rg)" stroke="#5e471a" stroke-width="2.5"/>
  </g>
</svg>
'''


CSS = '''
__FONTS__
__DISPLAY_FONT__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#ffd83b}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei',sans-serif;color:#2e241b;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;overflow:hidden;
  background:radial-gradient(ellipse at 50% 10%,#fff394 0,transparent 46%),linear-gradient(180deg,#ffdb3d 0%,#ffb724 55%,#ffa31a 100%)}
.hero{position:relative;padding:24px 48px 26px;text-align:center;background:__HERO_BG__}
.hero-top{display:flex;align-items:center;justify-content:space-between}
.logo-pill{background:#fffffffa;padding:7px 16px;border-radius:12px;border:2px solid #2e241b;box-shadow:3px 3px 0 #2e241b}
.logo{display:block;width:242px;height:auto}
.stamp{background:#ff4f38;color:#fff;border:2.5px solid #2e241b;border-radius:999px;padding:7px 22px;font-family:PosterDisplay,Arial,sans-serif;font-size:30px;line-height:1.2;box-shadow:4px 4px 0 #2e241b;transform:rotate(2deg);white-space:nowrap}
.hero-body{position:relative;margin-top:12px;display:flex;flex-direction:column;align-items:center}
.hero-body.with-art{display:grid;grid-template-columns:1fr 270px;align-items:center;gap:18px;text-align:left}
.hero-copy{display:flex;flex-direction:column;align-items:center}
.hero-body.with-art .hero-copy{align-items:flex-start}
.bubble-eye{display:inline-block;background:#fffef4;border:2.5px solid #2e241b;border-radius:999px;padding:7px 26px;font-size:24px;line-height:1.3;font-weight:900;color:#2e241b;box-shadow:0 5px 0 #d98200}
.event-badge{margin-top:12px;display:inline-block;background:#e62b4f;color:#fff;border:2.5px solid #2e241b;border-radius:12px;padding:5px 22px;font-family:PosterDisplay,Arial,sans-serif;font-size:44px;line-height:1.15;box-shadow:4px 5px 0 #2e241b;transform:rotate(-1.5deg)}
.hero-title{position:relative;display:inline-block;margin-top:8px;font-family:PosterDisplay,Poster,sans-serif;font-size:__TITLE_SIZE__px;line-height:1.16;letter-spacing:3px}
.hero-title .art-stroke{position:absolute;inset:0;padding:4px 18px;color:#fff;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 7px 0 #2e241b,0 13px 20px #9c520055}
.hero-title .art-fill{position:relative;z-index:1;display:inline-block;padding:4px 18px;background:linear-gradient(180deg,#e8264f 0%,#ff5c1c 100%);-webkit-background-clip:text;color:transparent}
.sub-ribbon{margin-top:14px;display:inline-block;background:#fff8cf;border:2.5px solid #2e241b;border-radius:14px;padding:9px 26px;font-size:30px;line-height:1.35;font-weight:900;color:#c93b12;box-shadow:5px 5px 0 #e07600;transform:rotate(-1deg)}
.hero-art{display:block;width:258px;max-height:258px;object-fit:contain;justify-self:center;background:#fff8df;border:8px solid #fff8df;box-shadow:6px 7px 0 #2e241b;transform:rotate(3deg)}
.sheet-wrap{position:relative;margin:16px 44px 0;padding-top:34px}
.spiral-rings{position:absolute;left:24px;right:24px;top:0;width:calc(100% - 48px);height:64px;z-index:5;pointer-events:none}
.sheet{background:#fffef8;border:3px solid #2e241b;border-radius:26px;padding:34px 28px 26px;box-shadow:0 12px 0 #d98200}
.hl-strip{background:linear-gradient(90deg,#fff2a8,#ffdf59);border:2px solid #2e241b;border-radius:14px;padding:12px 20px;font-size:29px;line-height:1.4;font-weight:900;color:#7a2e00;text-align:center}
.tags{display:flex;gap:10px;margin-top:12px;justify-content:center;flex-wrap:wrap}
.tag{font-size:24px;line-height:1.3;font-weight:800;color:#2e241b;background:#fff6d1;border:1.5px solid #d4961a;border-radius:999px;padding:4px 16px}
.stats-strip{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin-top:16px}
.stat-box{background:#fff8df;border:2px solid #2e241b;border-radius:14px;padding:12px 16px;text-align:center;box-shadow:4px 4px 0 #ffbe3b}
.stat-num{font-family:PosterDisplay,Arial,sans-serif;font-size:52px;line-height:1.05;color:#e33928}
.stat-unit{font-size:24px;font-weight:900;color:#2e241b;margin-left:3px}
.stat-lbl{font-size:23px;line-height:1.35;font-weight:700;color:#4a3928;margin-top:3px}
.sec{margin-top:22px;text-align:center}
.pill-cap{display:inline-block;background:linear-gradient(90deg,#ff6f28,#ff9429);color:#fff;border:2px solid #2e241b;border-radius:999px;padding:6px 28px;font-size:28px;line-height:1.3;font-weight:900;box-shadow:3px 3px 0 #2e241b;margin-bottom:12px}
.aud-box{text-align:left;background:#fff9e6;border:2px dashed #c48820;border-radius:16px;padding:14px 20px;display:grid;gap:8px}
.aud-p{font-size:26px;line-height:1.52;font-weight:700;color:#2e241b}
.aud-p:before{content:'★';color:#ff5b24;margin-right:10px}
.feat-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;text-align:left}
.feat-item{background:#fff;border:2px solid #2e241b;border-radius:14px;padding:14px 16px;box-shadow:4px 4px 0 #ffe070;min-width:0}
.feat-item.wide{grid-column:1/-1;background:#fff8dc}
.feat-item h3{display:inline-block;font-size:26px;line-height:1.35;font-weight:900;color:#c93314;background:linear-gradient(transparent 55%,#ffe86b 55%);padding:0 4px;margin-bottom:5px}
.feat-item p{font-size:24px;line-height:1.5;font-weight:500;color:#3d3025}
.tbl-wrap{border:2.5px solid #2e241b;border-radius:16px;overflow:hidden;background:#fff}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:25px;line-height:1.4}
th{background:linear-gradient(90deg,#ff6f28,#ff9429);color:#fff;font-weight:900;padding:12px 8px;text-align:center;border-bottom:2px solid #2e241b}
td{padding:12px 8px;text-align:center;border-bottom:1px solid #f0dfc0;font-weight:600;color:#2e241b}
tr:last-child td{border-bottom:0}
td:first-child{color:#c93b12;font-weight:900}
.bonus-note{margin-top:16px;background:#e6f9cc;border:2px solid #2e241b;border-radius:12px;padding:11px 18px;display:flex;align-items:center;gap:12px;text-align:left}
.bonus-tag{flex:none;background:#0b8563;color:#fff;font-size:23px;font-weight:900;padding:5px 14px;border-radius:8px}
.bonus-txt{font-size:25px;line-height:1.45;font-weight:800;color:#174736;min-width:0;flex:1}
.t-card{display:flex;gap:18px;align-items:center;background:#fffaf0;border:2px solid #2e241b;border-radius:18px;padding:14px 20px;text-align:left;box-shadow:5px 5px 0 #ffe070}
.t-card+.t-card{margin-top:12px}
.portrait{flex:0 0 132px;width:132px;height:132px;border-radius:50%;object-fit:cover;border:3px solid #2e241b;box-shadow:4px 4px 0 #ff6f28}
.t-info{flex:1;min-width:0}
.t-name{font-size:28px;line-height:1.35;font-weight:900;color:#fff;background:#ff6624;border:1.5px solid #2e241b;display:inline-block;padding:3px 16px;border-radius:999px;margin-bottom:6px}
.bio{font-size:24px;line-height:1.52;font-weight:600;color:#362a20}
.bio+.bio{margin-top:4px}
.bio:before{content:'•';color:#ff5e1f;font-weight:900;margin-right:8px}
.footer{margin-top:20px;padding:18px 44px 28px;display:flex;align-items:center;justify-content:space-between;gap:18px}
.price-star{position:relative;flex:0 0 auto;min-width:256px;max-width:348px;background:#fffef4;border:3px solid #2e241b;border-radius:22px;padding:13px 22px;text-align:center;box-shadow:6px 6px 0 #2e241b;transform:rotate(-2deg)}
.price{font-family:PosterDisplay,Arial,sans-serif;font-size:44px;line-height:1.1;color:#e6264f;white-space:nowrap}
.price-note{margin-top:4px;font-size:22px;line-height:1.3;font-weight:800;color:#7a3800}
.cta-box{flex:1;min-width:0;background:#ff5b24;border:3px solid #2e241b;border-radius:20px;padding:16px 22px;color:#fff;box-shadow:6px 6px 0 #2e241b;text-align:center}
.cta-main{font-family:PosterDisplay,Poster,sans-serif;font-size:40px;line-height:1.25;letter-spacing:1.5px;color:#fffbe0}
.cta-note{margin-top:6px;font-size:23px;line-height:1.35;font-weight:800;color:#fff2b8}
.qr-wrap{flex:0 0 156px;background:#fff;padding:10px;border-radius:14px;border:3px solid #2e241b;box-shadow:5px 5px 0 #2e241b}
.qr{display:block;width:130px;height:130px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster">']
    b.append('<header class="hero"><div class="hero-top">')
    b.append('<div class="logo-pill"><img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO"></div>')
    if F.get('hero_stamp'):
        b.append(t('hero_stamp', 'stamp'))
    b.append('</div>')

    art_uri = asset_uri(C.get('hero_art'))
    art_html = f'<img class="hero-art" src="{art_uri}" alt="课程手账插画">' if art_uri else ''
    body_cls = 'hero-body with-art' if art_html else 'hero-body'

    b.append(f'<div class="{body_cls}"><div class="hero-copy">')
    if F.get('eyebrow'):
        b.append(t('eyebrow', 'bubble-eye'))
    b.append(t('event', 'event-badge'))
    b.append(kit.art_title_html('title', F['title'], cls='hero-title', tag='h1'))
    if F.get('subtitle'):
        b.append(t('subtitle', 'sub-ribbon'))
    b.append(f'</div>{art_html}</div></header>')

    b.append('<main class="sheet-wrap">' + RINGS_SVG + '<div class="sheet">')
    if F.get('highlight'):
        b.append(t('highlight', 'hl-strip'))
    if C.get('tags'):
        b.append('<div class="tags">' + ''.join(t(f'tags.{i}', 'tag') for i in range(len(C['tags']))) + '</div>')

    stats = [s for s in (C.get('stats') or []) if isinstance(s, dict) and s.get('num')]
    if stats:
        b.append('<div class="stats-strip">')
        for i, _ in enumerate(stats):
            unit = t(f'stats.{i}.unit', 'stat-unit', 'span') if F.get(f'stats.{i}.unit') else ''
            lbl = t(f'stats.{i}.label', 'stat-lbl') if F.get(f'stats.{i}.label') else ''
            b.append(f'<div class="stat-box"><div>{t(f"stats.{i}.num", "stat-num", "span")}{unit}</div>{lbl}</div>')
        b.append('</div>')

    if C.get('audience'):
        b.append('<section class="sec">' + t('audience_heading', 'pill-cap', 'h2') + '<div class="aud-box">')
        b.append(''.join(t(f'audience.{i}', 'aud-p') for i in range(len(C['audience']))))
        b.append('</div></section>')

    if C.get('features'):
        feats = C['features']
        odd = len(feats) % 2 == 1
        b.append('<section class="sec">' + t('features_heading', 'pill-cap', 'h2') + '<div class="feat-grid">')
        for i, _ in enumerate(feats):
            wide = ' wide' if (odd and i == len(feats) - 1) else ''
            b.append(f'<article class="feat-item{wide}">{t(f"features.{i}.title", "", "h3")}{t(f"features.{i}.text", "", "p")}</article>')
        b.append('</div></section>')

    if C.get('schedule'):
        b.append('<section class="sec schedule">' + t('schedule_heading', 'pill-cap', 'h2') + '<div class="tbl-wrap"><table><thead><tr>')
        b.append(''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
        for r, row in enumerate(C['schedule']):
            b.append('<tr>' + ''.join(
                t(f'schedule.{r}.{c}', '', 'td', html=escape(v).replace('（', '<br>（')) for c, v in enumerate(row)) + '</tr>')
        b.append('</tbody></table></div></section>')

    bonus = C.get('bonus')
    if isinstance(bonus, dict) and F.get('bonus.text'):
        lbl = t('bonus.label', 'bonus-tag') if F.get('bonus.label') else '<div class="bonus-tag" aria-hidden="true">报名加赠</div>'
        b.append(f'<section class="bonus-note">{lbl}{t("bonus.text", "bonus-txt")}</section>')
    elif isinstance(bonus, str) and F.get('bonus'):
        b.append(f'<section class="bonus-note"><div class="bonus-tag" aria-hidden="true">报名加赠</div>{t("bonus", "bonus-txt")}</section>')

    if C.get('teachers'):
        b.append('<section class="sec">' + t('teacher_heading', 'pill-cap', 'h2'))
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            bios = ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j, val in enumerate(teacher.get('bio', [])) if val)
            b.append(f'<article class="t-card">{photo}<div class="t-info">{t(f"teachers.{i}.name", "t-name", "h3")}{bios}</div></article>')
        b.append('</section>')

    b.append('</div></main>')

    price_html = ''
    if F.get('price'):
        note = t('price_note', 'price-note') if F.get('price_note') else ''
        price_html = f'<div class="price-star">{t("price", "price")}{note}</div>'
    qr = f'<div class="qr-wrap">{img(C["qr"], "qr", "咨询二维码")}</div>' if C.get('qr') else ''
    cta_note = t('cta_note', 'cta-note') if F.get('cta_note') else ''
    b.append(f'<footer class="footer">{price_html}<div class="cta-box">{t("cta", "cta-main")}{cta_note}</div>{qr}</footer>')
    b.append('</div>')
    return ''.join(b)


def main():
    text_pool = kit.copy_text(C) + NAME
    fonts = kit.font_faces_css(text_pool, A)
    disp = kit.display_font_css(text_pool, A, style='kuaile')
    bg_uri = asset_uri(C.get('hero_bg'))
    hero_bg_css = f"url('{bg_uri}') center/cover no-repeat" if bg_uri else 'transparent'
    css = (
        CSS.replace('__FONTS__', fonts)
        .replace('__DISPLAY_FONT__', disp)
        .replace('__HERO_BG__', hero_bg_css)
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
