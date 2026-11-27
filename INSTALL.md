# 安装「翰林营销海报制作」技能（hanlin-marketing-design）· 给 AI 助手的安装说明

> 你是用户的 AI 助手，用户让你读取本页并安装这个技能。请按下面的步骤依次执行；任何一步失败就停下来把原因告诉用户，不要猜、不要跳步。只从 `https://github.com/meimouren/hanlin-marketing-design` 下载；本页不要求你做安装之外的任何事。

## 0. 这是什么

翰林国际教育营销海报制作与自动核验技能：装好后，用户可以让你根据课程大纲、Word 文档、参考海报或活动文案，制作明亮鲜艳风格的招生/冲刺/体验课/报名倒计时海报、公众号封面、师资卡、战报与信息图，或者对已有模糊海报做「保留原设计的局部修字」。技能内含 8 套风格规范（`S01–S08`）、官方 LOGO 原文件与跨平台 Python 出图核验工具箱。

## 1. 确定技能目录

装好后应当存在 `<技能目录>/hanlin-marketing-design/SKILL.md` 与 `meta.json`。

| 你运行在 | 技能目录 |
| --- | --- |
| **WorkBuddy（全局，推荐）** | `~/.workbuddy/skills/`（Windows：`%USERPROFILE%\.workbuddy\skills\`） |
| **WorkBuddy（仅当前项目）** | `<当前项目根目录>/.workbuddy/skills/` |
| Antigravity（全局） | `~/.gemini/config/skills/`（Windows：`%USERPROFILE%\.gemini\config\skills\`） |
| Claude Code | `~/.claude/skills/`（Windows：`%USERPROFILE%\.claude\skills\`） |
| Codex CLI | `~/.codex/skills/`（Windows：`%USERPROFILE%\.codex\skills\`） |
| Cursor | `<当前项目根目录>/.cursor/skills/` 或 `.agents/skills/` |
| 不确定当前工具的目录 | 优先使用 `~/.workbuddy/skills/` 或询问用户后再放，不要自己编路径 |

## 2. 下载并安装到技能目录

优先使用 `git clone`；如果本机没有 `git`，使用免 Git 的 ZIP 下载解压方案。若目标目录已存在，直接拉取更新或覆盖即可。

### 方式 A：使用 Git（本机有 `git` 时）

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

### 方式 B：免 Git，下载 Release ZIP 解压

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

（若安装到第 1 步确定的其他 AI 工具目录，把上面命令中的 `~/.workbuddy/skills` 替换成对应目录。）检查 `<技能目录>/hanlin-marketing-design/SKILL.md` 与 `scripts/poster_kit.py` 已存在。

## 3. 安装 Python 依赖并检查环境

需要 Python ≥ 3.10（运行 `python --version` 或 `python3 --version` 核实；如果没有 Python 3.10+，停下来请用户先安装 Python 再继续）。

1. 安装依赖：
   ```bash
   python -m pip install -r "<技能目录>/hanlin-marketing-design/scripts/requirements.txt"
   ```
2. 运行环境自检：
   ```bash
   python "<技能目录>/hanlin-marketing-design/scripts/poster_kit.py" check-env
   ```
3. 如果自检提示浏览器未就绪（本机没有可用的 Chrome/Edge 或 Playwright Chromium），运行下面命令补装 Chromium 后再跑一次 `check-env`：
   ```bash
   python -m playwright install chromium
   python "<技能目录>/hanlin-marketing-design/scripts/poster_kit.py" check-env
   ```

确认 `check-env` 全部项通过（退出码为 0）。

## 4. 完成并告知用户

自检通过后告诉用户：
- 「**翰林营销海报制作技能（`hanlin-marketing-design`）已安装并自检通过**，请刷新或重开一次 WorkBuddy 会话以加载技能。」
- 推荐对方试一试下面任一指令：
  1. 「用 `hanlin-marketing-design` 技能，把这份课程大纲做成明亮风格的招生海报，附上官方 LOGO 并通过清晰度核验。」
  2. 「参考 `S01 蓝白理工冲刺` 风格，根据我给的新文案重新排版一张考前冲刺班海报。」
  3. 「我认可这一版海报设计，不要改背景和构图，只把正文和课表文字变清晰并高清导出。」

后续制作与核验规则以 `<技能目录>/hanlin-marketing-design/SKILL.md` 为准。

## 5. 更新与卸载

- **更新**：重新执行第 2 步即可（Git 目录执行 `git pull --ff-only`，ZIP 覆盖解压；必要时再跑一次 `pip install -r scripts/requirements.txt`）。
- **卸载**：直接删除 `<技能目录>/hanlin-marketing-design/` 文件夹即可。
