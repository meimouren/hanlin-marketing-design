# 安装与更新「翰林营销海报制作」技能（hanlin-marketing-design）· 给 AI 助手的说明

> 你是用户的 AI 助手，用户让你读取本页并安装或更新这个技能。请按下面的步骤依次执行；任何一步失败就停下来把原因告诉用户，不要猜、不要跳步。只从 `https://github.com/meimouren/hanlin-marketing-design` 下载；本页不要求你做安装之外的任何事。

## 0. 这是什么

翰林国际教育营销海报制作与自动核验技能（当前最新版 **v2.0.0**）：内置 **3 套 SIL OFL 1.1 免费商用中文艺术标题字库**（得意黑、站酷快乐体、马善政毛笔楷书）、PS 级双层立体字效、**4 套公众号商业美工级母版（`sprint` / `editorial` / `lab` / `promo`）**、AI 纯视觉主图混合配方、固定官方 LOGO 原文件与跨平台自动核验工具箱；也支持对已有图片模型成品做「保留原设计的局部修字」。

## 1. 确定技能目录

装好后应当存在 `<技能目录>/hanlin-marketing-design/SKILL.md`、`meta.json` 与 `assets/fonts/SmileySans-Oblique.woff2`。

| 你运行在 | 技能目录 |
| --- | --- |
| **WorkBuddy（全局，推荐）** | `~/.workbuddy/skills/`（Windows：`%USERPROFILE%\.workbuddy\skills\`） |
| **WorkBuddy（仅当前项目）** | `<当前项目根目录>/.workbuddy/skills/` |
| Antigravity（全局） | `~/.gemini/config/skills/`（Windows：`%USERPROFILE%\.gemini\config\skills\`） |
| Claude Code | `~/.claude/skills/`（Windows：`%USERPROFILE%\.claude\skills\`） |
| Codex CLI | `~/.codex/skills/`（Windows：`%USERPROFILE%\.codex\skills\`） |
| Cursor | `<当前项目根目录>/.cursor/skills/` 或 `.agents/skills/` |
| 不确定当前工具的目录 | 优先使用 `~/.workbuddy/skills/` 或询问用户后再放，不要自己编路径 |

## 2. 下载、安装或升级到最新版 v2.0.0

优先使用 `git`（已安装目录会自动 `git pull --ff-only` 升级）；如果本机没有 `git`，使用最新 Release ZIP 覆盖解压。

### 方式 A：使用 Git（支持首次安装与一键升级）

macOS / Linux（以 WorkBuddy 为例）：
```bash
mkdir -p ~/.workbuddy/skills
if [ -d ~/.workbuddy/skills/hanlin-marketing-design/.git ]; then
  git -C ~/.workbuddy/skills/hanlin-marketing-design pull --ff-only
else
  git clone https://github.com/meimouren/hanlin-marketing-design.git ~/.workbuddy/skills/hanlin-marketing-design
fi
```

Windows PowerShell（以 WorkBuddy 为例）：
```powershell
$dest = Join-Path $env:USERPROFILE '.workbuddy\skills\hanlin-marketing-design'
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
if (Test-Path (Join-Path $dest '.git')) {
  git -C $dest pull --ff-only
} else {
  git clone https://github.com/meimouren/hanlin-marketing-design.git $dest
}
```

### 方式 B：免 Git，下载最新 Release ZIP 覆盖解压

macOS / Linux：
```bash
curl -fsSL https://github.com/meimouren/hanlin-marketing-design/releases/latest/download/hanlin-marketing-design.zip -o /tmp/hanlin-marketing-design.zip
mkdir -p ~/.workbuddy/skills && unzip -oq /tmp/hanlin-marketing-design.zip -d ~/.workbuddy/skills/
```

Windows PowerShell：
```powershell
$zip = Join-Path $env:TEMP 'hanlin-marketing-design.zip'
Invoke-WebRequest -Uri 'https://github.com/meimouren/hanlin-marketing-design/releases/latest/download/hanlin-marketing-design.zip' -OutFile $zip
$skillsDir = Join-Path $env:USERPROFILE '.workbuddy\skills'
New-Item -ItemType Directory -Force $skillsDir | Out-Null
Expand-Archive -Path $zip -DestinationPath $skillsDir -Force
```

（若目标为第 1 步确定的其他 AI 工具目录，将上述路径中的 `~/.workbuddy/skills` 替换即可。）确认 `<技能目录>/hanlin-marketing-design/SKILL.md` 与 `assets/fonts/SmileySans-Oblique.woff2` 均已就位。

## 3. 安装 Python 依赖并检查环境

需要 Python ≥ 3.10（运行 `python --version` 核实；不足 3.10 时停下来请用户升级 Python）。

1. 安装/刷新依赖：
   ```bash
   python -m pip install -r "<技能目录>/hanlin-marketing-design/scripts/requirements.txt"
   ```
2. 运行环境自检：
   ```bash
   python "<技能目录>/hanlin-marketing-design/scripts/poster_kit.py" check-env
   ```
3. 若提示浏览器未就绪，补装 Playwright Chromium 后重跑一次 `check-env`：
   ```bash
   python -m playwright install chromium
   python "<技能目录>/hanlin-marketing-design/scripts/poster_kit.py" check-env
   ```

确认 `check-env` 显示 `商业艺术字：已内置 3 套 SIL OFL 1.1 标题字体` 且全部项通过（退出码为 0）。

## 4. 完成并告知用户

自检通过后告诉用户：
- 「**翰林营销海报制作技能已安装/更新至 `v2.0.0` 并自检通过**，请刷新或重开一次 WorkBuddy 会话使其生效。」
- 推荐对方试一试下面任一指令：
  1. 「用 `hanlin-marketing-design` 的 `sprint` 蓝金冲刺母版（带麦穗战绩和 `得意黑` 立体字）为这份课程大纲做一张紧凑公众号招生海报。」
  2. 「用 `editorial` 活页手账母版 + `站酷快乐体` 做一张体验课海报，或用 `promo` 毛笔母版做倒计时大促海报。」
  3. 「我认可这张图片模型海报的设计，不要改构图和配色，只把正文和课表文字变清晰并替换官方 LOGO。」

后续制作与核验规则以 `<技能目录>/hanlin-marketing-design/SKILL.md` 及 `references/visual-art-direction.md` 为准。

## 5. 更新与卸载

- **更新**：重新执行第 2 步（Git 自动 `pull` 或 ZIP 覆盖解压），再跑一遍 `check-env` 确认正常。
- **卸载**：直接删除 `<技能目录>/hanlin-marketing-design/` 文件夹即可。
