"""新海报构建脚本（由 hanlin-marketing-design/scripts/new_poster.py 生成）。

流程：读取 文案底稿.json → 子集字体并内嵌 → 生成 *_可编辑.html → 调用 poster_kit 核验并导出。
改文案只改底稿；改版式改下方 CSS / body。每个文字节点带 data-copy，核验时逐项比对底稿。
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
    """输出一个与底稿绑定的文字节点；html 用于需要局部加粗/换行但文字不变的情况。"""
    return f'<{tag} class="{cls}" data-copy="{key}">{escape(F[key]) if html is None else html}</{tag}>'


def heading(key, num):
    return f'<div class="sec-head"><span class="sec-num">{num}</span>{t(key, "", "h2")}<span class="sec-line"></span></div>'


def img(path, cls, alt):
    return f'<img class="{cls}" src="{kit.data_uri(ROOT / path)}" alt="{escape(alt)}">'


CSS = '''
__FONTS__
*{box-sizing:border-box}html,body{margin:0;padding:0;width:1080px;background:#e9f6ff}
body{font-family:Poster,'PingFang SC','HarmonyOS Sans SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif;color:#17325c;-webkit-font-smoothing:antialiased}
h1,h2,h3,p{margin:0}
.poster{position:relative;width:1080px;padding:40px 56px 48px;overflow:hidden;
  background:radial-gradient(circle at 92% 6%,#ffffffcc 0 120px,transparent 121px),
  radial-gradient(ellipse at 0% 30%,#7fd3ff 0,transparent 45%),
  linear-gradient(170deg,#1c8cf0 0%,#3fb2ff 34%,#bfe7ff 62%,#f2faff 100%)}
.poster:before{content:'';position:absolute;inset:0;pointer-events:none;
  background:repeating-linear-gradient(115deg,#ffffff14 0 2px,transparent 2px 46px)}
.brand{position:relative;display:flex;align-items:center;justify-content:space-between;background:#fff;border-radius:22px;padding:14px 26px;box-shadow:0 10px 30px #0b5fb02e}
.logo{display:block;width:360px;height:auto}
.event-badge{font-family:Arial,Poster,sans-serif;font-size:30px;font-weight:800;color:#fff;background:linear-gradient(100deg,#ff8a1f,#ffb728);padding:10px 26px;border-radius:40px;letter-spacing:1px;white-space:nowrap}
.hero{position:relative;padding:54px 6px 10px;color:#fff}
.title{font-size:112px;line-height:1.15;font-weight:900;letter-spacing:4px;text-shadow:0 6px 0 #0d63c4,0 14px 30px #0b4f9c55}
.subtitle{margin-top:22px;font-size:46px;line-height:1.35;font-weight:800;color:#fff7cf;text-shadow:0 3px 0 #0e64c2}
.highlight{display:inline-block;margin-top:30px;font-size:34px;line-height:1.4;font-weight:800;color:#7a3500;background:linear-gradient(100deg,#ffd84a,#ffb13b);padding:14px 30px;border-radius:16px;box-shadow:0 8px 0 #e48a12}
.tags{display:flex;gap:16px;margin-top:34px;flex-wrap:wrap}
.tag{font-size:30px;line-height:1.4;font-weight:700;color:#0b5cb8;background:#ffffffe6;border-radius:40px;padding:8px 26px}
.card{position:relative;margin-top:34px;background:#fff;border-radius:26px;padding:32px 38px 36px;box-shadow:0 12px 32px #0f5aa522}
.sec-head{display:flex;align-items:center;gap:16px;margin-bottom:24px}
.sec-num{font-family:Arial,sans-serif;font-size:28px;font-weight:800;color:#fff;background:#1e8ff0;border-radius:12px;padding:6px 12px;line-height:1}
.sec-head h2{font-size:44px;line-height:1.4;font-weight:900;color:#0c4fa6;letter-spacing:2px}
.sec-line{flex:1;height:3px;border-radius:3px;background:linear-gradient(90deg,#ffb728,transparent)}
.row{display:flex;gap:20px;align-items:flex-start}.row+.row{margin-top:20px;padding-top:20px;border-top:1px dashed #cfe5f7}
.dot{flex:0 0 40px;height:40px;border-radius:50%;background:#ff9a1f;color:#fff;display:grid;place-items:center;font-family:Arial,sans-serif;font-weight:800;font-size:24px;margin-top:4px}
.body{font-size:31px;line-height:1.65;font-weight:500;color:#23406b}
.features{display:grid;gap:18px}
.feature{background:linear-gradient(100deg,#eef8ff,#f8fcff);border-left:8px solid #1e8ff0;border-radius:14px;padding:20px 26px}
.feature h3{font-size:34px;line-height:1.4;font-weight:850;color:#0c56b3}
.feature .body{margin-top:6px;font-size:30px}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:29px;line-height:1.45}
th{background:linear-gradient(100deg,#1e8ff0,#36a9ff);color:#fff;font-weight:800;padding:14px 8px;text-align:center}
td{padding:18px 8px;text-align:center;border-bottom:1px solid #d8ebfa;font-weight:600;color:#1d3a66}
tr:nth-child(even) td{background:#f1f9ff}
td:first-child{color:#0c56b3;font-weight:800}
.price-band{display:flex;align-items:center;justify-content:space-between;gap:20px;margin-top:22px;padding:18px 26px;border-radius:16px;background:linear-gradient(100deg,#fff1d6,#ffe3b0)}
.price{font-family:Arial,Poster,sans-serif;font-size:54px;line-height:1.2;font-weight:900;color:#f06a00;white-space:nowrap}
.price-note{font-size:27px;line-height:1.5;font-weight:600;color:#9a5a12;text-align:right}
.teacher{display:flex;gap:28px;align-items:flex-start}.teacher+.teacher{margin-top:26px;padding-top:26px;border-top:1px dashed #cfe5f7}
.portrait{flex:0 0 200px;width:200px;height:200px;border-radius:50%;object-fit:cover;border:6px solid #ffb728;box-shadow:0 0 0 6px #e3f3ff}
.teacher h3{font-size:36px;line-height:1.4;font-weight:900;color:#0c4fa6;margin-bottom:10px}
.bio{font-size:29px;line-height:1.65;color:#2a466f;font-weight:500}.bio+.bio{margin-top:10px}
.bio:before{content:'';display:inline-block;width:10px;height:10px;border-radius:50%;background:#ff9a1f;margin-right:12px;vertical-align:middle}
.cta{margin-top:38px;display:flex;align-items:center;gap:30px;background:linear-gradient(100deg,#ff7a14,#ffb22e);border-radius:28px;padding:30px 38px;color:#fff;box-shadow:0 12px 30px #ff8a1f44}
.cta-text{flex:1}
.cta-main{font-size:48px;line-height:1.3;font-weight:900;letter-spacing:2px}
.cta-note{margin-top:8px;font-size:30px;line-height:1.5;font-weight:700;color:#fff6dc}
.qr{flex:0 0 220px;width:220px;height:220px;background:#fff;padding:14px;border-radius:18px;image-rendering:pixelated}
'''


def build_body():
    b = ['<div class="poster">']
    b.append(f'<header class="brand"><img class="logo" src="__LOGO__" alt="翰林国际教育官方LOGO">{t("event", "event-badge")}</header>')
    b.append('<section class="hero">' + t('title', 'title', 'h1') + t('subtitle', 'subtitle'))
    b.append(t('highlight', 'highlight'))
    b.append('<div class="tags">' + ''.join(t(f'tags.{i}', 'tag') for i in range(len(C['tags']))) + '</div></section>')
    n = 0

    def num():
        nonlocal n
        n += 1
        return f'{n:02d}'

    b.append('<section class="card">' + heading('audience_heading', num()))
    for i in range(len(C['audience'])):
        b.append(f'<div class="row"><span class="dot">{i + 1}</span>{t(f"audience.{i}", "body")}</div>')
    b.append('</section>')
    b.append('<section class="card">' + heading('features_heading', num()) + '<div class="features">')
    for i in range(len(C['features'])):
        b.append('<div class="feature">' + t(f'features.{i}.title', '', 'h3') + t(f'features.{i}.text', 'body') + '</div>')
    b.append('</div></section>')
    b.append('<section class="card schedule">' + heading('schedule_heading', num()) + '<table><thead><tr>')
    b.append(''.join(t(f'schedule_columns.{i}', '', 'th') for i in range(len(C['schedule_columns']))) + '</tr></thead><tbody>')
    for r, row in enumerate(C['schedule']):
        b.append('<tr>' + ''.join(
            t(f'schedule.{r}.{c}', '', 'td', html=escape(v).replace('（', '<br>（')) for c, v in enumerate(row)) + '</tr>')
    b.append('</tbody></table>')
    if F.get('price'):
        b.append('<div class="price-band">' + t('price', 'price') + (t('price_note', 'price-note') if F.get('price_note') else '') + '</div>')
    b.append('</section>')
    if C.get('teachers'):
        b.append('<section class="card">' + heading('teacher_heading', num()))
        for i, teacher in enumerate(C['teachers']):
            photo = img(teacher['photo'], 'portrait', teacher['name'] + '原始照片') if teacher.get('photo') else ''
            b.append(f'<article class="teacher">{photo}<div>' + t(f'teachers.{i}.name', '', 'h3')
                     + ''.join(t(f'teachers.{i}.bio.{j}', 'bio', 'p') for j in range(len(teacher['bio']))) + '</div></article>')
        b.append('</section>')
    qr = img(C['qr'], 'qr', '咨询二维码') if C.get('qr') else ''   # 只用确认过的原始二维码文件，绝不生成假码
    b.append('<footer class="cta"><div class="cta-text">' + t('cta', 'cta-main') + (t('cta_note', 'cta-note') if F.get('cta_note') else '') + f'</div>{qr}</footer>')
    b.append('</div>')
    return ''.join(b)


def main():
    fonts = kit.font_faces_css(kit.copy_text(C) + NAME, A)
    css = CSS.replace('__FONTS__', fonts)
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
