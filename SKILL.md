---
name: hanlin-marketing-design
description: |
  制作与优化翰林公众号招生、考前冲刺、体验课、报名倒计时等商业营销海报，以及公众号封面、师资卡、战报、信息图。
  内置 3 套免费可商用 SIL OFL 1.1 艺术标题字体（得意黑/站酷快乐体/马善政毛笔楷书）、PS 级双层立体字效、4 套公众号美工级母版（sprint/editorial/lab/promo）、AI 纯视觉主图混合配方、官方 LOGO 防错拦截与局部修字流程。
  当用户提到做海报、改海报、重做海报、提升海报设计感、招生海报、冲刺班海报、体验课海报、报名倒计时、公众号封面、师资卡、战报、海报文字模糊、替换官方 LOGO 或审计海报目录时，使用此 skill。
homepage: https://github.com/meimouren/hanlin-marketing-design
metadata:
  openclaw:
    emoji: 🎨
    requires:
      bins:
        - python
---

# 翰林营销海报制作（v2.0.0 · 公众号商业美工级重构）

结合**内置商业海报艺术字体 + PS 级立体字效 + 公众号高密度美工组件 + 可选 AI 纯视觉底图/主视觉 + Playwright 2× 高清独立排字核验**，让 AI 做出的课程海报既具备专业美工的视觉抓力与紧凑比例（`~1:1.75~1:2.15`），又保持 100% 锐利精准的中文小字、课表、二维码与官方 LOGO 原件。

## 一、团队视觉与品牌硬性规范

1. **默认明亮鲜艳风格**：优先明亮、鲜艳、有活力的视觉配色（亮钴蓝+金黄、暖阳手账黄+橘橙、纯净冷白实验室+红蓝、红橙爆发大促等）；不要把单一配色套用到全部海报。
2. **排除暗沉深色风**：避免大面积近黑、深海军蓝、压暗金色粒子等暗沉背景——即使参考图采用此风格，也应转为明亮配色；**仅当用户明确指定要深色风格时优先按用户指定执行**。
3. **固定官方 LOGO 原文件**：每张海报均须直接置入技能自带的官方 LOGO 原文件 [assets/翰林国际教育-LOGO-02.jpg](assets/翰林国际教育-LOGO-02.jpg)（或工作区根目录同名官方文件 / `POSTER_LOGO_PATH`）。保持标志完整与原始比例（`height: auto`），**放到左上角紧凑白底徽标胶囊或融入报头，不要切出 112px 高的傻大网页导航栏**，不得裁切、拉伸或由 AI 重画代替。
4. **文字必须独立高倍排版**：中文正文、日期、课时、价格与战绩数字一律使用独立 HTML 文字层排版并按 `文案底稿.json` 逐项核对；标题优先用 `kit.display_font_css()` + `kit.art_title_html()`。

## 二、先选定制作路线（三条清晰通道）

1. **路线 A · 公众号美工母版 + AI 纯视觉主图/底图（综合最优，推荐优先采用）**
   - 用 `new_poster.py --theme <sprint|editorial|lab|promo>` 启用对应公众号级母版（已内置 **得意黑 / 站酷快乐体 / 马善政毛笔** 与麦穗战绩、立体胶囊头、活页装订环、学科手稿通底等美工组件）。
   - 若当前会话支持生图工具，先按 [references/visual-art-direction.md](references/visual-art-direction.md) 生成 1 张**零文字/零 LOGO**的学科 3D 物件（`hero_art`）或全幅氛围底图（`hero_bg`），合入母版产出兼顾图片质感与 2× 锐利排字的旗舰海报。
2. **路线 B · 公众号商业母版直出（无生图工具也可出彩）**
   - 先读 [references/visual-art-direction.md](references/visual-art-direction.md) 与 [references/style-catalog.md](references/style-catalog.md)，选对 `--theme` 母版，尽量填好 `eyebrow`、`hero_stamp`、`stats`（触发金色麦穗勋章）与 `bonus`，**保持 1:1.75–1:2.2 的紧凑高密度比例，严禁拖成稀疏的四连白卡片长网页**。
3. **路线 C · 保留图片模型整图的局部修字模式**
   - 当用户已用图片模型做出整张满意的底图，仅要求“小字清晰可读”“重排课表”或“替换官方 LOGO”时，锁定原画风与大构图，仅高倍重写模糊文字层。具体执行 [references/preserve-design-text-repair.md](references/preserve-design-text-repair.md)。

## 三、定位视觉主题与字体风格

