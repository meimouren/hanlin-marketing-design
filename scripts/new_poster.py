"""新建海报项目：python scripts/new_poster.py "AMC8考前冲刺班" [--out-root .] [--date 20261127] [--build]

在目标目录生成 <名称>_<日期>/，包含：
  文案底稿.json   —— 唯一文字来源，逐项核对用
  build.py        —— 版式与导出脚本（明亮蓝白 + 橙黄强调的起始版式，可自由改）
  素材/           —— 已放入固定官方 LOGO 原文件；照片、二维码、背景放这里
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


def main():
    kit._utf8_stdio()
    ap = argparse.ArgumentParser(description='新建海报项目骨架')
    ap.add_argument('name', help='海报名称，例如 AMC8考前冲刺班')
    ap.add_argument('--out-root', default='.', help='项目创建在哪个目录（默认当前工作目录）')
    ap.add_argument('--date', default=date.today().strftime('%Y%m%d'), help='日期后缀 YYYYMMDD')
    ap.add_argument('--logo', help='可选，覆盖默认官方 LOGO 文件路径')
    ap.add_argument('--build', action='store_true', help='创建后立即用示例底稿跑一次构建')
    a = ap.parse_args()

    out_root = Path(a.out_root).resolve()
    out_root.mkdir(parents=True, exist_ok=True)
    project = out_root / f'{a.name}_{a.date}'
    if project.exists():
        sys.exit(f'目录已存在：{project}')

    tpl_dir = SKILL_ROOT / 'templates'
    (project / '素材').mkdir(parents=True)
    (project / '核验').mkdir()
    shutil.copy(tpl_dir / '文案底稿.json', project / '文案底稿.json')
    build = (
        (tpl_dir / 'build.py')
        .read_text(encoding='utf-8')
        .replace('__NAME__', a.name, 1)
        .replace('__SKILL_SCRIPTS__', SCRIPTS_DIR.as_posix(), 1)
    )
    (project / 'build.py').write_text(build, encoding='utf-8')
    kit.copy_official_logo(project / '素材', logo_path=a.logo)
    print(f'已创建 {project}\n下一步：编辑 文案底稿.json → python "{project / "build.py"}"')
    if a.build:
        sys.exit(subprocess.call([sys.executable, str(project / 'build.py')]))


if __name__ == '__main__':
    main()
