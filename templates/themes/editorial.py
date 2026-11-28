"""商业海报脚本 · 撞色杂志编辑风（editorial / 灵感源自 CCC 橙绿杂志版 & AMC8 运动编辑版）。

流程：读取 文案底稿.json → 子集字体并内嵌 → 生成 *_可编辑.html → 调用 poster_kit 核验并导出。
支持可选 hero_art（如剪纸/3D无字插画）与 hero_bg（无字首屏背景）；留空时自动渲染杂志几何拼贴 SVG。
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
        return 146
    if n <= 12:
        return 100
    return 68


HERO_COLLAGE_SVG = '''
<svg class="hero-svg" viewBox="0 0 340 340" fill="none" aria-hidden="true">
  <rect x="34" y="42" width="236" height="236" rx="18" transform="rotate(-7 152 160)" fill="#fff5d8" stroke="#262033" stroke-width="4"/>
  <rect x="64" y="28" width="228" height="228" rx="18" transform="rotate(6 178 142)" fill="#91ecc0" stroke="#262033" stroke-width="4"/>
  <circle cx="178" cy="148" r="82" fill="#087e68" stroke="#262033" stroke-width="4"/>
  <polygon points="178,76 238,180 118,180" fill="#ffe56b" stroke="#262033" stroke-width="4" stroke-linejoin="round"/>
  <circle cx="242" cy="84" r="32" fill="#ff6624" stroke="#262033" stroke-width="4"/>
  <path d="M58 262l10 24 24 10-24 10-10 24-10-24-24-10 24-10z" fill="#ffe56b" stroke="#262033" stroke-width="3"/>
  <path d="M286 244l6 14 14 6-14 6-6 14-6-14-14-6 14-6z" fill="#fff5d8"/>
</svg>
'''


CSS = '''
__FONTS__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#fff6e0}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif;color:#262033;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;overflow:hidden;background:#fff6e0}
.header{background:#fff;padding:22px 56px;display:flex;align-items:center;justify-content:space-between;border-bottom:3px solid #262033}
.logo{display:block;width:338px;height:auto}
.folio-tag{font-size:24px;line-height:1.4;font-weight:800;background:#fff1ce;border:2.5px solid #262033;color:#087e68;padding:8px 18px;box-shadow:4px 4px 0 #262033;transform:rotate(-2deg);white-space:nowrap}
.hero{position:relative;padding:40px 56px 46px;isolation:isolate;overflow:hidden;background:__HERO_BG__}
.hero:before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0,transparent 118px,#fff6df1c 118px,#fff6df1c 120px);z-index:0}
.hero:after{content:'';position:absolute;width:360px;height:360px;right:-140px;top:-130px;border:2.5px solid #ffcf7a;border-radius:50%;box-shadow:0 0 0 32px #ff662400,0 0 0 34px #ffcf7a99;z-index:0}
.hero-grid{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:28px}
.hero-left{flex:1;min-width:0}
.eyebrow{font-family:Arial,Poster,sans-serif;font-size:24px;line-height:1.4;letter-spacing:2.5px;color:#fff7df;font-weight:700}
.hero-event{margin-top:8px;font-family:Arial,Poster,sans-serif;font-size:__EVENT_SIZE__px;line-height:1.02;font-weight:900;letter-spacing:-4px;color:#fff8df;text-shadow:6px 7px 0 #b83c10;padding-right:10px}
.title-sticker{display:inline-block;margin:16px 0 0;padding:10px 26px 14px;background:#ffe56b;color:#087e68;border:2.5px solid #262033;font-size:84px;line-height:1.18;font-weight:900;letter-spacing:3px;box-shadow:7px 8px 0 #b83c10;transform:rotate(-1.8deg);max-width:100%}
.subtitle{margin-top:24px;font-size:38px;line-height:1.45;font-weight:800;color:#fff8df;letter-spacing:1px}
.hero-right{flex:0 0 336px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}
.hero-stamp{position:relative;z-index:4;align-self:flex-end;margin-bottom:-22px;margin-right:4px;padding:10px 24px;background:#dff57a;color:#262033;border:2.5px solid #262033;font-family:Arial,Poster,sans-serif;font-size:44px;line-height:1.15;font-weight:900;box-shadow:5px 6px 0 #262033;transform:rotate(4deg);white-space:nowrap}
.hero-art{display:block;width:332px;max-height:332px;object-fit:contain;background:#fff4da;border:10px solid #fff4da;box-shadow:8px 9px 0 #b83c10;transform:rotate(3deg);position:relative;z-index:2}
.hero-svg{display:block;width:336px;height:336px;position:relative;z-index:2}
.benefits{background:#087e68;color:#fff8df;padding:24px 56px 26px;border-top:3px solid #262033;border-bottom:8px solid #ffe56b;text-align:center}
.highlight{font-size:37px;line-height:1.45;font-weight:900;color:#fff8df;letter-spacing:1px}
.tags{display:flex;gap:14px;margin-top:16px;justify-content:center;flex-wrap:wrap}
.tag{font-size:26px;line-height:1.35;font-weight:800;color:#087e68;background:#dff57a;border:2px solid #262033;padding:6px 20px;box-shadow:3px 3px 0 #262033}
.main{padding:0 56px}
.sec{margin-top:44px}
.sec-head{display:flex;align-items:center;gap:18px;margin-bottom:22px}
.sec-idx{font-family:Arial,sans-serif;font-size:54px;line-height:1;font-weight:900;color:#ff6624;letter-spacing:-3px;flex:0 0 72px}
.sec-head h2{font-size:46px;line-height:1.3;font-weight:900;color:#087e68;white-space:nowrap}
.sec-rule{flex:1;border-top:2.5px dashed #7fa899;margin-left:8px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));border-top:2.5px solid #262033;border-bottom:2.5px solid #262033;margin-top:38px;background:#fffdf6}
.stat{padding:24px 26px}
.stat+.stat{border-left:2px solid #26203344}
.stat-val{display:flex;align-items:baseline;gap:10px;white-space:nowrap}
.stat-num{font-family:Arial,sans-serif;font-size:112px;line-height:1;font-weight:900;letter-spacing:-5px;color:#087e68}
.stat:nth-child(2) .stat-num{color:#ff6624}
.stat-unit{font-size:32px;font-weight:800;color:#262033}
.stat-label{margin-top:8px;font-size:28px;line-height:1.5;font-weight:700;color:#3d4e47}
.audience-strip{border-top:2.5px solid #262033;border-bottom:2.5px solid #262033;padding:24px 0;display:flex;gap:28px;align-items:stretch;background:#fffdf6}
.audience-vert{flex:none;writing-mode:vertical-rl;font-size:32px;line-height:1.25;font-weight:900;letter-spacing:5px;background:#dff57a;border-right:2.5px solid #262033;padding:16px 14px;display:flex;align-items:center;justify-content:center;color:#262033}
.audience-list{flex:1;min-width:0;padding-right:24px;display:flex;flex-direction:column;justify-content:center;gap:14px}
.audience-item{display:flex;gap:14px;align-items:flex-start}
.audience-dot{font-family:Arial,sans-serif;font-size:26px;font-weight:900;color:#ff6624;flex:none;line-height:1.55}
.body{font-size:31px;line-height:1.62;font-weight:600;color:#262033;min-width:0;flex:1}
.step-grid{display:grid;grid-template-columns:1fr 1fr;border-top:2.5px solid #262033;border-bottom:2.5px solid #262033;background:#fffdf6}
.step{position:relative;display:flex;align-items:flex-start;gap:16px;padding:24px 20px 24px 18px;min-width:0}
.step-odd{border-right:1.5px solid #26203344}
.step-row-sep{border-bottom:1.5px solid #26203344}
.step.wide{grid-column:1/-1;border-right:0;background:#fff7de}
.step-num{font-family:Arial,sans-serif;font-size:66px;font-weight:900;font-style:italic;letter-spacing:-4px;line-height:1;color:#ff6624;flex:0 0 82px}
.step:nth-child(4n) .step-num{color:#087e68}
.step h3{font-size:34px;font-weight:900;line-height:1.35;color:#087e68;margin-bottom:8px}
.step p{font-size:27px;line-height:1.62;font-weight:500;color:#303d38}
.step-arrow{position:absolute;right:16px;top:18px;font-family:Arial,sans-serif;font-size:26px;font-weight:700;color:#93a19b}
.ticket-sheet{border:2.5px solid #262033;background:#fffef7;box-shadow:9px 9px 0 #ffe398;overflow:hidden}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:29px;line-height:1.45}
th{background:#087e68;color:#fff8df;font-weight:800;padding:16px 10px;text-align:center;border-bottom:2.5px solid #262033}
td{padding:19px 10px;text-align:center;border-bottom:1.5px solid #d7e2da;font-weight:600;color:#262033}
tr:nth-child(even) td{background:#fff8e6}
td:first-child{color:#087e68;font-weight:900}
.ticket-tear{position:relative;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:24px 30px;background:#ffedaa;border-top:2.5px dashed #262033}
.ticket-tear:before,.ticket-tear:after{content:'';position:absolute;top:-13px;width:22px;height:22px;background:#fff6e0;border:2.5px solid #262033;border-radius:50%}
.ticket-tear:before{left:-13px}.ticket-tear:after{right:-13px}
.price{font-family:Arial,Poster,sans-serif;font-size:56px;line-height:1.15;font-weight:900;color:#e34d14;white-space:nowrap}
.price-note{font-size:27px;line-height:1.45;font-weight:700;color:#087e68;text-align:right;min-width:0}
.gift{position:relative;margin-top:38px;display:flex;align-items:stretch;background:#fffef7;border:2.5px solid #262033;box-shadow:7px 7px 0 #dff57a}
.gift:before,.gift:after{content:'';width:20px;height:20px;border:2.5px solid #262033;border-radius:50%;position:absolute;left:212px;background:#fff6e0;z-index:2}
.gift:before{top:-12px}.gift:after{bottom:-12px}
.gift-label{width:222px;flex:none;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:900;border-right:2px dashed #26203380;background:#ffe2cf;color:#c73e12;padding:18px 12px;text-align:center}
.gift-text{padding:22px 28px;display:flex;align-items:center;font-size:32px;font-weight:800;line-height:1.5;color:#262033;min-width:0;flex:1}
.teachers-band{margin-top:46px;background:#dff57a;padding:36px 56px 40px;border-top:3px solid #262033;border-bottom:3px solid #262033}
.teachers-band .sec-idx{color:#262033}
.teachers-band .sec-head h2{color:#262033}
.teachers-band .sec-rule{border-top-color:#26203355}
.teacher-card{background:#fffef7;border:2.5px solid #262033;padding:26px 30px;display:flex;gap:26px;align-items:flex-start;box-shadow:6px 6px 0 #087e68}
.teacher-card+.teacher-card{margin-top:20px}
.portrait{flex:0 0 182px;width:182px;height:182px;border-radius:50%;object-fit:cover;border:3px solid #262033;box-shadow:5px 5px 0 #ff6624}
.teacher-info{flex:1;min-width:0}
.teacher-info h3{font-size:36px;line-height:1.4;font-weight:900;color:#087e68;margin-bottom:10px}
.bio{font-size:29px;line-height:1.65;color:#262033;font-weight:600}
.bio+.bio{margin-top:8px}
.bio:before{content:'';display:inline-block;width:11px;height:11px;background:#ff6624;margin-right:12px;vertical-align:middle;transform:rotate(45deg)}
.footer{padding:36px 56px 40px;background:#ff6624;display:flex;align-items:center;gap:28px}
.footer-copy{flex:1;min-width:0}
.cta-title{font-size:52px;line-height:1.25;font-weight:900;color:#fff8df;letter-spacing:1.5px;text-shadow:4px 4px 0 #b83c10}
.cta-btn{display:inline-block;margin-top:18px;background:#ffe56b;color:#262033;border:2.5px solid #262033;padding:12px 26px;font-size:29px;line-height:1.4;font-weight:800;box-shadow:6px 6px 0 #262033;transform:rotate(-1.2deg)}
.qr-wrap{flex:0 0 220px;background:#fff;padding:14px;border:2.5px solid #262033;box-shadow:6px 6px 0 #262033}
.qr{display:block;width:188px;height:188px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster">']
    b.append(
        '<header class="header">'
        '<img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO">'
        '<div class="folio-tag" aria-hidden="true">HANLIN EDITORIAL · 课程专题</div>'
        '</header>'
    )

    art_uri = asset_uri(C.get('hero_art'))
    visual = (
        f'<img class="hero-art" src="{art_uri}" alt="课程主视觉插画">'
        if art_uri else HERO_COLLAGE_SVG
    )
    stamp = t('hero_stamp', 'hero-stamp') if F.get('hero_stamp') else ''

    b.append('<section class="hero"><div class="hero-grid"><div class="hero-left">')
    if F.get('eyebrow'):
        b.append(t('eyebrow', 'eyebrow'))
    b.append(t('event', 'hero-event'))
    b.append(t('title', 'title-sticker', 'h1'))
    if F.get('subtitle'):
        b.append(t('subtitle', 'subtitle'))
    b.append(f'</div><div class="hero-right">{stamp}{visual}</div></div></section>')

    if F.get('highlight') or C.get('tags'):
        b.append('<div class="benefits">')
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
            b.append(f'<article class="stat"><div class="stat-val">{t(f"stats.{i}.num", "stat-num", "span")}{unit}</div>{lbl}</article>')
        b.append('</section>')

    if C.get('audience'):
        num()  # keep consistent section numbering when present
        b.append('<section class="sec"><div class="audience-strip">')
        b.append(t('audience_heading', 'audience-vert', 'h2'))
        b.append('<div class="audience-list">')
        for i in range(len(C['audience'])):
            b.append(f'<div class="audience-item"><span class="audience-dot" aria-hidden="true">0{i + 1}</span>{t(f"audience.{i}", "body")}</div>')
        b.append('</div></div></section>')

    if C.get('features'):
        feats = C['features']
        total = len(feats)
        odd = total % 2 == 1
        b.append('<section class="sec">' + heading('features_heading', num()) + '<div class="step-grid">')
        for i, _ in enumerate(feats):
            is_last = i == total - 1
            wide = odd and is_last
            cls_parts = ['step']
            if wide:
                cls_parts.append('wide')
            elif i % 2 == 0:
                cls_parts.append('step-odd')
            last_row_start = total - (1 if wide else (2 if total % 2 == 0 else 1))
            if i < last_row_start:
                cls_parts.append('step-row-sep')
            b.append(
                f'<article class="{" ".join(cls_parts)}">'
                f'<span class="step-num" aria-hidden="true">{i + 1:02d}</span>'
                f'<div style="min-width:0;flex:1">{t(f"features.{i}.title", "", "h3")}{t(f"features.{i}.text", "", "p")}</div>'
                f'<span class="step-arrow" aria-hidden="true">↗</span>'
                f'</article>'
            )
        b.append('</div></section>')

    if C.get('schedule'):
        b.append('<section class="sec schedule">' + heading('schedule_heading', num()) + '<div class="ticket-sheet"><table><thead><tr>')
        b.append(''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
        for r, row in enumerate(C['schedule']):
            b.append('<tr>' + ''.join(
                t(f'schedule.{r}.{c}', '', 'td', html=escape(v).replace('（', '<br>（')) for c, v in enumerate(row)) + '</tr>')
        b.append('</tbody></table>')
        if F.get('price'):
            note = t('price_note', 'price-note') if F.get('price_note') else ''
            b.append(f'<div class="ticket-tear">{t("price", "price")}{note}</div>')
        b.append('</div></section>')

    bonus = C.get('bonus')
    if isinstance(bonus, dict) and F.get('bonus.text'):
        lbl = t('bonus.label', 'gift-label') if F.get('bonus.label') else '<div class="gift-label" aria-hidden="true">报名加赠</div>'
        b.append(f'<section class="gift">{lbl}{t("bonus.text", "gift-text")}</section>')
    elif isinstance(bonus, str) and F.get('bonus'):
        b.append(f'<section class="gift"><div class="gift-label" aria-hidden="true">报名加赠</div>{t("bonus", "gift-text")}</section>')

    b.append('</main>')

    if C.get('teachers'):
        b.append('<section class="teachers-band">' + heading('teacher_heading', num()))
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            bios = ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j, val in enumerate(teacher.get('bio', [])) if val)
            b.append(f'<article class="teacher-card">{photo}<div class="teacher-info">{t(f"teachers.{i}.name", "", "h3")}{bios}</div></article>')
        b.append('</section>')

    qr = f'<div class="qr-wrap">{img(C["qr"], "qr", "咨询二维码")}</div>' if C.get('qr') else ''
    cta_note = t('cta_note', 'cta-btn') if F.get('cta_note') else ''
    b.append(f'<footer class="footer"><div class="footer-copy">{t("cta", "cta-title")}{cta_note}</div>{qr}</footer>')
    b.append('</div>')
    return ''.join(b)


def main():
    fonts = kit.font_faces_css(kit.copy_text(C) + NAME, A)
    bg_uri = asset_uri(C.get('hero_bg'))
    hero_bg_css = (
        f"linear-gradient(120deg,#ff6624cc,#ff662488),url('{bg_uri}') center/cover no-repeat"
        if bg_uri else '#ff6624'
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