1. 必读 [references/visual-art-direction.md](references/visual-art-direction.md) 与 [references/style-catalog.md](references/style-catalog.md)（配色见 [references/styles.json](references/styles.json)）。
2. 四套公众号商业级母版（内置 SIL OFL 1.1 开源商用艺术字体见 [assets/fonts/LICENSES.md](assets/fonts/LICENSES.md)）：
   - `--theme sprint`（**公众号蓝金学霸冲刺版**）：`得意黑` 立体双层白描边主标 + 淡蓝坐标公式手稿通底 + 金色麦穗战绩 + 跨边胶囊 + 亮点/人群并排双栏（适配 `S01` / `S02` 亮色 / `S03` 亮色）。
   - `--theme editorial`（**活页手账体验/高颜值杂志版**）：`站酷快乐体` 立体描边大字 + 金色 6 环活页装订手账本 + 荧光笔高光卖点 + 爆炸价签（适配 `S04` / `S05` 创意延展）。
   - `--theme lab`（**白底学科手稿名师精英版**）：`得意黑` 红蓝撞色渐变标题 + 纯净冷白分子/坐标手稿通底 + 横向三列立体图标特色 + 溶底 `hero_art`（适配 `S07` / `S08` 及理化生竞赛）。
   - `--theme promo`（**红橙爆发毛笔冲刺转化版**）：`马善政毛笔楷书` 金红立体大字 + 橘红放射光效首屏 + 紧凑双栏 + 暖金大价格票券（适配 `S05` / `S06` 促销/倒计时）。

## 四、标准制作流程（使用跨平台工具箱）

优先使用技能 `scripts/` 下的共享工具，**禁止在项目目录内复制 `render.cjs` 或写死 Playwright 路径**：

1. **新建指定主题的项目骨架**：
   ```bash
   python scripts/new_poster.py "<海报名称>" --theme sprint
   ```
   （可用 `--list-themes` 查看 4 套主题说明；`python scripts/poster_kit.py check-env` 可确认浏览器、正文字体、商业艺术字与官方 LOGO 就绪。）
2. **编写高密度底稿与定制视觉**：
   - 将所有确认文字填入 `文案底稿.json`（老师照片填 `photo`，真二维码填 `qr` 及 `qr_target`）。
   - 善用 `eyebrow`、`hero_stamp`、`stats`（触发金色麦穗或数据卡片）、`bonus`（加赠栏）以及可选 `hero_art` / `hero_bg`；有真实老师照片时在导师栏正常展示。
   - **关键版式守护**：正文字号保持 `23–29px` 紧凑清晰，避免把几行字拉到 `3000px+` 稀疏空屏；使用 `kit.art_title_html()` 时确保 `.art-stroke` 加 `aria-hidden="true"`、仅 `.art-fill` 挂 `data-copy`，且骑坐边线的胶囊头不置于 `overflow: hidden` 容器内。
3. **核验并导出成品**：
   ```bash
   python "<项目目录>/build.py"
   ```
   自动生成内嵌 `woff2` 正文字体与 `PosterDisplay` 商业艺术字体子集、写出 `*_可编辑.html` 并由 `poster_kit.render()` 逐项校验。只有全部通过才会导出 2× `*_高清.png`（`2160px` 宽）和 `*_分享.jpg`。
4. **三尺度目检与总览刷新**：
   - 实际打开 `核验/手机390宽预览.png`、`核验/首屏艺术字_200%.png`、`核验/课表_200%.png` 与 `核验/最小字号文字_200%.png`（对照 [references/qa-checklist.md](references/qa-checklist.md)）。
   - 在工作区根目录运行 `python scripts/workspace_audit.py` 刷新 `作品总览.html`。

## 五、文案与素材事实边界

- **事实零沿用**：价格、原价、折扣、年份、日期、星期、时段、地点、课时、导师资历、战绩与二维码必须来自本次确认材料，**严禁从参考海报或示例底稿顺手沿用**。
- **真实照片与评价**：复用老师照片前核实人物与课程匹配，不生成冒充真实老师的形象；聊天截图不篡改原话、不暴露隐私。
- **二维码严格保护**：必须使用已确认的原始二维码图片，保持方正与四周白边净空，禁止 AI 重画；传入 `--qr-expect` 自动解码比对。无二维码时留空不画假码。
- **缺项处理**：可缺省模块留空即可（脚本自动省略）；核心信息缺失先明确询问并完成不依赖缺项的安全版本。

## 六、交付前检查

交付必须包含经工具箱核验导出的 `*_高清.png`、`*_分享.jpg` 与 `*_可编辑.html`，向用户简述所用母版/商业艺术字、实际像素尺寸及 `核验/` 校验结论（见 [references/qa-checklist.md](references/qa-checklist.md)）。**依然做成四连相同白卡片或高宽比极度稀疏的网页风半成品不算高质量交付。**

## 七、整理本地参考图库

```bash
python scripts/scan_references.py <源图片目录> <独立输出目录>
```
