# 翰林营销海报制作技能（hanlin-marketing-design）

面向教育课程营销与竞赛招生的 **WorkBuddy / AI Agent 技能 + 跨平台自动化出图与核验工具箱**。内置 **4 套商业级海报母版（`sprint` / `editorial` / `lab` / `promo`）**、**「AI 无字主视觉 + HTML 清晰文字」混合工作流**、8 套视觉风格规范（`S01–S08`）、固定官方 LOGO 硬保护与零错漏核验引擎，支持 Windows 与 macOS。

## v1.1.0 核心能力升级

- **告别“网页卡片模板感”**：用 4 套差异化商业海报母版取代单一起始白卡模板——通栏期刊报头、大比例英文字号碰撞（≥ 5:1）、全宽撞色过渡宣言带、开放式清单、Bento / 斜体序号格、撕票打孔课表价格区与高对比 CTA 尾栏。
- **「AI 纯视觉主图 + HTML 独立清晰文字」混合工作流**：支持直接在 `文案底稿.json` 配置 `hero_art`（透明/独立 3D 玻璃、剪纸、科学插画）与 `hero_bg`（高明度丝绸光影背景），并内置 6 套经实战打磨的分学科英文提示词配方（[references/visual-art-direction.md](references/visual-art-direction.md)），兼顾图片模型级质感与 2× 矢量级高清中文。
- **默认明亮鲜艳 + 官方 LOGO 硬保护**：默认排除暗沉黑底，内置官方 LOGO 原文件（`assets/翰林国际教育-LOGO-02.jpg`），出图前逐字节校验是否原样置入且未变形裁切。
- **自动拦截核验，不通过不出图**：按文案底稿逐字比对，自动拦截文字溢出/裁切、字号过小、图像未加载与二维码异常，并生成 `390px` 手机预览与 `200%` 局部放大检查图。
- **保留原设计的局部修字流程**：支持在不改动优秀图片模型构图与背景的前提下，高倍率重写模糊文字与替换官方 LOGO（见 [references/preserve-design-text-repair.md](references/preserve-design-text-repair.md)）。

---

## WorkBuddy 安装与一键升级（三种方式任选其一）

### 方式一（最省事，推荐）：一句话让 WorkBuddy 装好或升级到最新版

把下面这句话发给 WorkBuddy，它会自动下载安装（或更新 `git pull`）到 `~/.workbuddy/skills/hanlin-marketing-design` 并完成自检：

```text
读取 https://raw.githubusercontent.com/meimouren/hanlin-marketing-design/main/INSTALL.md ，按里面的步骤为我安装（或更新到最新版）「翰林营销海报制作」技能并完成环境检查。
```

### 方式二（点鼠标导入，无需懂 Git）

