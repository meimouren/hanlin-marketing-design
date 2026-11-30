# 翰林营销海报制作技能（hanlin-marketing-design）

面向教育课程营销与竞赛招生的 **WorkBuddy / AI Agent 技能 + 跨平台自动化出图与核验工具箱**。内置 **4 套商业级海报母版（支持零指令自动选型与同目录防撞脸）**、**「AI 无字主视觉 + HTML 清晰文字」混合工作流**、8 套视觉风格规范（`S01–S08`）、固定官方 LOGO 硬保护与零错漏核验引擎，支持 Windows 与 macOS。

## v1.1.1 核心能力

- **不用自己选风格、也不会老撞脸**：同事只需把课程文档、大纲或文案发给 WorkBuddy（无需记住或输入任何风格关键词），工具箱会自动按**活动类型（体验课 / 冲刺班 / 全程班 / 倒计时）**匹配最合适的视觉主题，并自动避开同一目录里刚用过的风格。出图后 AI 会主动附带一句换风推荐提示，直接回复数字就能一键切换另一种画风。
- **4 套差异化商业海报母版**：`sprint`（明亮光感理工冲刺风）、`editorial`（撞色杂志编辑风）、`lab`（学院实验室现代风）、`promo`（暖橙红金灵动转化风），告别单调网页白卡堆砌。
- **「AI 纯视觉主图 + HTML 独立清晰文字」混合工作流**：支持在 `文案底稿.json` 配置 `hero_art` / `hero_bg` 无字主视觉，兼顾图片模型质感与 2× 矢量级锐利中文。
- **默认明亮鲜艳 + 官方 LOGO 硬保护 + 自动核验**：内置官方 LOGO 原文件（`assets/翰林国际教育-LOGO-02.jpg`），必须经 `poster_kit.py` 逐字节校验 LOGO、核对文案、查零溢出与二维码后才导出 2× 高清成品。

---

## WorkBuddy 安装与一键升级（三种方式任选其一）

### 方式一（最省事，推荐）：一句话让 WorkBuddy 装好或升级到最新版

把下面这句话发给 WorkBuddy，它会自动安装（或 `git pull` 更新到 `v1.1.1`）并完成自检：

```text
读取 https://raw.githubusercontent.com/meimouren/hanlin-marketing-design/main/INSTALL.md ，按里面的步骤把「翰林营销海报制作」技能安装或更新到最新版 v1.1.1 并完成环境检查。
```

### 方式二（点鼠标导入，无需懂 Git）

1. 下载最新发布包：**[hanlin-marketing-design.zip](https://github.com/meimouren/hanlin-marketing-design/releases/latest/download/hanlin-marketing-design.zip)**
2. 打开 **WorkBuddy** → 进入「**技能（Skills）**」管理页面 → 点击「**添加技能 / 上传本地技能包**」，选中 `.zip` 覆盖导入并刷新会话。

### 方式三（命令行 Git 安装 / 随时 `git pull` 更新）

- **Windows PowerShell**：
  ```powershell
  git clone https://github.com/meimouren/hanlin-marketing-design.git "$env:USERPROFILE\.workbuddy\skills\hanlin-marketing-design"
  ```
- **macOS / Linux**：
  ```bash
  git clone https://github.com/meimouren/hanlin-marketing-design.git ~/.workbuddy/skills/hanlin-marketing-design
  ```

已有老版本成员进入该目录执行 `git pull --ff-only` 即可升级。

---

## 首次环境配置（仅需一次）

需要 Python 3.10+。在技能安装目录（如 `~/.workbuddy/skills/hanlin-marketing-design`）内运行：

```bash
pip install -r scripts/requirements.txt
python -m playwright install chromium   # 本机未装 Chrome / Edge 时补装
python scripts/poster_kit.py check-env
```

---

## 同事日常怎么用 WorkBuddy（完全不需要写风格指令）

装好技能后，直接把 Word / PDF / 文案发给 WorkBuddy 即可：

- **做一张全新海报（技能自动配风格 + 防撞脸 + 给换风提示）**：
  > “帮我把这份 AMC12 数学竞赛体验课文案做成一张招生海报。”
- **觉得第一版想换一种调性（按 AI 回复的推荐提示直接回数字就行）**：
  > “换 2 号风格重出一版。”
- **只修复已有高颜值图片模型海报的模糊小字**：
  > “这张底图整体设计很棒，不要改构图和配色，只把正文和课表重写成高清文字并换上官方 LOGO。”

---

## 4 套内置视觉主题（`--theme auto` 自动匹配）

| 主题代号 | 中文风格名 | 优先自动适配场景 |
| --- | --- | --- |
| `editorial` | **撞色杂志编辑风** | 体验课、试听课、抢先学、公开课、私教 1 对 1 |
| `promo` | **暖橙红金灵动转化风** | 报名倒计时、限时优惠、9.9 体验、早鸟促销 |
| `lab` | **学院实验室现代风** | 全程班、招生简章、理化生竞赛、名师推荐 |
| `sprint` | **明亮光感理工冲刺风** | 考前冲刺、全真模考、刷题抢分（同目录连用时自动切换避重） |

---

## 目录结构

```text
hanlin-marketing-design/
├── SKILL.md                               # 技能主说明（AI 自动读取）
├── INSTALL.md                             # 给 AI 助手的一句话安装与升级指南
├── meta.json                              # WorkBuddy / OpenClaw 技能元数据 (v1.1.1)
├── README.md                              # 团队安装、升级与使用手册
├── agents/openai.yaml                     # Codex 技能界面元数据
├── assets/
│   └── 翰林国际教育-LOGO-02.jpg           # 固定官方 LOGO 原文件
├── references/
│   ├── visual-art-direction.md            # 美术指导、自动选型规则与 6 套 AI 生图配方
│   ├── style-catalog.md                   # S01–S08 与公众号封面/师资卡/战报规范
│   ├── styles.json                        # 结构化风格与提示词库
│   ├── preserve-design-text-repair.md     # 保留原设计的局部修字流程
│   └── qa-checklist.md                    # 交付前自动核验与设计感目检清单
├── scripts/
│   ├── requirements.txt
│   ├── poster_kit.py                      # 字体子集、渲染导出、自动核验与 check-env
│   ├── new_poster.py                      # 支持 --theme auto 防撞脸的建项脚手架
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
