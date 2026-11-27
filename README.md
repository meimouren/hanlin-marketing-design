# 翰林营销海报制作技能（hanlin-marketing-design）

一套面向教育课程营销与竞赛招生的 **WorkBuddy / AI Agent 技能 + 跨平台自动化出图与核验工具箱**。内置 8 套视觉风格规范（`S01–S08`）、HTML/Playwright 高清独立文字排版引擎、文案底稿逐字比对与官方 LOGO 防错拦截机制，支持 Windows 与 macOS。

## 核心能力

- **8 套标准视觉风格（`S01–S08`）**：覆盖考前冲刺、全程班、科技集训、生命科学、轻快体验课、强促销、白底名师、强对比简章及公众号封面/战报/师资卡。
- **默认明亮鲜艳 + 官方 LOGO 硬保护**：默认避免暗沉黑底，内置官方 LOGO 原文件（`assets/翰林国际教育-LOGO-02.jpg`），出图前自动逐字节校验是否原样置入且未变形裁切。
- **HTML 独立文字排版 + 2× 高清导出**：基于文案自动生成 `woff2` 字体子集并内嵌，由 Chromium 按 2 倍逻辑像素渲染（默认 1080 → `2160px` 宽），彻底告别 AI 生图中文糊字与错别字。
- **核验不通过不出图**：自动核对文案一致性、文字溢出/裁切、字体/图片加载、实际分辨率与二维码可识别性，并自动生成 `390px` 手机预览及 `200%` 局部检查图。
- **保留原设计的局部修字流程**：支持在不改动原构图与背景的前提下，高倍率重写模糊小字（见 [references/preserve-design-text-repair.md](references/preserve-design-text-repair.md)）。
- **工作区作品总览墙**：一键扫描全部海报目录，生成可搜索、按赛事筛选、带合规徽标的 `作品总览.html`。

---

## WorkBuddy 安装（三种方式任选其一）

### 方式一（最省事，推荐）：一句话让 WorkBuddy 自动装好

直接把下面这句话发给 WorkBuddy，它会自动下载安装到 `~/.workbuddy/skills/hanlin-marketing-design` 并完成环境检查：

```text
读取 https://raw.githubusercontent.com/meimouren/hanlin-marketing-design/main/INSTALL.md ，按里面的步骤为我安装「翰林营销海报制作」技能并完成环境检查。
```

### 方式二（点鼠标导入，无需懂 Git）

