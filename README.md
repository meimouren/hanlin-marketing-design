# 翰林营销海报制作技能（hanlin-marketing-design）

面向教育课程营销与竞赛招生的 **WorkBuddy / AI Agent 技能 + 公众号商业美工级出图核验工具箱**。在 v2.0.0 中全面对齐一线公众号人工设计标准：内置 **3 套 SIL OFL 1.1 免费可商用中文艺术标题字体**、**PS 级双层立体字效引擎**、**4 套高密度公众号级海报母版**与 **「AI 纯视觉主图 + HTML 独立清晰文字」混合工作流**，支持 Windows 与 macOS。

## v2.0.0 核心进化

- **告别“思源黑体 PPT 感”——内置 3 套开源可商用艺术标题字库**：内置 `SmileySans-Oblique`（得意黑）、`ZCOOLKuaiLe-Regular`（站酷快乐体）与 `MaShanZheng-Regular`（马善政毛笔楷书），配合双层立体描边渐变渲染（`poster_kit.art_title_html()`），自动按当次标题字符子集化内嵌（仅 3–11 KB）。
- **4 套真正公众号美工级母版（`1:1.75–1:2.15` 紧凑高转化比例）**：砍掉笨重网页顶栏改为左上角轻量胶囊 LOGO，引入全画布物理氛围纹理（坐标公式手稿、金色 6 环活页装订圈、科研分子线稿、能量放射光波）、金色麦穗战绩勋章（`stats`）、跨边立体渐变胶囊头与高密度并排双栏/三列图标卡。
- **「AI 纯视觉主图 + HTML 独立清晰文字」混合通道**：支持直接在 `文案底稿.json` 填写 `hero_art` / `hero_bg`（自动处理透明 PNG 或白底图），内置 6 套分学科英文生图提示词，既拿得出图片模型质感，又保证每行小字和课表 2× 矢量级锐利。
- **固定官方 LOGO 硬保护 + 核验不过不出图**：逐字节验证固定官方 LOGO 原文件（`assets/翰林国际教育-LOGO-02.jpg`）、逐项比对底稿文字、零溢出拦截与二维码解码校验，并自动输出 `手机390宽预览.png` 及 `200%` 首屏艺术字/课表高清细节图。

---

## WorkBuddy 安装与升级（三种方式任选其一）

### 方式一（推荐）：一句话让 WorkBuddy 自动安装 / 升级到 v2.0.0

直接把下面这句话发给 WorkBuddy，它会自动安装（或执行 `git pull` 更新）并跑完自检：

```text
读取 https://raw.githubusercontent.com/meimouren/hanlin-marketing-design/main/INSTALL.md ，按里面的步骤把「翰林营销海报制作」技能安装或更新到最新版 v2.0.0 并完成 check-env 自检。
```

### 方式二（下载包点鼠标导入）

