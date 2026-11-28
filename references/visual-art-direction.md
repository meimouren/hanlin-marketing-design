# 公众号商业美工级规范与「AI 主视觉 + HTML 清晰文字」混合配方

> **为什么要从 v1 进化到 v2.0？** 与公众号真实美工稿相比，普通 HTML 模板容易败在三件事：① 用思源黑体当大字显得“PPT 感”；② 顶部切出傻大 112px 网页导航条且模块间隙空洞（1:3 超长稀疏网页）；③ 缺少贯通全画布的学科手稿/手账纸感物理氛围与金色麦穗、立体胶囊头等高转化组件。v2.0 从字体层、组件层和构图比例全面对齐一线公众号商业设计。

---

## 一、对齐公众号美工稿的六大视觉铁律

1. **大标题必须用“商业艺术字体 + PS 级双层立体字效”**：
   - 正文/表格用 `Noto Sans SC / HarmonyOS Sans` 保证清晰锐利，但首屏大标题严禁只放大正文字！
   - 技能 `assets/fonts/` 内置 **3 套 SIL OFL 1.1 免费可商用标题字体**：**得意黑**（`smiley`，理科冲刺）、**站酷快乐体**（`kuaile`，手账体验课）、**马善政毛笔楷书**（`brush`，大促/倒计时）。
   - 统一通过 `kit.display_font_css()` + `kit.art_title_html()` 渲染双层立体字：底层 `aria-hidden="true"` 负责粗外描边（`-webkit-text-stroke` + `paint-order: stroke fill`）和 3D 挤出深色阴影，顶层 `data-copy="..."` 负责金属/蓝白/红金渐变填色。
2. **砍掉顶部网页导航栏，LOGO 轻量融入首屏左上角**：
   - 将固定官方 LOGO 原文件（宽 `242–260px`，`height: auto`）嵌入首屏左上角圆角白底胶囊或直接融入纯净亮白报头，视觉立刻聚焦中央爆发式艺术大标题。
3. **全画布物理世界一体氛围**：
   - 用连续坐标格+数理草图（`sprint`）、阳光手账桌+金色 6 环螺旋装订圈（`editorial`）、白底分子手稿线稿（`lab`）或放射能量光波（`promo`）贯穿全图，不要让上下模块孤立漂浮在单调平底上。
4. **善用公众号高频吸睛组件（高密度紧凑排版，控好 `1:1.75 ~ 1:2.15` 比例）**：
   - **金色麦穗战绩榜（`stats`）**：3 组核心数据以对称金色麦穗 SVG 环抱一字排开；
   - **跨边立体渐变胶囊标题牌**：居中高光立体胶囊骑坐卡片顶边线（注意父容器需 `overflow: visible` 以免裁切）；
   - **亮点 + 人群并排双栏 / 横向三列图标条**：拒绝“适合人群”“课程亮点”各占一屏浪费高度，保持手机一屏信息饱满有抓手。
5. **严格遵守 0 溢出的双层 DOM 技巧**：
   - 斜体字（如 `SmileySans-Oblique`）左右两端须留 `16–20px` padding 给倾斜笔画与外描边；且 padding 只加在 `.art-stroke` / `.art-fill` 身上，不重复加到父容器上以免底层错位。
6. **高明度高对比原则**：默认亮色鲜艳（近黑像素远低于 35%）；仅用户点名要深色时切换深底。

---

## 二、两阶段混合配方：AI 纯视觉底图/插画 + HTML 清晰文字

当工具支持图像生成时，母版已留好两个标准化插槽（写在 `文案底稿.json`）：
- **`hero_art`（学科独立 3D 物件 / 立体手绘，存 `素材/主视觉插画.png`）**：开启后首屏自动切换为左标题右主视觉黄金布局；自动识别透明 PNG 或白底 JPG（`lab` 溶底、`sprint/promo/editorial` 自动装裱）。
- **`hero_bg`（高明度无字首屏/放射光波背景，存 `素材/主视觉背景.png`）**：开启后与 `sprint` / `promo` / `editorial` 的首屏底色融合叠加，提升材质与光影高级感。

### 强制生图底线
> 每条 Prompt 末尾务必保留：
> `Strictly NO TEXT, NO LETTERS, NO NUMBERS, NO CHINESE CHARACTERS, NO FORMULAS, NO LABELS, NO LOGO, NO WATERMARK, NO CARDS, NO PEOPLE.`