1. 点击下载最新发布包：**[hanlin-marketing-design.zip](https://github.com/meimouren/hanlin-marketing-design/releases/latest/download/hanlin-marketing-design.zip)**
2. 打开 **WorkBuddy** 客户端 → 进入「**技能（Skills）**」管理页面 → 点击「**添加技能 / 上传本地技能包**」，直接选中刚刚下载的 `.zip` 文件完成导入。
3. 刷新或重开一次 WorkBuddy 会话即可看到 `hanlin-marketing-design`。
4. 首次制作海报前，可以让 WorkBuddy 帮你在技能目录跑一次依赖安装与自检（见下方「首次环境配置」）。

### 方式三（命令行 Git 安装，方便以后 `git pull` 更新）

- **Windows PowerShell**：
  ```powershell
  git clone https://github.com/meimouren/hanlin-marketing-design.git "$env:USERPROFILE\.workbuddy\skills\hanlin-marketing-design"
  ```
- **macOS / Linux**：
  ```bash
  git clone https://github.com/meimouren/hanlin-marketing-design.git ~/.workbuddy/skills/hanlin-marketing-design
  ```

安装后刷新或重启 WorkBuddy 即可生效；后续更新只需进入该目录执行 `git pull`。

---

### 其他 AI 工具安装

如团队成员同时使用其他 AI 工具，可将本仓库克隆（或解压）到对应技能目录：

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

# 3. 运行环境自检（检查依赖、浏览器启动、中文字体、官方 LOGO）
python scripts/poster_kit.py check-env
```

出现全部 `✓` 即表示环境就绪。（非技术人员也可以直接在 WorkBuddy 对话框里说「帮我运行 `hanlin-marketing-design` 的依赖安装和 `check-env` 自检」。）

---

## 先跑一张示例海报（验证效果）

新建一个临时测试目录并立即构建示例海报：

```bash
python scripts/new_poster.py "示例海报" --out-root preview-demo --build
```

命令通过后，将在 `preview-demo/示例海报_<今天日期>/` 生成：

- `示例海报_高清.png`（`2160×5706 px`，2× 高清成品）
- `示例海报_分享.jpg`（微信分享用 JPG）
- `示例海报_可编辑.html`（已内嵌子集字体与图片的自包含源文件）
- `核验/`（`手机390宽预览.png`、`课表_原像素.png`、`课表_200%.png`、`最小字号文字_200%.png` 与 `核验记录.json`）

接着可以刷新作品总览墙：

```bash
python scripts/workspace_audit.py --root preview-demo
```

用浏览器打开 `preview-demo/作品总览.html` 即可看到卡片墙、搜索框、赛事标签与 `LOGO 合规` 徽标。（验证完可直接删掉 `preview-demo/`。）

---

## 日常给 WorkBuddy 下指令的示例话术

装好技能后，直接把课程 Word / 文档 / 文本 / 参考图拖进 WorkBuddy 对话框：

- **做一张全新课程海报**
  > “帮我把这份 AMC8 考前冲刺班大纲做成一张明亮风格招生海报，附上官方 LOGO 并通过清晰度核验。”
- **参考某张已有海报换新文案**
  > “参考 `S04 绿色生命科学` 风格，用这份 USABO 体验课文案和老师照片做一张新海报，不要沿用参考图的旧日期和价格。”
- **只修复已有海报的模糊小字**
  > “我认可第一版设计，不要改配色和构图，只把正文和课表文字变清晰并 3 倍导出。”
- **批量检查历史海报目录**
  > “在当前海报文件夹跑一遍 `workspace_audit.py`，看看哪些老项目 LOGO 不合规或缺少文案底稿。”

---

## 8 套视觉风格速查表

| 编号 | 风格名称 | 默认明暗 | 适用场景 |
| --- | --- | --- | --- |
| `S01` | 蓝白理工冲刺 | 明亮 | 数学/物理考前冲刺、模考、学科衔接 |
| `S02` | 深蓝金色正式招生 | 默认转亮蓝/浅金 | 全程班、长线招生、报名启动 |
| `S03` | 紫色科技集训 | 默认转亮紫/浅紫白 | USACO 信息学、训练营、商赛组队 |
| `S04` | 绿色生命科学 | 明亮 | 生物/脑科学、生命科学体验与竞赛 |
| `S05` | 暖黄橙色轻快体验 | 明亮 | 体验课、低年级启蒙、轻快引流 |
| `S06` | 红粉强促销体验 | 明亮 | 限时优惠、低价体验课、短训转化 |
| `S07` | 白底红蓝名师 | 明亮 | 名师主推、精英训练营、师资服务 |
| `S08` | 白底强对比简章 | 明亮 | 高密度课程简章、大纲、对比信息图 |

完整配色色值、版式结构与避坑规范见 [references/style-catalog.md](references/style-catalog.md) 和 [references/styles.json](references/styles.json)。

---

## 目录结构

```text
hanlin-marketing-design/
├── SKILL.md                             # 技能主说明（AI 自动读取）
├── INSTALL.md                           # 给 AI 助手的一句话自动安装指南
├── meta.json                            # WorkBuddy / OpenClaw 技能元数据
├── README.md                            # 团队安装与使用手册
├── agents/openai.yaml                   # Codex 技能界面元数据
├── assets/
│   └── 翰林国际教育-LOGO-02.jpg         # 固定官方 LOGO 原文件
├── references/
│   ├── style-catalog.md                 # S01–S08 与辅助素材设计规范
│   ├── styles.json                      # 结构化风格与提示词库
│   ├── preserve-design-text-repair.md   # 保留原设计的局部修字流程
│   └── qa-checklist.md                  # 交付前自动核验与人工目检清单
├── scripts/
│   ├── requirements.txt                 # Python 依赖清单
│   ├── poster_kit.py                    # 字体子集、渲染导出、自动核验与 check-env
│   ├── new_poster.py                    # 一键新建海报项目骨架
│   ├── workspace_audit.py               # 工作区批量审计与作品总览墙生成
│   └── scan_references.py               # 本地参考图库盘点与联系表生成
└── templates/
    ├── build.py                         # 明亮蓝白+橙黄起始版式脚本
    └── 文案底稿.json                     # 示例文案底稿结构
```

## 品牌资产与自定义 LOGO 说明

- `assets/翰林国际教育-LOGO-02.jpg` 为翰林国际教育官方品牌标识原件，仅供公司内部及授权团队在合规宣传场景下使用，禁止擅自裁切、描摹或用于非授权用途。
- 如其他团队或业务线需要复用本工具箱并替换为自有 LOGO，可通过环境变量 `POSTER_LOGO_PATH=/path/to/logo.jpg` 或在命令中追加 `--logo /path/to/logo.jpg` 覆盖默认 LOGO。
