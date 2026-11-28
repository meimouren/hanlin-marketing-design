"""商业海报脚本 · 公众号蓝金学霸冲刺版（sprint v2.0 / 对标实拍设计稿 R1533 & R1534）。

特色：
  1. 去网页大顶栏，官方 LOGO 紧凑置入左上角报头胶囊，首屏居中爆发式排版；
  2. 引入开源商用字体「得意黑 Smiley Sans」+ PS 级双层粗白描边/渐变立体字效；
  3. 全幅淡蓝坐标方格与手绘数理公式/几何曲线通底；
  4. 配备金色麦穗战绩勋章(stats)、跨边立体渐变胶囊头、亮点+人群高密度并排双栏与高转化行动底栏。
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


def event_size(val: str) -> int:
    n = len(val or '')
    if n <= 6:
        return 134
    if n <= 11:
        return 108
    return 72


def title_size(val: str) -> int:
    n = len(val or '')
    if n <= 6:
        return 106
    if n <= 10:
        return 90
    return 76


# 通底数理手稿与光束 SVG（纯装饰 aria-hidden="true"）
MATH_BG_SVG = '''
<svg class="math-bg" viewBox="0 0 1080 2200" preserveAspectRatio="xMidYMin slice" fill="none" aria-hidden="true">
  <g stroke="#2184e8" stroke-opacity=".14" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M760 120h230M875 40v170M772 120c28-55 56-55 84 0s56 55 84 0"/>
    <polygon points="940,360 1030,490 845,490" stroke-dasharray="6 5"/>
    <path d="M940 360l-32 130M940 360l-95 130M940 360l90 130"/>
    <circle cx="155" cy="1460" r="68"/>
    <path d="M68 1460h174M155 1372v176"/>
    <path d="M840 1640q70-95 140 0t100 0" stroke-dasharray="5 6"/>
    <rect x="64" y="880" width="96" height="96" transform="rotate(-14 112 928)"/>
  </g>
</svg>
'''

# 金色麦穗 SVG（左右环抱统计数字）
WHEAT_SVG = '''
<svg class="wheat-ring" viewBox="0 0 280 118" preserveAspectRatio="xMidYMid meet" fill="none" aria-hidden="true">
  <defs>
    <linearGradient id="wg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffd966"/><stop offset="100%" stop-color="#e39214"/>
    </linearGradient>
  </defs>
  <g fill="url(#wg)">
    <path d="M52 104C22 86 14 52 24 14" stroke="url(#wg)" stroke-width="3" stroke-linecap="round" fill="none"/>
    <ellipse cx="24" cy="18" rx="4.6" ry="10" transform="rotate(-12 24 18)"/>
    <ellipse cx="13" cy="36" rx="5" ry="10.5" transform="rotate(-32 13 36)"/>
    <ellipse cx="27" cy="38" rx="4.3" ry="9" transform="rotate(14 27 38)"/>
    <ellipse cx="11" cy="58" rx="5" ry="10.5" transform="rotate(-48 11 58)"/>
    <ellipse cx="26" cy="59" rx="4.3" ry="9" transform="rotate(6 26 59)"/>
    <ellipse cx="19" cy="80" rx="5" ry="10" transform="rotate(-64 19 80)"/>
    <ellipse cx="34" cy="81" rx="4.3" ry="9" transform="rotate(-10 34 81)"/>
    <path d="M228 104C258 86 266 52 256 14" stroke="url(#wg)" stroke-width="3" stroke-linecap="round" fill="none"/>
    <ellipse cx="256" cy="18" rx="4.6" ry="10" transform="rotate(12 256 18)"/>
    <ellipse cx="267" cy="36" rx="5" ry="10.5" transform="rotate(32 267 36)"/>
    <ellipse cx="253" cy="38" rx="4.3" ry="9" transform="rotate(-14 253 38)"/>
    <ellipse cx="269" cy="58" rx="5" ry="10.5" transform="rotate(48 269 58)"/>
    <ellipse cx="254" cy="59" rx="4.3" ry="9" transform="rotate(-6 254 59)"/>
    <ellipse cx="261" cy="80" rx="5" ry="10" transform="rotate(64 261 80)"/>
    <ellipse cx="246" cy="81" rx="4.3" ry="9" transform="rotate(10 246 81)"/>
  </g>
</svg>
'''

CHECK_ICON = '<span class="chk" aria-hidden="true">✓</span>'
PEOPLE_SVG = '''
<svg class="aud-illu" viewBox="0 0 96 64" fill="none" aria-hidden="true">
  <circle cx="48" cy="20" r="11" fill="#186ee5"/>
  <path d="M28 54c0-11 9-18 20-18s20 7 20 18z" fill="#186ee5"/>
  <circle cx="22" cy="26" r="8" fill="#5da6ff"/>
  <path d="M8 54c0-8 6-14 14-14 4 0 8 1.5 11 4-4 3-6 6.5-7 10z" fill="#5da6ff"/>
  <circle cx="74" cy="26" r="8" fill="#5da6ff"/>
  <path d="M88 54c0-8-6-14-14-14-4 0-8 1.5-11 4 4 3 6 6.5 7 10z" fill="#5da6ff"/>
</svg>
'''


CSS = '''
__FONTS__
__DISPLAY_FONT__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#e6f3ff}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei',sans-serif;color:#142d56;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;overflow:hidden;
  background-color:#eaf5ff;
  background-image:linear-gradient(#bfe1ff42 1px,transparent 1px),linear-gradient(90deg,#bfe1ff42 1px,transparent 1px),linear-gradient(180deg,#dff1ff 0%,#edf7ff 55%,#dceeff 100%);
  background-size:38px 38px,38px 38px,100% 100%}
.math-bg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.hero{position:relative;z-index:1;padding:24px 44px 74px;text-align:center;color:#fff;overflow:hidden;background:__HERO_BG__}
.hero:before{content:'';position:absolute;inset:-40% -20% auto;height:140%;background:repeating-conic-gradient(from -12deg at 50% 34%,#ffffff12 0 11deg,transparent 11deg 26deg);pointer-events:none;z-index:0}
.hero:after{content:'';position:absolute;left:-80px;right:-80px;bottom:-58px;height:96px;background:#eaf5ff;border-radius:50%;z-index:1}
.hero-top{position:relative;z-index:3;display:flex;align-items:center;justify-content:space-between;min-height:66px}
.logo-tab{background:#fffffffa;padding:8px 18px;border-radius:14px;box-shadow:0 8px 20px #06347a38}
.logo{display:block;width:248px;height:auto}
.stamp-pill{background:linear-gradient(100deg,#ffe059,#ffa722);color:#5c2400;border:2.5px solid #fff8dc;border-radius:999px;padding:7px 22px;font-family:PosterDisplay,Arial,sans-serif;font-size:32px;line-height:1.15;font-weight:900;box-shadow:0 6px 0 #b85d04;transform:rotate(2deg);white-space:nowrap}
.hero-core{position:relative;z-index:2;margin-top:16px;display:flex;flex-direction:column;align-items:center}
.hero-core.with-art{display:grid;grid-template-columns:1fr 270px;align-items:center;gap:18px;text-align:left;padding:6px 12px 0}
.hero-titles{display:flex;flex-direction:column;align-items:center}
.hero-core.with-art .hero-titles{align-items:flex-start}
.eyebrow{font-family:Arial,Poster,sans-serif;font-size:22px;line-height:1.3;font-weight:700;letter-spacing:3px;color:#cdeaff;margin-bottom:4px}
.hero-event{position:relative;display:inline-block;font-family:PosterDisplay,Arial,Poster,sans-serif;font-size:__EVENT_SIZE__px;line-height:1.04;letter-spacing:1px}
.hero-event .art-stroke{position:absolute;inset:0;padding:4px 20px;color:#083a91;-webkit-text-stroke:12px #083a91;paint-order:stroke fill;text-shadow:0 7px 0 #052563,0 14px 24px rgba(4,24,68,.42)}
.hero-event .art-fill{position:relative;z-index:1;display:inline-block;padding:4px 20px;background:linear-gradient(180deg,#ffffff 22%,#ffe578 70%,#ffaf22 100%);-webkit-background-clip:text;color:transparent}
.main-art-title{position:relative;display:inline-block;margin-top:4px;font-family:PosterDisplay,Poster,sans-serif;font-size:__TITLE_SIZE__px;line-height:1.14;letter-spacing:4px}
.main-art-title .art-stroke{position:absolute;inset:0;padding:4px 20px;color:#0842a4;-webkit-text-stroke:10px #0842a4;paint-order:stroke fill;text-shadow:0 7px 0 #052869,0 14px 24px rgba(4,26,76,.42)}
.main-art-title .art-fill{position:relative;z-index:1;display:inline-block;padding:4px 20px;background:linear-gradient(180deg,#ffffff 35%,#dff2ff 100%);-webkit-background-clip:text;color:transparent}
.hero-sub-pill{margin-top:16px;display:inline-flex;align-items:center;justify-content:center;gap:12px;padding:10px 30px;background:linear-gradient(90deg,#083585,#1453ba);border:2.5px solid #ffd85c;border-radius:999px;font-size:32px;line-height:1.35;font-weight:800;color:#ffe675;box-shadow:0 8px 20px #062b6d55}
.hero-art{display:block;width:258px;max-height:258px;object-fit:contain;justify-self:center;filter:drop-shadow(0 16px 26px #04255c55)}
.hero-art.carded{width:242px;background:#fff;padding:10px;border-radius:20px;border:3px solid #fff;box-shadow:0 16px 30px #052c6e44;filter:none;transform:rotate(3deg)}
.main{position:relative;z-index:2;padding:0 44px}
.bridge-card{margin:-44px 0 22px;background:#fffffffa;border:2px solid #96c7fb;border-radius:22px;padding:20px 26px 22px;box-shadow:0 12px 28px #0a57b51c}
.bridge-hl{font-size:25px;line-height:1.4;font-weight:900;color:#0b4ba6;text-align:center}
.tags{display:flex;gap:10px;margin-top:12px;justify-content:center;flex-wrap:wrap}
.tag{font-size:24px;line-height:1.3;font-weight:700;color:#0c57bd;background:#edf6ff;border:1.5px solid #b5d7fb;border-radius:999px;padding:5px 18px}
.wheat-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:14px;padding-top:14px;border-top:1.5px dashed #c1defc}
.wheat-item{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:12px 32px 10px;min-height:118px}
.wheat-ring{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.wheat-val{position:relative;z-index:1;display:flex;align-items:baseline;gap:4px;white-space:nowrap}
.wheat-num{font-family:PosterDisplay,Arial,sans-serif;font-size:56px;line-height:1;color:#e86314;letter-spacing:-1px;padding-right:4px}
.wheat-unit{font-size:25px;font-weight:800;color:#d6550c}
.wheat-lbl{position:relative;z-index:1;margin-top:4px;font-size:23px;line-height:1.35;font-weight:700;color:#173e73;text-align:center}
.sec-card{position:relative;margin-top:34px;background:#fffffffa;border:2px solid #96c7fb;border-radius:22px;padding:34px 26px 22px;box-shadow:0 10px 24px #0b5bc214}
.straddle-row{display:grid;grid-template-columns:1.28fr 0.88fr;gap:20px;align-items:stretch}
.split-col{position:relative;min-width:0}
.split-col+.split-col{border-left:2px dashed #bddafa;padding-left:20px}
.capsule-wrap{position:absolute;left:0;right:0;top:-24px;display:flex;justify-content:center;pointer-events:none}
.split-col .capsule-wrap{top:-58px}
.capsule-head{pointer-events:auto;display:inline-flex;align-items:center;gap:10px;padding:8px 28px;border-radius:999px;font-size:29px;line-height:1.3;font-weight:900;color:#fff;border:2.5px solid #fff;box-shadow:0 6px 14px #0a4ea836;white-space:nowrap}
.capsule-head.orange{background:linear-gradient(90deg,#ff8c1a,#ffb429);color:#fff;text-shadow:0 2px 0 #c96200;box-shadow:0 6px 14px #e87f1244}
.capsule-head.blue{background:linear-gradient(90deg,#0f63dd,#2fa1fb)}
.feat-list{display:grid;gap:11px;margin-top:2px}
.feat-row{display:flex;gap:11px;align-items:flex-start}
.chk{flex:0 0 28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#ffb029,#ff7b14);color:#fff;font-size:20px;font-weight:900;display:grid;place-items:center;margin-top:4px}
.feat-title{font-size:26px;line-height:1.4;font-weight:900;color:#0a4ea8;display:inline}
.feat-sep{font-weight:900;color:#0a4ea8}
.feat-txt{font-size:25px;line-height:1.5;font-weight:500;color:#1e3f6e;display:inline}
.aud-box{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;height:100%;padding-top:4px}
.aud-illu{width:84px;height:56px;flex:none}
.aud-items{width:100%;display:grid;gap:8px}
.aud-p{font-size:25px;line-height:1.5;font-weight:600;color:#1a3d6d;text-align:left;background:#f0f7ff;border-radius:10px;padding:9px 13px;border-left:4px solid #1875e8}
.tbl-clip{overflow:hidden;border-radius:14px;border:1.5px solid #c3dffc}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:26px;line-height:1.4}
th{background:linear-gradient(90deg,#fff1ce,#ffe29e);color:#944500;font-weight:900;padding:12px 8px;text-align:center;border-bottom:2px solid #f0ca7d}
td{padding:13px 8px;text-align:center;border-bottom:1px solid #e1effd;font-weight:600;color:#183a69}
tr:nth-child(even) td{background:#f7fbff}
tr:last-child td{border-bottom:0}
td:first-child{color:#0b56ba;font-weight:900}
.price-bar{margin-top:14px;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:12px 22px;border-radius:12px;background:linear-gradient(95deg,#fff3d2,#ffe09f);border:1.5px dashed #e2a43b}
.price{font-family:PosterDisplay,Arial,sans-serif;font-size:46px;line-height:1.1;color:#e34d08;white-space:nowrap;padding-right:6px}
.price-note{font-size:24px;line-height:1.4;font-weight:700;color:#824204;text-align:right;min-width:0}
.bonus-strip{margin-top:20px;background:#fffffffa;border:2px solid #ffb73b;border-radius:14px;padding:12px 20px;display:flex;align-items:center;gap:14px}
.bonus-tag{flex:none;background:linear-gradient(90deg,#ff8514,#ffab24);color:#fff;font-size:24px;font-weight:900;padding:6px 16px;border-radius:8px;white-space:nowrap}
.bonus-txt{font-size:26px;line-height:1.45;font-weight:700;color:#153b6e;min-width:0;flex:1}
.teacher-grid{display:grid;gap:16px}
.teacher-grid.two{grid-template-columns:1fr 1fr}
.t-card{display:flex;gap:18px;align-items:flex-start;background:#f4f9ff;border:1.5px solid #cde3fb;border-radius:16px;padding:16px 20px}
.portrait{flex:0 0 132px;width:132px;height:152px;border-radius:14px;object-fit:cover;border:3px solid #fff;box-shadow:0 6px 16px #0a4ca828}
.t-info{flex:1;min-width:0}
.t-name{display:inline-block;font-size:29px;line-height:1.35;font-weight:900;color:#fff;background:linear-gradient(90deg,#1262d9,#2f9af7);padding:4px 16px;border-radius:999px;margin-bottom:8px}
.bio{font-size:24px;line-height:1.55;color:#21426d;font-weight:500}
.bio+.bio{margin-top:5px}
.bio:before{content:'◆';color:#ff941a;font-size:18px;margin-right:8px}
.footer{position:relative;z-index:2;margin-top:24px;padding:20px 44px 26px;background:linear-gradient(180deg,transparent,#bde1ff88 30%,#88c8ffaa)}
.cta-pill{display:flex;align-items:center;justify-content:space-between;gap:20px;background:linear-gradient(90deg,#ffe059,#ffa921);border:3px solid #fff9d8;border-radius:999px;padding:14px 24px 14px 32px;box-shadow:0 8px 0 #c77604,0 14px 28px #083d8a33}
.cta-copy{flex:1;min-width:0}
.cta-main{font-family:PosterDisplay,Poster,sans-serif;font-size:44px;line-height:1.2;color:#3d1a00;letter-spacing:1.5px;padding-right:8px}
.cta-sub{margin-top:6px;display:inline-block;background:linear-gradient(90deg,#0e58cc,#197ef0);color:#fff;font-size:24px;line-height:1.35;font-weight:800;padding:6px 20px;border-radius:999px}
.qr-box{flex:0 0 156px;background:#fff;padding:10px;border-radius:14px;border:2px solid #0e58cc}
.qr{display:block;width:132px;height:132px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster">' + MATH_BG_SVG]

    art_path = C.get('hero_art')
    art_uri = asset_uri(art_path)
    art_cls = 'hero-art' if _has_alpha(art_path) else 'hero-art carded'
    hero_art_html = f'<img class="{art_cls}" src="{art_uri}" alt="课程学科主视觉">' if art_uri else ''
    core_cls = 'hero-core with-art' if hero_art_html else 'hero-core'

    b.append('<header class="hero"><div class="hero-top">')
    b.append('<div class="logo-tab"><img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO"></div>')
    if F.get('hero_stamp'):
        b.append(t('hero_stamp', 'stamp-pill'))
    b.append('</div>')

    b.append(f'<div class="{core_cls}"><div class="hero-titles">')
    if F.get('eyebrow'):
        b.append(t('eyebrow', 'eyebrow'))
    b.append(kit.art_title_html('event', F['event'], cls='hero-event', tag='div'))
    b.append(kit.art_title_html('title', F['title'], cls='main-art-title', tag='h1'))
    if F.get('subtitle'):
        b.append(t('subtitle', 'hero-sub-pill'))
    b.append(f'</div>{hero_art_html}</div></header>')

    b.append('<main class="main">')

    # 首屏下方紧贴桥梁卡片（卖点+标签+金色麦穗战绩）
    stats = [s for s in (C.get('stats') or []) if isinstance(s, dict) and s.get('num')]
    if F.get('highlight') or C.get('tags') or stats:
        b.append('<section class="bridge-card">')
        if F.get('highlight'):
            b.append(t('highlight', 'bridge-hl'))
        if C.get('tags'):
            b.append('<div class="tags">' + ''.join(t(f'tags.{i}', 'tag') for i in range(len(C['tags']))) + '</div>')
        if stats:
            b.append('<div class="wheat-grid">')
            for i, _ in enumerate(stats):
                unit = t(f'stats.{i}.unit', 'wheat-unit', 'span') if F.get(f'stats.{i}.unit') else ''
                lbl = t(f'stats.{i}.label', 'wheat-lbl') if F.get(f'stats.{i}.label') else ''
                b.append(f'<article class="wheat-item">{WHEAT_SVG}<div class="wheat-val">{t(f"stats.{i}.num", "wheat-num", "span")}{unit}</div>{lbl}</article>')
            b.append('</div>')
        b.append('</section>')

    # 课程亮点 + 适合人群高密度并排卡
    has_feat = bool(C.get('features'))
    has_aud = bool(C.get('audience'))
    if has_feat or has_aud:
        b.append('<section class="sec-card">')
        if has_feat and has_aud:
            b.append('<div class="straddle-row">')
            b.append('<div class="split-col"><div class="capsule-wrap">' + t('features_heading', 'capsule-head orange', 'h2') + '</div><div class="feat-list">')
            for i in range(len(C['features'])):
                b.append(
                    f'<div class="feat-row">{CHECK_ICON}<div style="min-width:0;flex:1">'
                    f'{t(f"features.{i}.title", "feat-title", "span")}'
                    f'<span class="feat-sep" aria-hidden="true">：</span>'
                    f'{t(f"features.{i}.text", "feat-txt", "span")}</div></div>'
                )
            b.append('</div></div>')
            b.append('<div class="split-col"><div class="capsule-wrap">' + t('audience_heading', 'capsule-head blue', 'h2') + '</div><div class="aud-box">')
            b.append(PEOPLE_SVG + '<div class="aud-items">' + ''.join(t(f'audience.{i}', 'aud-p') for i in range(len(C['audience']))) + '</div></div></div></div>')
        elif has_feat:
            b.append('<div class="capsule-wrap">' + t('features_heading', 'capsule-head orange', 'h2') + '</div><div class="feat-list">')
            for i in range(len(C['features'])):
                b.append(f'<div class="feat-row">{CHECK_ICON}<div style="min-width:0;flex:1">{t(f"features.{i}.title", "feat-title", "span")}<span class="feat-sep" aria-hidden="true">：</span>{t(f"features.{i}.text", "feat-txt", "span")}</div></div>')
            b.append('</div>')
        else:
            b.append('<div class="capsule-wrap">' + t('audience_heading', 'capsule-head blue', 'h2') + '</div><div class="aud-items">')
            b.append(''.join(t(f'audience.{i}', 'aud-p') for i in range(len(C['audience']))) + '</div>')
        b.append('</section>')

    if C.get('schedule'):
        b.append('<section class="sec-card schedule"><div class="capsule-wrap">' + t('schedule_heading', 'capsule-head blue', 'h2') + '</div>')
        b.append('<div class="tbl-clip"><table><thead><tr>' + ''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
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
        lbl = t('bonus.label', 'bonus-tag') if F.get('bonus.label') else '<div class="bonus-tag" aria-hidden="true">报名加赠</div>'
        b.append(f'<section class="bonus-strip">{lbl}{t("bonus.text", "bonus-txt")}</section>')
    elif isinstance(bonus, str) and F.get('bonus'):
        b.append(f'<section class="bonus-strip"><div class="bonus-tag" aria-hidden="true">报名加赠</div>{t("bonus", "bonus-txt")}</section>')

    if C.get('teachers'):
        grid_cls = 'teacher-grid two' if len(C['teachers']) >= 2 else 'teacher-grid'
        b.append('<section class="sec-card"><div class="capsule-wrap">' + t('teacher_heading', 'capsule-head blue', 'h2') + f'</div><div class="{grid_cls}">')
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            bios = ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j, val in enumerate(teacher.get('bio', [])) if val)
            b.append(f'<article class="t-card">{photo}<div class="t-info">{t(f"teachers.{i}.name", "t-name", "h3")}{bios}</div></article>')
        b.append('</div></section>')

    b.append('</main>')

    qr = f'<div class="qr-box">{img(C["qr"], "qr", "咨询二维码")}</div>' if C.get('qr') else ''
    cta_note = t('cta_note', 'cta-sub') if F.get('cta_note') else ''
    b.append(f'<footer class="footer"><div class="cta-pill"><div class="cta-copy">{t("cta", "cta-main")}{cta_note}</div>{qr}</div></footer>')
    b.append('</div>')
    return ''.join(b)


def main():
    text_pool = kit.copy_text(C) + NAME
    fonts = kit.font_faces_css(text_pool, A)
    disp = kit.display_font_css(text_pool, A, style='smiley')
    bg_uri = asset_uri(C.get('hero_bg'))
    hero_bg_css = (
        f"linear-gradient(155deg,#0958d6c4,#188ef08c),url('{bg_uri}') center/cover no-repeat"
        if bg_uri else
        'radial-gradient(circle at 50% 35%,#2ba6ff 0%,#0b62df 64%,#0641a6 100%)'
    )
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
