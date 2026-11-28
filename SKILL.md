---
name: hanlin-marketing-design
description: |
  制作与优化翰林课程招生、考前冲刺、体验课、报名倒计时等营销海报，以及公众号封面、师资卡、战报、信息图。
  内置 4 套商业级海报母版（sprint / editorial / lab / promo）、8 套风格规范（S01–S08）、AI 纯视觉主图 + HTML 高清独立文字混合配方、官方 LOGO 防错拦截与局部修字流程。
  当用户提到做海报、改海报、重做海报、提升海报设计感、招生海报、冲刺班海报、体验课海报、报名倒计时、公众号封面、师资卡、战报、海报文字模糊、替换官方 LOGO 或审计海报目录时，使用此 skill。
homepage: https://github.com/meimouren/hanlin-marketing-design
metadata:
  openclaw:
    emoji: 🎨
    requires:
      bins:
        - python
---

# 翰林营销海报制作

将课程文案或现有海报转化为**兼具顶级商业海报视觉张力与 2× 高清锐利中文排版**的成品。通过「商业级版式母版 +（可选）AI 无字主视觉 + HTML/Playwright 独立字体渲染 + 自动核验拦截」，彻底解决 AI 生图中文糊字与纯 HTML 模板显单调的问题。

## 一、团队视觉与品牌硬性规范

1. **默认明亮鲜艳风格**：优先明亮、鲜艳、高活力的视觉配色（珊瑚橙+翠绿青柠、明快钴蓝+琥珀金、冷白冰蓝+朱红、橘橙暖金等；不要把单一蓝白方案套用到全部海报）。
2. **排除暗沉深色风**：避免大面积近黑、深海军蓝、压暗金色粒子等暗沉背景——即使参考图采用此风格，也应转为明亮配色；**仅当用户明确指定要深色风格时优先按用户指定执行**。
3. **固定官方 LOGO 原文件**：每张海报均须直接置入技能自带的官方 LOGO 原文件 [assets/翰林国际教育-LOGO-02.jpg](assets/翰林国际教育-LOGO-02.jpg)（或工作区根目录同名官方文件 / `POSTER_LOGO_PATH` 指定文件）。保持标志完整与原始比例（`height: auto`），**不得裁切、拉伸变形、用文字拼排、描摹或由 AI 重画代替**。
4. **文字必须独立高倍排版**：中文正文、日期、课时、价格与战绩数字一律使用独立 HTML 文字层排版并按 `文案底稿.json` 逐项核对；绝不把正文字体交给图片模型直出。

## 二、先选定制作路线（三条清晰通道）

1. **路线 A · 混合旗舰模式（最接近顶尖图片模型视觉质感，推荐优先采用）**
   - 当会话具备图像生成工具（或用户提供无字主视觉原画）时，先按 [references/visual-art-direction.md](references/visual-art-direction.md) 中的提示词配方，**生成 1 张纯视觉、无任何文字/数字/LOGO/卡片框的主题插画或背景图**（存为 `素材/主视觉插画.png` 或 `素材/主视觉背景.png`），写入 `文案底稿.json` 的 `hero_art` 或 `hero_bg`，再通过多主题工具箱合入独立高清中文。
2. **路线 B · 商业母版定制模式（无生图工具或快速出图）**
   - 先读 [references/visual-art-direction.md](references/visual-art-direction.md) 与 [references/style-catalog.md](references/style-catalog.md)，使用 `new_poster.py --theme <sprint|editorial|lab|promo>` 选择最契合课程气质的母版，启用 `eyebrow` / `hero_stamp` / `stats` / `bonus` 等杂志层次模块，并按课程学科调整主辅配色与主题 SVG 视觉，**严禁只改 JSON 文案停留在四个相同白色圆角卡片的网页风**。
3. **路线 C · 保留图片模型设计的局部修字模式**
   - 当用户已经认可某张图片模型海报的整体画风和构图，仅要求“字体清晰可读”“重排课表”或“换上官方 LOGO”时，锁定原比例、构图与清晰视觉元素，仅高倍重写文字层。具体执行 [references/preserve-design-text-repair.md](references/preserve-design-text-repair.md)。

## 三、定位视觉主题与风格（S01–S08）

1. 读取 [references/visual-art-direction.md](references/visual-art-direction.md)（美术指导与提示词库）和 [references/style-catalog.md](references/style-catalog.md)（`S01–S08` 与公众号封面/师资卡/战报/信息图规范），在 [references/styles.json](references/styles.json) 查看配色与避坑说明。
2. 四套商业母版速配建议：
   - `--theme sprint`：明亮光感理工冲刺风（适配 `S01` / `S02` 亮色 / `S03` 亮色）。
   - `--theme editorial`：撞色杂志编辑风（强设计感主推、私教/专题，适配 `S04` / `S05` 创意延展）。
   - `--theme lab`：学院实验室现代风（物理/化学/生物全程班与简章名师，适配 `S07` / `S08` 及科研竞赛）。
   - `--theme promo`：暖橙红金灵动转化风（报名倒计时、体验课、促销转化，适配 `S05` / `S06`）。

