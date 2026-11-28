"""商业海报脚本 · 红橙爆发毛笔冲刺转化版（promo v2.0 / 对标实拍设计稿 R1564 & R1568）。

特色：
  1. 左上角紧凑官方 LOGO 徽标 + 高明度橘红放射线能量首屏（完美融合全幅 hero_bg）；
  2. 引入「马善政毛笔楷书 Ma Shan Zheng」+ 粗朱红/白外描边 + 亮金渐层立体主标；
  3. 紧凑双栏高转化卡片 + 暖金渐变大价格课表卡 + 醒目底部行动条与二维码。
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
                return im.getchannel('A').getextrema()[0] < 245
    except Exception:
        pass
    return False


def img(path, cls, alt):
    return f'<img class="{cls}" src="{kit.data_uri(ROOT / path)}" alt="{escape(alt)}">'


def title_size(val: str) -> int:
    n = len(val or '')
    if n <= 6:
        return 116
    if n <= 10:
        return 96
    return 80


CSS = '''
__FONTS__
__DISPLAY_FONT__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#fff4e2}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei',sans-serif;color:#2e2524;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;overflow:hidden;
  background:radial-gradient(ellipse at 10% 60%,#ffe08a55 0,transparent 35%),linear-gradient(180deg,#fff5e4 0%,#ffe9cf 100%)}
.hero{position:relative;padding:24px 44px 72px;color:#fff;text-align:center;overflow:hidden;background:__HERO_BG__}
.hero:before{content:'';position:absolute;inset:-40% -20% auto;height:140%;background:repeating-conic-gradient(from 0deg at 50% 40%,#fff3c718 0 12deg,transparent 12deg 28deg);pointer-events:none;z-index:0}
.hero:after{content:'';position:absolute;left:-70px;right:-70px;bottom:-54px;height:90px;background:#fff5e4;border-radius:50%;z-index:1}
.hero-top{position:relative;z-index:3;display:flex;align-items:center;justify-content:space-between}
.logo-tab{background:#fffffffa;padding:7px 16px;border-radius:12px;box-shadow:0 6px 16px #a8290833}
.logo{display:block;width:246px;height:auto}
.stamp-pill{background:#1b68e0;color:#fff;border:2.5px solid #fff8dc;border-radius:999px;padding:7px 24px;font-family:Arial,Poster,sans-serif;font-size:32px;line-height:1.15;font-weight:900;box-shadow:4px 5px 0 #9c1f08;transform:rotate(2deg);white-space:nowrap}
.hero-stage{position:relative;z-index:2;margin-top:10px;display:flex;flex-direction:column;align-items:center}
.hero-stage.with-art{display:grid;grid-template-columns:1fr 264px;gap:16px;align-items:center;text-align:left}
.hero-copy{display:flex;flex-direction:column;align-items:center}
.hero-stage.with-art .hero-copy{align-items:flex-start}
.eyebrow{font-family:Arial,Poster,sans-serif;font-size:22px;line-height:1.3;font-weight:700;letter-spacing:2.5px;color:#ffecc9;margin-bottom:4px}
.event-banner{display:inline-block;background:linear-gradient(90deg,#fff9d9,#ffe169);color:#b0200b;padding:5px 26px;border-radius:999px;font-family:Arial,Poster,sans-serif;font-size:38px;line-height:1.2;font-weight:900;box-shadow:0 5px 0 #b82b0c}
.brush-title{position:relative;display:inline-block;margin-top:6px;font-family:PosterDisplay,Poster,sans-serif;font-size:__TITLE_SIZE__px;line-height:1.14;letter-spacing:4px}
.brush-title .art-stroke{position:absolute;inset:0;padding:4px 18px;color:#a81608;-webkit-text-stroke:16px #a81608;paint-order:stroke fill;text-shadow:0 7px 0 #700a02,0 14px 24px rgba(105,12,0,.4)}
.brush-title .art-fill{position:relative;z-index:1;display:inline-block;padding:4px 18px;background:linear-gradient(180deg,#ffffff 25%,#ffe675 88%,#ffb42e 100%);-webkit-background-clip:text;color:transparent}
.sub-ribbon{margin-top:12px;display:inline-block;background:#fff7cf;border:2.5px solid #ffdf73;border-radius:12px;padding:8px 28px;font-size:31px;line-height:1.35;font-weight:900;color:#b8280b;box-shadow:0 6px 0 #b32d0d;transform:rotate(-1deg)}
.hero-art{display:block;width:254px;max-height:254px;object-fit:contain;justify-self:center;filter:drop-shadow(0 14px 24px #75190444)}
.hero-art.carded{width:240px;background:#fff;padding:10px;border-radius:20px;border:3px solid #fff8dc;box-shadow:0 14px 28px #75190438;filter:none;transform:rotate(-3deg)}
.main{position:relative;z-index:2;padding:0 44px}
.hl-card{margin:-42px 0 18px;background:#fffffffa;border:2px solid #ffb982;border-radius:18px;padding:16px 24px;box-shadow:0 10px 24px #cc48141c;text-align:center}
.hl-txt{font-size:29px;line-height:1.4;font-weight:900;color:#c9320e}
.tags{display:flex;gap:10px;margin-top:10px;justify-content:center;flex-wrap:wrap}
.tag{font-size:23px;line-height:1.3;font-weight:800;color:#fff;background:linear-gradient(90deg,#ff6526,#ff3c26);border-radius:999px;padding:5px 18px}
.stats-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-top:14px;padding-top:14px;border-top:1.5px dashed #ffd1ac}
.stat-box{text-align:center}
.stat-num{font-family:Arial,sans-serif;font-size:52px;line-height:1;font-weight:900;color:#e63014}
.stat-unit{font-size:24px;font-weight:900;color:#9c2c0e;margin-left:3px}
.stat-lbl{font-size:23px;line-height:1.35;font-weight:700;color:#593e34;margin-top:4px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
.card{background:#fff;border:2px solid #ffc799;border-radius:18px;padding:22px 22px 20px;box-shadow:0 8px 0 #ffe0b5;position:relative;display:flex;flex-direction:column}
.card-blue{border-color:#b8d6ff;box-shadow:0 8px 0 #d5e8ff}
.cap{display:inline-block;align-self:flex-start;background:linear-gradient(90deg,#ff5e24,#ff2e2e);color:#fff;font-size:26px;line-height:1.3;font-weight:900;padding:5px 22px;border-radius:999px;margin-bottom:14px}
.cap.blue{background:linear-gradient(90deg,#1a6ae3,#3498ff)}
.aud-body{flex:1;display:flex;flex-direction:column;justify-content:center;gap:12px}
.aud-p{font-size:25px;line-height:1.55;font-weight:600;color:#273b5e;display:flex;gap:10px;align-items:flex-start;background:#f3f8ff;border-radius:12px;padding:12px 14px;border-left:4px solid #2478eb}
.aud-p+.aud-p{margin-top:0}
.chk{flex:0 0 26px;height:26px;border-radius:50%;background:#1e6ee5;color:#fff;font-size:16px;font-weight:900;display:grid;place-items:center;margin-top:5px}
.feat-item+.feat-item{margin-top:10px;padding-top:10px;border-top:1px dashed #ffd5b5}
.feat-item h3{font-size:26px;line-height:1.35;font-weight:900;color:#cc3012;margin-bottom:2px}
.feat-item p{font-size:23px;line-height:1.5;font-weight:500;color:#4a4548}
.ticket{margin-top:18px;background:#fff;border:2px solid #ffb278;border-radius:18px;overflow:hidden;box-shadow:0 8px 0 #ffe0ad}
.ticket-head{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 24px;background:linear-gradient(90deg,#ffede0,#ffe0ad);border-bottom:2px dashed #e59e62}
.ticket-title{font-size:28px;font-weight:900;color:#b82a0a}
.price{font-family:Arial,Poster,sans-serif;font-size:48px;line-height:1.1;font-weight:900;color:#e62614;white-space:nowrap}
.price-note{font-size:23px;line-height:1.35;font-weight:700;color:#993e12}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:25px;line-height:1.4}
th{background:#fff8ec;color:#a83310;font-weight:900;padding:11px 8px;text-align:center;border-bottom:1.5px solid #ffd8b5}
td{padding:12px 8px;text-align:center;border-bottom:1px solid #f5e5d5;font-weight:600;color:#2e2524}
tr:last-child td{border-bottom:0}
td:first-child{color:#1b60cf;font-weight:900}
.bonus-bar{margin-top:16px;background:#fff3c4;border:2px solid #ff9b29;border-radius:12px;padding:11px 18px;display:flex;align-items:center;gap:12px}
.bonus-pill{flex:none;background:#e62e14;color:#fff;font-size:23px;font-weight:900;padding:5px 15px;border-radius:999px;white-space:nowrap}
.bonus-txt{font-size:25px;line-height:1.45;font-weight:800;color:#822607;min-width:0;flex:1}
.t-sec{margin-top:18px;background:#fff;border:2px solid #d5e2f0;border-radius:18px;padding:16px 20px}
.t-grid{display:grid;gap:14px}
.t-grid.two{grid-template-columns:1fr 1fr}
.t-card{display:flex;gap:16px;align-items:center}
.t-card+.t-card{padding-top:12px;border-top:1px dashed #d8e5f2}
.t-grid.two .t-card+.t-card{padding-top:0;border-top:0;border-left:1.5px dashed #d8e5f2;padding-left:14px}
.portrait{flex:0 0 128px;width:128px;height:144px;border-radius:12px;object-fit:cover;border:3px solid #ff6328}
.t-info{flex:1;min-width:0}
.t-name{font-size:28px;line-height:1.35;font-weight:900;color:#1e5ec9;margin-bottom:6px}
.bio{font-size:24px;line-height:1.5;font-weight:500;color:#3c4657}
.bio+.bio{margin-top:4px}
.bio:before{content:'•';color:#ff5424;font-weight:900;margin-right:8px}
.footer{margin-top:20px;padding:22px 44px 26px;background:linear-gradient(110deg,#ff5624,#df241b);color:#fff;display:flex;align-items:center;gap:20px}
.cta-pill{flex:1;min-width:0;display:flex;align-items:center;justify-content:space-between;gap:16px;background:#ffe46e;border:3px solid #fff7cc;border-radius:999px;padding:13px 26px;color:#8f1f07;box-shadow:0 6px 0 #a31908}
.cta-copy{min-width:0;flex:1}
.cta-main{font-family:PosterDisplay,Poster,sans-serif;font-size:42px;line-height:1.2;color:#8f1f07;padding-right:8px}
.cta-note{margin-top:4px;font-size:23px;line-height:1.35;font-weight:800;color:#b83110}
.cta-arr{font-family:Arial,sans-serif;font-size:40px;font-weight:900;flex:none}
.qr-wrap{flex:0 0 154px;background:#fff;padding:10px;border-radius:14px;border:2px solid #ffe46e}
.qr{display:block;width:130px;height:130px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster">']
    b.append('<header class="hero"><div class="hero-top">')
    b.append('<div class="logo-tab"><img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO"></div>')
    if F.get('hero_stamp'):
        b.append(t('hero_stamp', 'stamp-pill'))
    b.append('</div>')

    art_path = C.get('hero_art')
    art_uri = asset_uri(art_path)
    art_cls = 'hero-art' if _has_alpha(art_path) else 'hero-art carded'
    art_html = f'<img class="{art_cls}" src="{art_uri}" alt="课程主视觉">' if art_uri else ''
    st_cls = 'hero-stage with-art' if art_html else 'hero-stage'

    b.append(f'<div class="{st_cls}"><div class="hero-copy">')
    if F.get('eyebrow'):
        b.append(t('eyebrow', 'eyebrow'))
    b.append(t('event', 'event-banner'))
    b.append(kit.art_title_html('title', F['title'], cls='brush-title', tag='h1'))
    if F.get('subtitle'):
        b.append(t('subtitle', 'sub-ribbon'))
    b.append(f'</div>{art_html}</div></header>')

    b.append('<main class="main">')

    stats = [s for s in (C.get('stats') or []) if isinstance(s, dict) and s.get('num')]
    if F.get('highlight') or C.get('tags') or stats:
        b.append('<section class="hl-card">')
        if F.get('highlight'):
            b.append(t('highlight', 'hl-txt'))
        if C.get('tags'):
            b.append('<div class="tags">' + ''.join(t(f'tags.{i}', 'tag') for i in range(len(C['tags']))) + '</div>')
        if stats:
            b.append('<div class="stats-row">')
            for i, _ in enumerate(stats):
                unit = t(f'stats.{i}.unit', 'stat-unit', 'span') if F.get(f'stats.{i}.unit') else ''
                lbl = t(f'stats.{i}.label', 'stat-lbl') if F.get(f'stats.{i}.label') else ''
                b.append(f'<div class="stat-box"><div>{t(f"stats.{i}.num", "stat-num", "span")}{unit}</div>{lbl}</div>')
            b.append('</div>')
        b.append('</section>')

    if C.get('features') or C.get('audience'):
        b.append('<section class="split">' if (C.get('features') and C.get('audience')) else '<section style="margin-top:16px">')
        if C.get('features'):
            b.append('<article class="card">' + t('features_heading', 'cap', 'h2'))
            for i in range(len(C['features'])):
                b.append(f'<div class="feat-item">{t(f"features.{i}.title", "", "h3")}{t(f"features.{i}.text", "", "p")}</div>')
            b.append('</article>')
        if C.get('audience'):
            b.append('<article class="card card-blue">' + t('audience_heading', 'cap blue', 'h2') + '<div class="aud-body">')
            for i in range(len(C['audience'])):
                b.append(f'<div class="aud-p"><span class="chk" aria-hidden="true">✓</span><span style="min-width:0;flex:1">{t(f"audience.{i}", "", "span")}</span></div>')
            b.append('</div></article>')
        b.append('</section>')

    if C.get('schedule'):
        b.append('<section class="ticket schedule"><div class="ticket-head">')
        b.append(t('schedule_heading', 'ticket-title', 'h2'))
        if F.get('price'):
            note = t('price_note', 'price-note') if F.get('price_note') else ''
            b.append(f'<div style="text-align:right">{t("price", "price")}{note}</div>')
        b.append('</div><table><thead><tr>' + ''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
        for r, row in enumerate(C['schedule']):
            b.append('<tr>' + ''.join(
                t(f'schedule.{r}.{c}', '', 'td', html=escape(v).replace('（', '<br>（')) for c, v in enumerate(row)) + '</tr>')
        b.append('</tbody></table></section>')

    bonus = C.get('bonus')
    if isinstance(bonus, dict) and F.get('bonus.text'):
        lbl = t('bonus.label', 'bonus-pill') if F.get('bonus.label') else '<div class="bonus-pill" aria-hidden="true">报名加赠</div>'
        b.append(f'<section class="bonus-bar">{lbl}{t("bonus.text", "bonus-txt")}</section>')
    elif isinstance(bonus, str) and F.get('bonus'):
        b.append(f'<section class="bonus-bar"><div class="bonus-pill" aria-hidden="true">报名加赠</div>{t("bonus", "bonus-txt")}</section>')

    if C.get('teachers'):
        gcls = 't-grid two' if len(C['teachers']) >= 2 else 't-grid'
        b.append('<section class="t-sec">' + t('teacher_heading', 'cap blue', 'h2') + f'<div class="{gcls}">')
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            bios = ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j, val in enumerate(teacher.get('bio', [])) if val)
            b.append(f'<article class="t-card">{photo}<div class="t-info">{t(f"teachers.{i}.name", "t-name", "h3")}{bios}</div></article>')
        b.append('</div></section>')

    b.append('</main>')

    qr = f'<div class="qr-wrap">{img(C["qr"], "qr", "咨询二维码")}</div>' if C.get('qr') else ''
    cta_note = t('cta_note', 'cta-note') if F.get('cta_note') else ''
    b.append(f'<footer class="footer"><div class="cta-pill"><div class="cta-copy">{t("cta", "cta-main")}{cta_note}</div><span class="cta-arr" aria-hidden="true">→</span></div>{qr}</footer>')
    b.append('</div>')
    return ''.join(b)


def main():
    text_pool = kit.copy_text(C) + NAME
    fonts = kit.font_faces_css(text_pool, A)
    disp = kit.display_font_css(text_pool, A, style='brush')
    bg_uri = asset_uri(C.get('hero_bg'))
    hero_bg_css = (
        f"linear-gradient(120deg,#ff4d1ab8,#ff842480),url('{bg_uri}') center/cover no-repeat"
        if bg_uri else
        'radial-gradient(circle at 50% 28%,#ffa62b 0%,#ff5924 62%,#dc2416 100%)'
    )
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
