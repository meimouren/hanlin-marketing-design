"""商业海报脚本 · 暖橙红金灵动转化风（promo / 灵感源自 AMC10-12 报名倒计时灵动强化版 & S05/S06）。

流程：读取 文案底稿.json → 子集字体并内嵌 → 生成 *_可编辑.html → 调用 poster_kit 核验并导出。
支持可选 hero_bg（如橘金丝绸光波背景）与 hero_art（如立体奖杯/丝带/工具无字插画）；留空时自动渲染内置光波装饰 SVG。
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


def heading(key):
    return f'<div class="sec-row">{t(key, "sec-title", "h2")}<span class="sec-rule" aria-hidden="true"></span></div>'


def event_font_size(text_val: str) -> int:
    n = len(text_val or '')
    if n <= 6:
        return 116
    if n <= 12:
        return 84
    return 60


HERO_BURST_SVG = '''
<svg class="hero-svg" viewBox="0 0 340 340" fill="none" aria-hidden="true">
  <path d="M28 242C90 120 220 74 322 108" stroke="#fff6cf" stroke-width="14" stroke-linecap="round" opacity=".55"/>
  <path d="M44 274C126 164 236 126 326 154" stroke="#ffe169" stroke-width="8" stroke-linecap="round" opacity=".8"/>
  <g transform="translate(88 92)">
    <polygon points="86,0 112,56 172,62 126,104 140,164 86,132 32,164 46,104 0,62 60,56" fill="#fff7cf" stroke="#d9461a" stroke-width="4" stroke-linejoin="round"/>
    <polygon points="86,26 102,62 140,66 111,93 120,132 86,112 52,132 61,93 32,66 70,62" fill="#ffd23f"/>
  </g>
  <rect x="44" y="54" width="26" height="26" rx="4" transform="rotate(24 57 67)" fill="#2068df" stroke="#fff" stroke-width="3"/>
  <rect x="274" y="246" width="22" height="22" rx="4" transform="rotate(-18 285 257)" fill="#fff" opacity=".9"/>
  <circle cx="68" cy="242" r="11" fill="#2068df" stroke="#fff" stroke-width="3"/>
  <circle cx="294" cy="76" r="10" fill="#ffe77a"/>
</svg>
'''


CSS = '''
__FONTS__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#fff8eb}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif;color:#28354c;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;overflow:hidden;
  background:radial-gradient(ellipse at 0% 48%,#ffdb8366 0,transparent 30%),
             radial-gradient(ellipse at 105% 70%,#ffdfc988 0,transparent 32%),#fff8eb}
.header{background:#fff;padding:20px 56px;display:flex;align-items:center;justify-content:space-between;border-bottom:2px solid #ffe0c7}
.logo{display:block;width:356px;height:auto}
.header-tag{font-size:24px;line-height:1.4;font-weight:800;color:#df4b1f;border:2px solid #ffbfa0;padding:8px 20px;border-radius:999px;background:#fff8ec;transform:rotate(2deg);white-space:nowrap}
.hero{position:relative;padding:38px 56px 50px;color:#fff;overflow:hidden;isolation:isolate;background:__HERO_BG__}
.hero:before{content:'';position:absolute;z-index:0;width:440px;height:440px;border:2px solid #ffb982;border-radius:50%;right:-210px;top:-210px;
  box-shadow:0 0 0 38px #ff6e2b00,0 0 0 40px #ffb982,0 0 0 78px #ff6e2b00,0 0 0 80px #ffb982}
.hero-grid{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:24px}
.hero-left{flex:1;min-width:0}
.eyebrow{font-family:Arial,Poster,sans-serif;font-size:24px;line-height:1.35;font-weight:700;letter-spacing:2px;color:#fff2c9;margin-bottom:6px}
.hero-event{font-family:Arial,Poster,sans-serif;font-size:__EVENT_SIZE__px;line-height:1.05;font-weight:900;letter-spacing:-3px;color:#fff;text-shadow:0 4px 0 #d9481c;padding-right:10px}
.title{margin-top:8px;font-size:88px;line-height:1.18;font-weight:900;letter-spacing:2px;color:#fff;text-shadow:0 5px 0 #d6451a}
.subtitle{margin-top:16px;font-size:38px;line-height:1.4;font-weight:800;color:#fff5bf}
.hero-right{flex:0 0 330px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.hero-stamp-wrap{position:relative;z-index:3;align-self:flex-end;margin-bottom:-22px;display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.hero-stamp-label{background:#216ee4;border:2.5px solid #fff7e9;box-shadow:5px 6px 0 #c94115;padding:5px 18px;color:#fff;font-size:24px;font-weight:800;letter-spacing:3px;transform:rotate(-5deg)}
.hero-stamp{font-family:Arial,Poster,sans-serif;font-size:88px;line-height:1;font-weight:900;letter-spacing:-3px;color:#fffdf2;-webkit-text-stroke:2.5px #d44118;text-shadow:6px 8px 0 #bf350d;transform:rotate(-4deg);padding:0 8px}
.hero-art{display:block;width:320px;max-height:320px;object-fit:contain;position:relative;z-index:2;transform:rotate(-5deg);filter:drop-shadow(0 16px 26px #b5340d55)}
.hero-art.carded{width:304px;max-height:304px;background:#fff;padding:12px;border-radius:22px;border:3px solid #fff5cf;box-shadow:7px 9px 0 #c93b12;filter:none;transform:rotate(-3.5deg)}
.hero-svg{display:block;width:320px;height:320px;position:relative;z-index:2}
.ribbon{position:relative;z-index:3;margin-top:26px;padding:15px 28px;background:#fff8d2;border:2px solid #fff;color:#a82f12;font-size:36px;line-height:1.4;font-weight:900;letter-spacing:1.5px;text-align:center;transform:rotate(-1.2deg);box-shadow:0 7px 0 #d44b1d99}
.hero-tags{display:flex;gap:12px;margin-top:22px;flex-wrap:wrap;justify-content:center}
.tag{font-size:25px;line-height:1.35;font-weight:800;color:#fff;background:#ffffff29;border:1.5px solid #ffffff88;border-radius:999px;padding:6px 20px}
.main{padding:34px 56px 0}
.sec{margin-top:38px}
.sec-row{display:flex;align-items:center;gap:20px;margin-bottom:20px}
.sec-title{font-size:42px;line-height:1.35;font-weight:900;color:#283c5b;white-space:nowrap}
.sec-rule{height:5px;flex:1;background:linear-gradient(90deg,#ffab48,#ffd37c,transparent);border-radius:6px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:20px;margin-bottom:32px}
.stat-card{background:#fff;border:2px solid #ffc093;border-radius:18px;padding:20px 24px;box-shadow:0 8px 0 #ffe5bd}
.stat-val{display:flex;align-items:baseline;gap:8px;white-space:nowrap}
.stat-num{font-family:Arial,sans-serif;font-size:96px;line-height:1.04;font-weight:900;letter-spacing:-4px;color:#ed4a25}
.stat-unit{font-size:30px;font-weight:800;color:#a94c24}
.stat-label{margin-top:6px;font-size:27px;line-height:1.5;font-weight:700;color:#4f5d73}
.trust{padding:24px 28px;border:2px solid #ffdfc4;border-radius:20px;background:#fff;box-shadow:0 10px 24px #d97b2112}
.trust-item{display:flex;align-items:flex-start;gap:16px}
.trust-item+.trust-item{margin-top:16px;padding-top:16px;border-top:1px dashed #ffd8bd}
.check{width:36px;height:36px;border-radius:50%;background:#226ad9;flex:none;position:relative;margin-top:7px}
.check:after{content:'';position:absolute;left:9px;top:9px;width:16px;height:9px;border-left:4px solid #fff;border-bottom:4px solid #fff;transform:rotate(-45deg)}
.body{font-size:30px;line-height:1.65;font-weight:600;color:#2e415e;min-width:0;flex:1}
.benefits{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:4px 0}
.benefit{padding:24px 26px 26px;border-radius:18px;background:#fff2db;border:2px solid #ffbe88;border-top:7px solid #ff763d;box-shadow:4px 7px 0 #efb46e38;transform:rotate(-0.8deg);min-width:0}
.benefit:nth-child(even){background:#eaf3ff;border-color:#bdd8ff;border-top-color:#347ae5;box-shadow:4px 7px 0 #a8c8f638;transform:rotate(0.8deg)}
.benefit.wide{grid-column:1/-1;transform:none;background:linear-gradient(110deg,#fff2db,#fff9ee)}
.benefit h3{font-size:36px;line-height:1.35;font-weight:900;color:#c84c23;margin-bottom:10px}
.benefit:nth-child(even) h3{color:#205ab5}
.benefit p{font-size:29px;line-height:1.62;font-weight:500;color:#4e5768}
.ticket{border:2px solid #ffb487;border-radius:22px;background:#fff;box-shadow:7px 10px 0 #ffdb95;overflow:hidden}
.ticket-head{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:22px 30px;background:linear-gradient(112deg,#fff1c8,#ffe3b3);border-bottom:2px dashed #e5b187}
.price{font-family:Arial,Poster,sans-serif;font-size:60px;line-height:1.15;font-weight:900;color:#ed4a25;white-space:nowrap}
.price-note{font-size:27px;line-height:1.45;font-weight:700;color:#a94c24;text-align:right;min-width:0}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:29px;line-height:1.45}
th{background:#fff8eb;color:#b84518;font-weight:900;padding:15px 10px;text-align:center;border-bottom:2px solid #ffd8b8}
td{padding:19px 10px;text-align:center;border-bottom:1px solid #f0e3d6;font-weight:600;color:#28354c}
tr:last-child td{border-bottom:0}
td:first-child{color:#205ab5;font-weight:800}
.bonus-bar{margin-top:34px;padding:18px 24px;background:#fff0c2;border:2px solid #ffbe5e;border-radius:14px;display:flex;align-items:center;gap:18px}
.bonus-badge{flex:none;background:#ed4a25;color:#fff;font-size:26px;font-weight:900;padding:8px 20px;border-radius:999px;white-space:nowrap}
.bonus-text{font-size:30px;line-height:1.5;font-weight:800;color:#9c3c12;min-width:0;flex:1}
.teacher-card{background:#fff;border:2px solid #d5e2f0;border-radius:20px;padding:26px 30px;display:flex;gap:26px;align-items:flex-start;box-shadow:0 8px 0 #d9e8f280}
.teacher-card+.teacher-card{margin-top:20px}
.portrait{flex:0 0 182px;width:182px;height:182px;border-radius:50%;object-fit:cover;border:5px solid #ff763d;box-shadow:0 0 0 5px #fff2db}
.teacher-info{flex:1;min-width:0}
.teacher-info h3{font-size:36px;line-height:1.4;font-weight:900;color:#205ab5;margin-bottom:10px}
.bio{font-size:29px;line-height:1.65;color:#394b65;font-weight:500}
.bio+.bio{margin-top:8px}
.bio:before{content:'';display:inline-block;width:10px;height:10px;border-radius:50%;background:#ff763d;margin-right:12px;vertical-align:middle}
.footer{margin-top:44px;padding:34px 56px 38px;display:flex;align-items:center;gap:28px;
  background:radial-gradient(ellipse at 10% 110%,#ffc34b,transparent 55%),linear-gradient(115deg,#ff8733,#ff5c2a)}
.footer-copy{flex:1;min-width:0}
.cta-pill{display:flex;align-items:center;justify-content:space-between;gap:18px;background:#ffe476;border:2.5px solid #fff2ba;border-radius:999px;padding:16px 30px 18px;color:#9f3417;font-size:43px;line-height:1.35;font-weight:900;box-shadow:0 7px 0 #d94d1c;transform:rotate(-0.8deg)}
.cta-arrow{font-family:Arial,sans-serif;font-size:46px;font-weight:400;flex:none}
.cta-note{margin-top:18px;font-size:28px;line-height:1.5;font-weight:700;color:#fff6e8;letter-spacing:1.5px;text-align:center}
.qr-wrap{flex:0 0 218px;background:#fff;padding:14px;border-radius:18px;box-shadow:0 8px 0 #d94d1c}
.qr{display:block;width:190px;height:190px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster">']
    b.append(
        '<header class="header">'
        '<img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO">'
        '<div class="header-tag" aria-hidden="true">限时招生 · 精品课程</div>'
        '</header>'
    )

    art_path = C.get('hero_art')
    art_uri = asset_uri(art_path)
    art_cls = 'hero-art' if _has_alpha(art_path) else 'hero-art carded'
    visual = (
        f'<img class="{art_cls}" src="{art_uri}" alt="课程立体主视觉">'
        if art_uri else HERO_BURST_SVG
    )
    stamp = (
        f'<div class="hero-stamp-wrap"><span class="hero-stamp-label" aria-hidden="true">核心亮点</span>{t("hero_stamp", "hero-stamp")}</div>'
        if F.get('hero_stamp') else ''
    )

    b.append('<section class="hero"><div class="hero-grid"><div class="hero-left">')
    if F.get('eyebrow'):
        b.append(t('eyebrow', 'eyebrow'))
    b.append(t('event', 'hero-event'))
    b.append(t('title', 'title', 'h1'))
    if F.get('subtitle'):
        b.append(t('subtitle', 'subtitle'))
    b.append(f'</div><div class="hero-right">{stamp}{visual}</div></div>')

    if F.get('highlight'):
        b.append(t('highlight', 'ribbon'))
    if C.get('tags'):
        b.append('<div class="hero-tags">' + ''.join(t(f'tags.{i}', 'tag') for i in range(len(C['tags']))) + '</div>')
    b.append('</section>')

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
        b.append('<section class="sec">' + heading('audience_heading') + '<div class="trust">')
        for i in range(len(C['audience'])):
            b.append(f'<div class="trust-item"><span class="check" aria-hidden="true"></span>{t(f"audience.{i}", "body")}</div>')
        b.append('</div></section>')

    if C.get('features'):
        feats = C['features']
        odd = len(feats) % 2 == 1
        b.append('<section class="sec">' + heading('features_heading') + '<div class="benefits">')
        for i, _ in enumerate(feats):
            wide = ' wide' if (odd and i == len(feats) - 1) else ''
            b.append(
                f'<article class="benefit{wide}">'
                f'{t(f"features.{i}.title", "", "h3")}'
                f'{t(f"features.{i}.text", "", "p")}'
                f'</article>'
            )
        b.append('</div></section>')

    if C.get('schedule'):
        b.append('<section class="sec schedule">' + heading('schedule_heading') + '<div class="ticket">')
        if F.get('price'):
            note = t('price_note', 'price-note') if F.get('price_note') else ''
            b.append(f'<div class="ticket-head">{t("price", "price")}{note}</div>')
        b.append('<table><thead><tr>' + ''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
        for r, row in enumerate(C['schedule']):
            b.append('<tr>' + ''.join(
                t(f'schedule.{r}.{c}', '', 'td', html=escape(v).replace('（', '<br>（')) for c, v in enumerate(row)) + '</tr>')
        b.append('</tbody></table></div></section>')

    bonus = C.get('bonus')
    if isinstance(bonus, dict) and F.get('bonus.text'):
        lbl = t('bonus.label', 'bonus-badge') if F.get('bonus.label') else ''
        b.append(f'<section class="bonus-bar">{lbl}{t("bonus.text", "bonus-text")}</section>')
    elif isinstance(bonus, str) and F.get('bonus'):
        b.append(f'<section class="bonus-bar"><span class="bonus-badge" aria-hidden="true">报名加赠</span>{t("bonus", "bonus-text")}</section>')

    if C.get('teachers'):
        b.append('<section class="sec">' + heading('teacher_heading'))
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            bios = ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j, val in enumerate(teacher.get('bio', [])) if val)
            b.append(f'<article class="teacher-card">{photo}<div class="teacher-info">{t(f"teachers.{i}.name", "", "h3")}{bios}</div></article>')
        b.append('</section>')

    b.append('</main>')

    qr = f'<div class="qr-wrap">{img(C["qr"], "qr", "咨询二维码")}</div>' if C.get('qr') else ''
    cta_note = t('cta_note', 'cta-note') if F.get('cta_note') else ''
    b.append(
        f'<footer class="footer"><div class="footer-copy">'
        f'<div class="cta-pill">{t("cta", "", "span")}<span class="cta-arrow" aria-hidden="true">→</span></div>'
        f'{cta_note}</div>{qr}</footer>'
    )
    b.append('</div>')
    return ''.join(b)


def main():
    fonts = kit.font_faces_css(kit.copy_text(C) + NAME, A)
    bg_uri = asset_uri(C.get('hero_bg'))
    hero_bg_css = (
        f"linear-gradient(115deg,#ff5e25aa,#ff8c2c77),url('{bg_uri}') center/cover no-repeat"
        if bg_uri else
        'radial-gradient(circle at 88% 18%,#ffda6e88 0,transparent 46%),linear-gradient(135deg,#ff5a23 0%,#ff8b2c 100%)'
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