## 四、标准制作流程（使用跨平台工具箱）

优先使用技能 `scripts/` 下的共享工具（例如 `~/.workbuddy/skills/hanlin-marketing-design/scripts/`），**禁止在项目目录内复制 `render.cjs` 或写死 Playwright 路径**：

1. **新建指定主题的项目骨架**：
   ```bash
   python scripts/new_poster.py "<海报名称>" --theme editorial
   ```
   （可用 `--list-themes` 查看 4 套主题说明；首次使用可先跑 `python scripts/poster_kit.py check-env`。）
   将自动创建 `<名称>_<日期>/`，生成对应的商业版式 `build.py`、`文案底稿.json` 与 `素材/翰林国际教育-LOGO-02.jpg`。
2. **注入主视觉与确认文案**：
   - 将所有确认文字填入 `文案底稿.json`（老师照片路径填 `photo`，真二维码填 `qr` 及预期解码值 `qr_target`）。
   - **拉高设计感动作**：尽量填好 `eyebrow`、`hero_stamp`（如 `10H` / `2天` / `TOP 1%`）、以及有数据支撑时的 `stats` 与 `bonus`；若有生图能力，生成无字 `hero_art` 或 `hero_bg` 填入对应字段。
   - 如需要换学科色系（如生物换翠绿+薄荷、信息学换亮紫+橙）或微调板块节奏，直接定制 `build.py` 的 CSS 与 SVG，保持文字节点通过 `t('键')` 绑定 `data-copy`。
   - 1080 逻辑宽画布参考范围：外边距 `48–64px`，首屏大标题/英文焦点 `84–156px`，模块标题 `40–48px`，正文 `28–34px`，脚注 ≥ `22px`。内容多时优先加长画布或拆主图/详情图，不靠缩字塞满。
3. **核验并导出成品**：
   ```bash
   python "<项目目录>/build.py"
   ```
   内部自动子集化嵌入 `woff2` 字体、生成 `*_可编辑.html` 并调用 `poster_kit.render()`。**只有文案逐项核对、无溢出裁切、官方 LOGO 校验全部通过，才会导出 `*_高清.png`（2× 像素，2160px 宽）和 `*_分享.jpg`**；已有 HTML 或修字稿可直接用命令行：
   ```bash
   python scripts/poster_kit.py render "<项目>/海报_可编辑.html" --copy "<项目>/文案底稿.json" --crop ".schedule:课表"
   ```
4. **三尺度目检与总览刷新**：
   - **必须实际查看 `核验/手机390宽预览.png`**：检查首屏有没有视觉冲击与比例反差、模块节奏是否有撞色/呼吸变化、文字是否在手机宽度清晰可读；同时抽检 `核验/课表_200%.png` 与 `核验/最小字号文字_200%.png`（对照 [references/qa-checklist.md](references/qa-checklist.md)）。
   - 完成或修改作品后，在工作区根目录运行 `python scripts/workspace_audit.py` 刷新 `作品总览.html`。

## 五、文案与素材事实边界

- **事实零沿用**：价格、原价、折扣、年份、日期、星期、时段、地点、课时、导师资历、战绩与二维码必须来自本次确认材料，**严禁从参考海报或示例底稿顺手沿用**（注意替换 `文案底稿.json` 里的示例老师和示例价格）。
- **真实照片与评价**：复用老师照片前核实人物与课程匹配，不生成冒充真实老师的形象；聊天截图不篡改原话、不暴露隐私。
- **二维码严格保护**：必须使用已确认的原始二维码图片，保持方正与四周白边净空，禁止 AI 重画；传入 `--qr-expect` 自动解码比对。无二维码时留空不画假码。
- **缺项处理**：可缺省模块留空即可（脚本自动省略）；核心信息（如价格、开课日期）缺失时先向用户核实关键缺项，同步完成可安全延展布局的稿件并注明为待补稿。

## 六、交付前检查

交付必须包含经工具箱核验导出的 `*_高清.png`、`*_分享.jpg` 与 `*_可编辑.html`，向用户简述所用主题/风格、实际像素尺寸及 `核验/` 校验结论（见 [references/qa-checklist.md](references/qa-checklist.md)）。**只有 HTML 或生图提示词、或者只是四张雷同白卡片的半成品不算高质量交付。**

## 七、整理本地参考图库

新增团队历史参考图样本需生成编号联系表与统计清单时，运行：
```bash
python scripts/scan_references.py <源图片目录> <独立输出目录>
```
