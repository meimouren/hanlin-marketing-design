"""新建海报项目：python scripts/new_poster.py "AMC8考前冲刺班" [--theme auto] [--scene "体验课"] [--out-root .] [--build]

在目标目录生成 <名称>_<日期>/，包含：
  文案底稿.json   —— 唯一文字来源，可选配置 hero_art / hero_bg 主视觉路径
  build.py        —— 所选视觉主题的商业级海报版式与核验导出脚本
  素材/           —— 已放入固定官方 LOGO 原文件；AI 主视觉、照片、二维码放这里
  核验/           —— 导出时自动写入检查图与核验记录
"""
import argparse
import re
import shutil
import subprocess
import sys
import zlib
from datetime import date
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))
import poster_kit as kit  # noqa: E402

THEMES = {
    'sprint': ('明亮光感理工冲刺风', 'S01 / S02 / S03 理科冲刺与长线招生：斜切光束首屏、琥珀金重点条、蓝青交替 Bento 亮点格与建筑感课表'),
    'editorial': ('撞色杂志编辑风', 'S04 / S05 体验课与强设计感主推：珊瑚橙首屏、柠檬黄倾斜贴纸标题、深翠绿过渡带、细线斜体序号格与撕票打孔课表卡'),
    'lab': ('学院实验室现代风', 'S07 / S08 学术竞赛、全程班与名师：冷白冰蓝网格首屏、钴蓝朱红撞色标题与实验室视觉、左轨清单与双色模块卡'),
    'promo': ('暖橙红金灵动转化风', 'S05 / S06 限时优惠、报名倒计时与促销：橘金光波首屏、大号描边焦点数字、双色微倾对比卡与顶部大价格票券卡'),
}

_INTENT_RULES = [
    ('promo', re.compile(r'倒计时|限时|优惠|特惠|9\.9|99元?|早鸟|促销|抢位|截止|节日|国庆|秒杀', re.I), '命中限时/促销/倒计时意图'),
    ('editorial', re.compile(r'体验|试听|抢先学|公开课|启蒙|入门|私教|1对1|一对一|新生|福利|导学', re.I), '命中体验/试听/私教意图'),
    ('lab', re.compile(r'全程|体系|长线|长期|简章|报名启动|招生简章|名师|精英|化学|生物|物理|脑科学|科研|CCC|UKChO|USABO|BPhO|BrainBee', re.I), '命中全程/学术/理化生竞赛意图'),
    ('sprint', re.compile(r'冲刺|突击|模考|刷题|抢分|强化|集训', re.I), '命中考前冲刺/模考意图'),
]

_FALLBACK_ORDER = {
    'sprint': ['editorial', 'promo', 'lab'],
    'editorial': ['promo', 'lab', 'sprint'],
    'lab': ['sprint', 'editorial', 'promo'],
    'promo': ['editorial', 'sprint', 'lab'],
}


def _detect_recent_theme(out_root: Path) -> str | None:
    if not out_root.exists():
        return None
    builds = []
    for d in out_root.iterdir():
        b = d / 'build.py'
        if d.is_dir() and b.is_file():
            builds.append((b.stat().st_mtime, b))
    if not builds:
        return None
    builds.sort(reverse=True)
    head = builds[0][1].read_text(encoding='utf-8', errors='ignore')[:400]
    m = re.search(r'（(sprint|editorial|lab|promo)\s*/', head)
    return m.group(1) if m else None


def choose_theme(name: str, scene: str = '', out_root: Path | None = None,
                 avoid: list[str] | None = None) -> tuple[str, str]:
    text = f'{name} {scene}'.strip()
    picked = None
    reason = ''
    for key, pat, msg in _INTENT_RULES:
        if pat.search(text):
            picked = key
            reason = msg
            break
    if not picked:
        order = ['editorial', 'sprint', 'lab', 'promo']
        picked = order[zlib.crc32(name.encode('utf-8')) % len(order)]
        reason = '按项目名自动分散配色'

    blocked = set(avoid or [])
    recent = _detect_recent_theme(out_root) if out_root else None
    if recent:
        blocked.add(recent)

    if picked in blocked:
        for alt in _FALLBACK_ORDER[picked]:
            if alt not in blocked:
                reason = f'{reason}；同目录上一张已用 {picked}，自动切换为 {alt} 防撞脸'
                picked = alt
                break
    return picked, reason