1. 下载最新技能包：**[hanlin-marketing-design.zip](https://github.com/meimouren/hanlin-marketing-design/releases/latest/download/hanlin-marketing-design.zip)**
2. 打开 **WorkBuddy** → 进入「**技能（Skills）**」管理 → 点击「**添加技能 / 上传本地技能包**」选中该 `.zip` 覆盖导入，然后刷新会话。

### 方式三（Git 安装与更新）

- **Windows PowerShell**：
  ```powershell
  git clone https://github.com/meimouren/hanlin-marketing-design.git "$env:USERPROFILE\.workbuddy\skills\hanlin-marketing-design"
  ```
- **macOS / Linux**：
  ```bash
  git clone https://github.com/meimouren/hanlin-marketing-design.git ~/.workbuddy/skills/hanlin-marketing-design
  ```

已安装老版本的同事只需在技能目录下执行 `git pull --ff-only` 即可无缝升到 `v2.0.0`（字体包与新母版已在仓库内随附，无需额外下载字库）。

---

## 首次环境配置与自检

需要 Python 3.10+。在技能目录内运行：

```bash
pip install -r scripts/requirements.txt
python -m playwright install chromium   # 若本机未装 Chrome/Edge 时补装
python scripts/poster_kit.py check-env
```

看到 `✓ 商业艺术字：已内置 3 套 SIL OFL 1.1 标题字体（smiley, kuaile, brush）` 及全部 `✓` 即表示就绪。

---

## 4 套公众号美工级主题（`--theme`）

```bash
python scripts/new_poster.py "AMC10冲刺班" --theme sprint --out-root preview-demo --build
```

| `--theme` | 风格定位 | 标题字体与招牌美工组件 |
| --- | --- | --- |
| `sprint`（默认） | **公众号蓝金学霸冲刺版** | **得意黑**金白双层立体字 + 淡蓝坐标手稿通底 + 金色麦穗战绩 + 跨边胶囊头 + 亮点/人群并排双栏 |
| `editorial` | **活页手账体验/杂志高颜值版** | **站酷快乐体**粗描边大字 + 阳光黄底 + 金色 6 环活页装订圈 + 荧光笔高光 + 爆炸价签 |
| `lab` | **白底学科手稿名师精英版** | **得意黑**红蓝渐变立体字 + 冷白分子手稿底纹 + 横向三列立体图标 + 溶底 `hero_art` |
| `promo` | **红橙爆发毛笔冲刺转化版** | **马善政毛笔楷书**金红立体书法 + 橘红放射光效首屏 + 紧凑对比双栏 + 暖金大价格票券 |

---

## 给 WorkBuddy 同事的新指令示例

- **标准公众号冲刺海报（带麦穗战绩 + AI 3D 学科主图）**：
  > “用 `hanlin-marketing-design` 的 **`sprint` 蓝金冲刺母版**，把这份 AMC 课程大纲和战绩做成紧凑高颜值的公众号招募海报，若有生图工具先生成一张无字 3D 数学主图填进 `hero_art`，并用工具箱核验出图。”
- **活页手账风体验课 / 启蒙课海报**：
  > “用 `editorial` 活页手账母版 + `站酷快乐体` 为这份体验课出图，保留手账活页环、突出价格并附官方 LOGO。”
- **白底科学奥赛 / 名师课海报**：
  > “用 `lab` 白底学科手稿母版做一张物理/化学/生物课程海报，排好三列课程亮点和紧凑名师框。”
- **大促 / 倒计时毛笔爆发海报**：
  > “用 `promo` 毛笔转化母版，搭配真实限时优惠和二维码出高清图。”

---

## 目录结构

```text
hanlin-marketing-design/
├── SKILL.md                               # 技能主说明（AI 自动读取）
├── INSTALL.md                             # 给 AI 助手的一句话安装与升级指南
├── meta.json                              # WorkBuddy / OpenClaw 技能元数据 (v2.0.0)
├── README.md                              # 团队安装与使用手册
├── agents/openai.yaml                     # Codex 技能界面元数据
├── assets/
│   ├── 翰林国际教育-LOGO-02.jpg           # 固定官方 LOGO 原文件
│   └── fonts/                             # 内置 3 套 SIL OFL 1.1 免费商用艺术字库
│       ├── LICENSES.md
│       ├── SmileySans-Oblique.woff2       # 得意黑
│       ├── ZCOOLKuaiLe-Regular.woff2      # 站酷快乐体
│       └── MaShanZheng-Regular.woff2      # 马善政毛笔楷书
├── references/
│   ├── visual-art-direction.md            # 美工级规范、立体字效与 6 套 AI 生图配方
│   ├── style-catalog.md                   # S01–S08 与公众号封面/师资卡/战报规范
│   ├── styles.json                        # 结构化风格与提示词库
│   ├── preserve-design-text-repair.md     # 保留原设计的局部修字流程
│   └── qa-checklist.md                    # 交付前自动核验与设计感目检清单
├── scripts/
│   ├── requirements.txt
│   ├── poster_kit.py                      # 正文/艺术字体子集、立体字、渲染核验与 check-env
│   ├── new_poster.py                      # 支持 --theme 的一键新建海报脚手架
│   ├── workspace_audit.py                 # 工作区批量审计与作品总览墙生成
│   └── scan_references.py                 # 本地参考图库盘点与联系表生成
└── templates/
    ├── 文案底稿.json                      # 含可选 hero_art/hero_bg/stats/bonus 的底稿模板
    └── themes/
        ├── sprint.py                      # 公众号蓝金学霸冲刺版
        ├── editorial.py                   # 活页手账体验/高颜值杂志版
        ├── lab.py                         # 白底学科手稿名师精英版
        └── promo.py                       # 红橙爆发毛笔冲刺转化版
```

## 品牌资产与自定义 LOGO 说明

- `assets/翰林国际教育-LOGO-02.jpg` 为翰林国际教育官方品牌标识原件，仅供公司内部及授权团队在合规宣传场景下使用，禁止擅自裁切、描摹或用于非授权用途。
- 如其他团队需要复用工具箱并替换为自有 LOGO，可通过环境变量 `POSTER_LOGO_PATH=/path/to/logo.jpg` 或在命令中追加 `--logo /path/to/logo.jpg` 覆盖默认 LOGO。
