"""新建海报项目：python scripts/new_poster.py "AMC8考前冲刺班" [--theme sprint] [--out-root .] [--date 20261127] [--build]

在目标目录生成 <名称>_<日期>/，包含：
  文案底稿.json   —— 唯一文字来源，可选配置 hero_art / hero_bg 主视觉路径
  build.py        —— 所选视觉主题的商业级海报版式与核验导出脚本
  素材/           —— 已放入固定官方 LOGO 原文件；AI 主视觉、照片、二维码放这里
  核验/           —— 导出时自动写入检查图与核验记录
"""
import argparse
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))
import poster_kit as kit  # noqa: E402

THEMES = {
    'sprint': ('明亮光感理工冲刺风', 'S01 / S02 / S03 理科冲刺与长线招生：斜切光束首屏、琥珀金重点条、蓝青交替 Bento 亮点格与建筑感课表'),
    'editorial': ('撞色杂志编辑风', 'S04 / S05 强设计感课程主推：珊瑚橙首屏、柠檬黄倾斜贴纸标题、深翠绿过渡带、细线斜体序号格与撕票打孔课表卡'),
    'lab': ('学院实验室现代风', 'S07 / S08 学术竞赛、全程班与名师：冷白冰蓝网格首屏、钴蓝朱红撞色标题与实验室视觉、左轨清单与双色模块卡'),
    'promo': ('暖橙红金灵动转化风', 'S05 / S06 体验课、报名倒计时与促销：橘金光波首屏、大号描边焦点数字、双色微倾对比卡与顶部大价格票券卡'),
}


def print_themes():
    print('可用商业级视觉主题（--theme <名称>）：')
    for key, (label, desc) in THEMES.items():
        print(f'  - {key:9s}  {label}｜{desc}')


def main():
    kit._utf8_stdio()
    ap = argparse.ArgumentParser(description='新建海报项目骨架')
    ap.add_argument('name', nargs='?', help='海报名称，例如 AMC8考前冲刺班')
    ap.add_argument('--theme', choices=list(THEMES), default='sprint',
                    help='视觉主题风格：sprint(默认) | editorial | lab | promo')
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

    tpl_dir = SKILL_ROOT / 'templates'
    theme_tpl = tpl_dir / 'themes' / f'{a.theme}.py'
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
    label, _ = THEMES[a.theme]
    print(f'已创建 {project}（主题：{a.theme} · {label}）')
    print(f'下一步：编辑 文案底稿.json（可选加入 hero_art / hero_bg 无字主视觉插画）→ python "{project / "build.py"}"')
    if a.build:
        sys.exit(subprocess.call([sys.executable, str(project / 'build.py')]))


if __name__ == '__main__':
    main()