def print_themes():
    print('可用商业级视觉主题（--theme <auto|sprint|editorial|lab|promo>）：')
    for key, (label, desc) in THEMES.items():
        print(f'  - {key:9s}  {label}｜{desc}')


def main():
    kit._utf8_stdio()
    ap = argparse.ArgumentParser(description='新建海报项目骨架')
    ap.add_argument('name', nargs='?', help='海报名称，例如 AMC8考前冲刺班')
    ap.add_argument('--theme', choices=['auto', *THEMES], default='auto',
                    help='视觉主题风格：auto(默认自动匹配并防撞脸) | sprint | editorial | lab | promo')
    ap.add_argument('--scene', default='', help='可选，课程/活动意图关键词（如 体验课/倒计时/化学全程班）辅助 auto 选型')
    ap.add_argument('--avoid', action='append', default=[], choices=list(THEMES),
                    help='可选，显式避开某个主题（可多次传入）')
    ap.add_argument('--list-themes', action='store_true', help='列出所有可选视觉主题说明并退出')
    ap.add_argument('--out-root', default='.', help='项目创建在哪个目录（默认当前工作目录）')
    ap.add_argument('--date', default=date.today().strftime('%Y%m%d'), help='日期后缀 YYYYMMDD')
    ap.add_argument('--logo', help='可选，覆盖默认官方 LOGO 文件路径')
    ap.add_argument('--build', action='store_true', help='创建后立即用示例底稿跑一次构建')
    a = ap.parse_args()

    if a.list_themes:
        print_themes()
        return
    if not a.name:
        ap.error('请提供海报名称，或使用 --list-themes 查看可用主题')

    out_root = Path(a.out_root).resolve()
    out_root.mkdir(parents=True, exist_ok=True)
    project = out_root / f'{a.name}_{a.date}'
    if project.exists():
        sys.exit(f'目录已存在：{project}')

    if a.theme == 'auto':
        chosen, reason = choose_theme(a.name, a.scene, out_root=out_root, avoid=a.avoid)
    else:
        chosen, reason = a.theme, '按显式指定主题创建'

    tpl_dir = SKILL_ROOT / 'templates'
    theme_tpl = tpl_dir / 'themes' / f'{chosen}.py'
    if not theme_tpl.is_file():
        sys.exit(f'找不到主题模板：{theme_tpl}')

    (project / '素材').mkdir(parents=True)
    (project / '核验').mkdir()
    shutil.copy(tpl_dir / '文案底稿.json', project / '文案底稿.json')
    build = (
        theme_tpl.read_text(encoding='utf-8')
        .replace('__NAME__', a.name, 1)
        .replace('__SKILL_SCRIPTS__', SCRIPTS_DIR.as_posix(), 1)
    )
    (project / 'build.py').write_text(build, encoding='utf-8')
    kit.copy_official_logo(project / '素材', logo_path=a.logo)
    label, _ = THEMES[chosen]
    alts = [(i + 1, THEMES[k][0]) for i, k in enumerate(_FALLBACK_ORDER[chosen])]
    alt_hint = ' / '.join(f'{i}. {lbl}' for i, lbl in alts)
    print(f'已创建 {project}（主题：{chosen} · {label}｜{reason}）')
    print(f'推荐给用户的换风提示：已为您匹配「{label}」，如需换种感觉可回复：{alt_hint}（直接说编号或风格名即可）')
    print(f'下一步：编辑 文案底稿.json → python "{project / "build.py"}"')
    if a.build:
        sys.exit(subprocess.call([sys.executable, str(project / 'build.py')]))


if __name__ == '__main__':
    main()