### 6 套实战验证分学科 AI 生图英文配方

1. **数学 / 物理冲刺（3D 玻璃棱镜与金环 · 适配 `sprint` `hero_art`）**
   > `Clean bright 3D studio render of a translucent frosted-glass icosahedron, cobalt-blue crystalline cube, brushed golden brass orbital ring, and glowing sky-cyan light refraction arcs floating in a compact diagonal cluster. Luminous bright studio lighting, clean white/ice-blue isolated background with generous margins. Strictly NO TEXT, NO LETTERS, NO NUMBERS, NO FORMULAS, NO LOGO, NO PEOPLE.`
2. **化学 / 理化实验室（蓝红硼硅玻璃器皿 · 适配 `lab` `hero_art`）**
   > `Premium text-free scientific 3D still life: clear borosilicate Erlenmeyer flask with brilliant sky-blue liquid, smaller cylindrical beaker, and sleek cobalt-blue & scarlet-red ball-and-stick molecular structure. Bright icy daylight studio lighting, isolated clean white backdrop with generous empty borders. NO orange, NO green, NO TEXT, NO LETTERS, NO FORMULAS, NO LOGO.`
3. **创意综合 / 杂志风（哑光立体剪纸拼贴 · 适配 `editorial` `hero_art`）**
   > `Sophisticated layered matte paper-cut collage of stylized geometric shapes, sunny lemon and coral-orange layered cards, deep teal triangle and tiny sparkles with crisp physical cast shadows. Editorial poster aesthetic, isolated clean cream background with generous margin. NO glass, NO TEXT, NO LETTERS, NO NUMBERS, NO LOGO.`
4. **生物 / 脑科学（通透微观细胞与叶片 · 适配 `lab` 改薄荷绿 `hero_art`）**
   > `Bright fresh 3D editorial render of glowing mint-emerald DNA double helix, translucent botanical leaf silhouettes, and soft teal cellular spheres in compact upward motion. Natural daylight studio lighting, clean white isolated background with generous margins. NO clinic clutter, NO TEXT, NO LETTERS, NO NUMBERS, NO LOGO.`
5. **信息学 / 商赛（亮紫三维磨砂矩阵 · 适配 `sprint` 改电光紫 `hero_art`）**
   > `Clean bright 3D isometric cluster of frosted translucent lilac glass cubes, sleek metallic white ribbons, and vivid tangerine-orange accent spheres. High-key bright studio lighting, clean white/lavender isolated backdrop, refined tech editorial craft. NO code text, NO dark cyberpunk, NO TEXT, NO LETTERS, NO NUMBERS, NO LOGO.`
6. **大促 / 冲刺 / 倒计时全幅首屏底图（流光丝绸辐射背景 · 适配 `promo` / `sprint` `hero_bg`）**
   > `Energetic luminous poster hero background, portrait 4:5, vibrant warm tangerine orange and radiant golden yellow (or electric cobalt and sky cyan) dynamic satin light swooshes concentrated at the outer edges, leaving the central 70 percent smooth and clean for crisp Chinese display typography. Strictly NO TEXT, NO LETTERS, NO NUMBERS, NO BOXES, NO LOGO, NO DARK AREAS.`

---

## 三、4 套内置母版与商业艺术字速查

| `--theme` | 视觉定位 | 主标商业艺术字体 | 招牌公众号美工特征 |
| --- | --- | --- | --- |
| `sprint` | **公众号蓝金学霸冲刺版**（默认） | `得意黑`（双层金白 3D 立体字） | 淡蓝坐标公式手稿通底 + 金色麦穗战绩 + 跨边胶囊 + 亮点/人群并排双栏 |
| `editorial` | **活页手账体验/高颜值杂志版** | `站酷快乐体`（粗描边渐层大字） | 阳光金黄底 + 逼真金色 6 环金属螺旋装订圈 + 荧光笔高光 + 爆炸星形价签 |
| `lab` | **白底学科手稿名师精英版** | `得意黑`（红蓝撞色渐变立体字） | 纯净冷白分子手稿底纹 + 红蓝双色顶带 + 横向三列立体小图标 + 溶底插画 |
| `promo` | **红橙爆发毛笔冲刺转化版** | `马善政毛笔楷书`（金红立体书法） | 橘红放射光波首屏 + 紧凑对比双栏 + 暖金顶部价格票券 + 高转化行动底栏 |