1. 下载最新发布包：**[hanlin-marketing-design.zip](https://github.com/meimouren/hanlin-marketing-design/releases/latest/download/hanlin-marketing-design.zip)**
2. 打开 **WorkBuddy** → 进入「**技能（Skills）**」管理页面 → 点击「**添加技能 / 上传本地技能包**」，选中下载好的 `.zip` 完成导入或覆盖更新。
3. 刷新或重开一次 WorkBuddy 会话使其生效（v1.1.0 只需保证 Python 依赖已安装，如需重检可跑一次 `check-env`）。

### 方式三（命令行 Git 安装 / 随时 `git pull` 更新）

- **Windows PowerShell**：
  ```powershell
  git clone https://github.com/meimouren/hanlin-marketing-design.git "$env:USERPROFILE\.workbuddy\skills\hanlin-marketing-design"
  ```
- **macOS / Linux**：
  ```bash
  git clone https://github.com/meimouren/hanlin-marketing-design.git ~/.workbuddy/skills/hanlin-marketing-design
  ```

已有团队成员从 v1.0.0 升级，进入该目录执行 `git pull --ff-only` 即可生效。

---

### 其他 AI 工具安装路径

| 工具 | Windows PowerShell 路径 | macOS / Linux 路径 |
| --- | --- | --- |
| **Antigravity（全局）** | `"$env:USERPROFILE\.gemini\config\skills\hanlin-marketing-design"` | `~/.gemini/config/skills/hanlin-marketing-design` |
| **Antigravity（项目级）** | `.agents\skills\hanlin-marketing-design` | `.agents/skills/hanlin-marketing-design` |
| **Claude Code** | `"$env:USERPROFILE\.claude\skills\hanlin-marketing-design"` | `~/.claude/skills/hanlin-marketing-design` |
| **OpenAI Codex** | `"$env:USERPROFILE\.codex\skills\hanlin-marketing-design"` | `~/.codex/skills/hanlin-marketing-design` |
| **Cursor** | `.cursor\skills\hanlin-marketing-design` | `.cursor/skills/hanlin-marketing-design` |

---

## 首次环境配置（仅需一次）

需要 Python 3.10+。在技能安装目录（如 `~/.workbuddy/skills/hanlin-marketing-design`）内运行：

```bash
# 1. 安装 Python 依赖
pip install -r scripts/requirements.txt

# 2. 若本机未安装 Chrome / Edge，补装 Playwright Chromium（已有本机 Chrome 也可直接复用）
python -m playwright install chromium

# 3. 运行环境自检
python scripts/poster_kit.py check-env
```

---

## 4 套内置商业级主题（`--theme`）

```bash
python scripts/new_poster.py "AMC10冲刺班" --theme editorial --out-root preview-demo --build
```

| `--theme` | 风格名称 | 对应 `S01–S08` | 典型视觉气质与推荐场景 |
| --- | --- | --- | --- |
| `sprint` | **明亮光感理工冲刺风**（默认） | `S01` / `S02` 亮色 / `S03` 亮色 | 斜切光束首屏、悬浮琥珀金重点条、蓝青 Bento 拼图与建筑感课表（理科冲刺/正价班） |
| `editorial` | **撞色杂志编辑风** | `S04` / `S05` 创意延展 | 珊瑚橙+深翠绿+柠檬黄贴纸+青柠导师全宽带+撕票打孔课表卡（强设计感主推/私教课） |
| `lab` | **学院实验室现代风** | `S07` / `S08` 及竞赛简章 | 冷白细网格首屏、钴蓝朱红撞色锁、实验室烧瓶/分子视觉与红蓝模块化课表（理化生学术班） |
| `promo` | **暖橙红金灵动转化风** | `S05` / `S06` / 倒计时 | 橘金丝绸光波首屏、大号描边焦点数字、双色微倾对比卡与顶部大价格票券卡（体验课/倒计时） |

---

## 给 WorkBuddy 同事的高效下指令话术

装好或更新到 `v1.1.0` 后，这样吩咐 WorkBuddy 出图更有高级设计感：

- **结合 AI 主视觉出旗舰级海报（最推荐）**：
  > “用 `hanlin-marketing-design` 的 **撞色杂志风（`editorial`）** 为这份化学/数学课程大纲做一张高设计感招生海报：先帮我生成一张**无任何文字和 LOGO 的纯视觉 3D/剪纸主图**放到 `hero_art`，再用工具箱独立排好清晰中文和官方 LOGO 并通过核验。”
- **直接用商业母版快速出图（无生图工具也可出彩）**：
  > “参考 `lab 实验室风` 或 `editorial 撞色杂志风`，把这份大纲做成商业质感海报，填好英文眉标、核心标签和战绩大数字，不要做成四个相同的白色圆角卡片。”
- **只修复已有高颜值图片模型海报的糊字**：
  > “这张底图整体设计很棒，不要改构图和配色，用局部修字流程只把正文与课表重写成 2× 高清文字并换上官方 LOGO 原图。”

---

## 目录结构

```text
hanlin-marketing-design/
├── SKILL.md                               # 技能主说明（AI 自动读取）
├── INSTALL.md                             # 给 AI 助手的一句话安装与升级指南
├── meta.json                              # WorkBuddy / OpenClaw 技能元数据
├── README.md                              # 团队安装、升级与使用手册
├── agents/openai.yaml                     # Codex 技能界面元数据
├── assets/
│   └── 翰林国际教育-LOGO-02.jpg           # 固定官方 LOGO 原文件
├── references/
│   ├── visual-art-direction.md            # 美术指导、反模板感铁律与 6 套 AI 生图配方
│   ├── style-catalog.md                   # S01–S08 与公众号封面/师资卡/战报规范
│   ├── styles.json                        # 结构化风格与提示词库
│   ├── preserve-design-text-repair.md     # 保留原设计的局部修字流程
│   └── qa-checklist.md                    # 交付前自动核验与设计感目检清单
├── scripts/
│   ├── requirements.txt                   # Python 依赖清单
│   ├── poster_kit.py                      # 字体子集、渲染导出、自动核验与 check-env
│   ├── new_poster.py                      # 支持 --theme 的一键新建海报脚手架
│   ├── workspace_audit.py                 # 工作区批量审计与作品总览墙生成
│   └── scan_references.py                 # 本地参考图库盘点与联系表生成
└── templates/
    ├── 文案底稿.json                      # 含可选 hero_art/hero_bg/stats/bonus 的底稿模板
    └── themes/
        ├── sprint.py                      # 明亮光感理工冲刺风
        ├── editorial.py                   # 撞色杂志编辑风
        ├── lab.py                         # 学院实验室现代风
        └── promo.py                       # 暖橙红金灵动转化风
```

## 品牌资产与自定义 LOGO 说明

- `assets/翰林国际教育-LOGO-02.jpg` 为翰林国际教育官方品牌标识原件，仅供公司内部及授权团队在合规宣传场景下使用，禁止擅自裁切、描摹或用于非授权用途。
- 如其他团队或业务线需要复用本工具箱并替换为自有 LOGO，可通过环境变量 `POSTER_LOGO_PATH=/path/to/logo.jpg` 或在命令中追加 `--logo /path/to/logo.jpg` 覆盖默认 LOGO。
