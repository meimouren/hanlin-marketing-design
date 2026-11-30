# 商业海报美术指导与「AI 主视觉 + HTML 清晰文字」混合配方

> **核心痛点与破局**：纯 HTML 默认模板容易做出“网页卡片堆砌感”（上下 4 个相同的白底圆角框、小标题、零视觉焦点）；而纯 AI 生图又会把中文小字、日期和课表写糊写错。**真正顶尖的教育海报，是把“商业级版式节奏 + AI 无字纯视觉主图 + HTML 高倍率清晰文字”合二为一。**

---

## 一、反“网页模板感”六条视觉铁律

在动手或交付前对照检查，任何一条踩坑都必须调整版式：

1. **严禁“四连白卡片”堆砌**：不要用 4 个外形、阴影、边框完全相同的白色大圆角 `.card` 从头排到尾。相邻模块必须换节奏（全宽实色过度带 → 开放式横线/左轨清单 → 双列 Bento 拼图或细线斜体序号格 → 打孔票券课表 → 全宽撞色导师带）。
2. **禁止仅改 `文案底稿.json` 交差**：默认底稿只是数据结构起点，必须用 `--theme` 选出匹配课程调性的商业母版，再微调主辅色调与学科图形，使每场活动都像专属设计。
3. **首屏必须具备 ≥ 5:1 的字号比例反差与视觉锚点**：用 `100–160px` 巨型英文赛事缩写或焦点数字（如 `hero_stamp`）搭配 `80–96px` 中文主标题，与 `28–34px` 正文拉开鲜明体量差；右侧或角落配置破框插画/SVG 主视觉，不要让首屏只剩干瘪文字。
4. **品牌顶栏要“通栏报头”而非“网站导航栏”**：全宽纯白顶栏铺底边压细线/墨线，左侧原比例官方 LOGO，右侧放极简期刊/课程眉标；不要把 LOGO 关进一个浮在蓝天背景上的圆角大胶囊里。
5. **用全宽实色带与撕票/打孔细节塑造印刷印刷品质感**：核心卖点（`highlight` + `tags`）、价格带、加赠福利（`bonus`）、导师带与底部 CTA 要善用撞色底块、虚线打孔缺口、微倾斜贴纸阴影或双色分割线。
6. **高明度优先与硬核对比度**：保持大面积明亮高调（冷白/奶油纸/天蓝/明橙/青柠），核心 CTA 和价格数字使用明快饱和反差色；浅底深字、亮块配重字，近黑大面积底（>35%）仅在用户点名时启用。

---

## 二、核心杀手锏：两阶段混合工作流（AI 纯视觉主图 + HTML 清晰文字）

只要当前环境有图像生成工具（或团队成员可先用即梦 / GPT Image / Midjourney 出一张底图），**优先执行两阶段生成**：

### 第 1 阶段：生成一张纯视觉、零文字的 `hero_art` 或 `hero_bg`

- **`hero_art`（独立物件/透明感插画，推荐放入 `素材/主视觉插画.png`）**：适合放在首屏右侧，如透明/浅底的 3D 玻璃烧瓶、几何多面体、手工剪纸拼贴、立体棱镜或竞赛符号簇。填入 `文案底稿.json` 的 `"hero_art": "素材/主视觉插画.png"`。
- **`hero_bg`（全幅高明度光影背景，推荐放入 `素材/主视觉背景.png`）**：适合 `promo` / `sprint` 强动感海报，如丝绸流光缎带、高明度空气感渐层，**中央及左侧 70% 必须留出纯净均匀区域供 HTML 排大字**，装饰集中于外围边角。填入 `文案底稿.json` 的 `"hero_bg": "素材/主视觉背景.png"`。

#### 强制生图底线（写进 Prompt 末尾）
> **严格禁止生成任何内容**：`NO TEXT, NO LETTERS, NO NUMBERS, NO CHINESE CHARACTERS, NO FORMULAS, NO LABELS, NO LOGO, NO WATERMARK, NO CARDS OR RECTANGULAR PANELS, NO PEOPLE.`
> 生成后先肉眼检查，如图像里带出乱码英文、假公式或伪造 LOGO，**重生成或裁干净再入库**。

### 实战验证英文提示词配方（按学科直接改编）

#### 配方 1：数学 / 物理竞赛（3D 精密几何棱镜 · 适配 `sprint`）
```text
Use case: ads-marketing education poster key visual. Clean bright 3D studio render of translucent frosted glass polyhedron, cobalt-blue crystalline geometric cube, golden brass compass ring, and glowing light refraction arcs arranged in a compact diagonal cluster. Luminous icy studio lighting, crisp specular highlights, airy clean background (isolated light/transparent backdrop, no floor, no panel). Palette: bright cobalt blue #0b66e4, sky cyan #49c8ff, warm amber gold #ffd54a, crisp white. Generous empty margin around the cluster. Strictly NO TEXT, NO LETTERS, NO NUMBERS, NO FORMULAS, NO LOGO, NO PEOPLE, NO CARDS.
```

#### 配方 2：化学 / 理科实验（蓝红 3D 玻璃器皿 · 适配 `lab` / S07）
```text
Use case: ads-marketing. Asset type: text-free scientific 3D illustration for the upper right of a bright education poster. A clean modern laboratory still life: one clear borosilicate Erlenmeyer flask with brilliant cool-blue liquid, one smaller cylindrical glass beaker with pale ice-blue liquid, and a sleek ball-and-stick molecule made of glossy cobalt-blue and scarlet-red spheres with silver rods. Subtle clear glass bubbles, compact triangular arrangement, bright icy studio lighting, crisp silhouettes, isolated clean light/transparent background with generous margin. NO orange, NO green, NO cartoon, NO TEXT, NO LETTERS, NO FORMULAS, NO LOGO, NO WATERMARK.
```

#### 配方 3：综合竞赛 / 创意学科（橙绿哑光立体剪纸拼贴 · 适配 `editorial` / S04/S05）
```text
Use case: ads-marketing. Asset type: decorative tactile paper-cut collage illustration for a bright orange and cream editorial education poster. Layered thick matte cut-paper shapes with crisp physical cast shadows: faceted geometric cards, stylized lab or academic silhouettes in warm cream, vivid mint-green liquid layer, sunny lemon-yellow accent circles, and deep emerald teal elements. Editorial modern magazine aesthetic, tactile matte paper texture, no glass, no photorealism, compact diagonal composition, isolated light/transparent background with generous margin. Palette: #fff4da, #8ce8ba, #087e68, #ffe15b, #ff6826. NO TEXT, NO LETTERS, NO NUMBERS, NO FORMULAS, NO LOGO.
```

#### 配方 4：生物 / 脑科学（通透微距生命科学 · 适配 `lab` 改薄荷绿 / `editorial`）
```text
Use case: ads-marketing education poster illustration. Bright clean modern 3D & editorial render of stylized glowing mint-emerald DNA double helix, translucent botanical leaf silhouettes, and soft teal/mint cellular spheres floating in compact upward motion. Fresh natural studio daylight, airy glassmorphism texture, crisp contours, isolated clean light/transparent backdrop with generous empty margins. Palette: bright emerald #087e68, mint #7de8bd, warm pale gold #ffe56b, crisp white. NO medical clinic clutter, NO TEXT, NO LETTERS, NO NUMBERS, NO LABELS, NO LOGO.
```

#### 配方 5：信息学 / AI / 商赛（亮紫科技三维模块 · 适配 `sprint` 改浅紫白 / `lab`）
```text
Use case: ads-marketing education poster focal graphic. Clean bright modern 3D isometric cluster of translucent frosted lilac glass cubes, glowing lavender circuit nodes, sleek metallic white ribbon curves, and small bright tangerine-orange accent spheres. High-key bright studio lighting, clean white/lavender tint isolated background, refined tech editorial look (not dark cyberpunk). Palette: bright violet #7443dc, soft lilac #cab8ff, vivid orange #ff7438, crisp white. NO code screens with text, NO TEXT, NO LETTERS, NO NUMBERS, NO LOGO.
```

#### 配方 6：考前冲刺 / 报名倒计时 / 暖色促销全幅背景（`hero_bg` · 适配 `promo` / S05/S06）
```text
Sophisticated energetic abstract poster background, portrait 4:5 composition. Dominant very bright tangerine orange and luminous golden yellow with crisp white satin highlights and subtle cobalt-blue dynamic ribbons sweeping around the outer edges. Keep the large central 75% and upper-left area clean with a smooth uniform bright gradient so separately typeset white Chinese headlines stay highly legible. Refined advertising craft, smooth satin curves, high-key lighting. Strictly NO TEXT, NO LETTERS, NO NUMBERS, NO CLOCKS, NO BOXES, NO CARDS, NO PEOPLE, NO LOGO, NO DARK AREAS.
```

### 第 2 阶段：用 `new_poster.py --theme` 合成高清中文与核验

1. 将生成的图片放进 `<项目>/素材/`（如 `素材/主视觉插画.png`），写入 `文案底稿.json` 的 `"hero_art"`（或 `"hero_bg"`）。
2. 如果图片是带浅白底而非真正透明 PNG（在白底 `lab` 首屏可配合 `mix-blend-mode: multiply` 溶底，或在 `editorial` 里加画框投影 `border: 10px solid #fff4da; box-shadow: 8px 9px 0 #b83c10` 像杂志贴图一样自然嵌入！）。
3. 运行 `python build.py` 经 `poster_kit.render()` 全自动检验文案、溢出、官方 LOGO 与清晰度，并目检 `核验/手机390宽预览.png`。

---

## 三、零指令防撞脸选型规则 + 4 套内置商业级主题

同事只需直接发送课程文案/大纲，**不需要指定任何风格名词**。使用 `new_poster.py "<名称>" --theme auto --scene "<活动类型>"` 时按**活动意图优先 + 同目录自动避重**路由，并在出图后附带备选风格推荐提示：

| `--theme` | 视觉定位 | 对应 `S01–S08` | 适用课程与核心招牌特征 |
| --- | --- | --- | --- |
| **`sprint`** | 明亮光感理工冲刺风 | `S01` / `S02` 亮色 / `S03` 亮色 | 考前冲刺、模考、刷题抢分；斜切光束首屏、悬浮琥珀金卖点桥、蓝青 Bento 拼图格与建筑感课表 |
| **`editorial`** | 撞色杂志编辑风 | `S04` / `S05` 创意延展 | **体验课 / 试听 / 抢先学 / 私教**首选；珊瑚橙首屏、柠檬黄倾斜贴纸标题、深翠绿卖点带与撕票打孔课表卡 |
| **`lab`** | 学院实验室现代风 | `S07` / `S08` 及竞赛简章 | **全程班 / 招生简章 / 理化生竞赛 / 名师**首选；冷白细网格实验室首屏、钴蓝朱红撞色标题、左轨清单与双色模块卡 |
| **`promo`** | 暖橙红金灵动转化风 | `S05` / `S06` / 倒计时 | **报名倒计时 / 限时特惠 / 9.9 体验**首选；橘金流光首屏、奶油黄微倾缎带、双色微倾对比卡与顶部大价格票券卡 |

**交付结尾标准推荐提示模板**（由 AI 附在回复最后，用大白话提示可换皮选项）：
> “本次已根据您的课程类型自动匹配了「**＜当前风格中文名＞**」并完成清晰度与官方 LOGO 核验。如果您想看其他视觉感觉，直接回复对应数字即可一键换皮：**1. ＜备选1＞ / 2. ＜备选2＞ / 3. ＜备选3＞**。”

---

## 四、无生图工具时进一步拉高设计感的 4 个技巧

1. **填满高阶结构字段**：在 `文案底稿.json` 中善用 `eyebrow`（英文学术眉标）、`hero_stamp`（如 `TOP 1%`、`2天`、`10H`、`限时¥99`）、`stats`（2–3 项大数字战绩卡）和 `bonus`（撕票加赠条），画面立刻从“只有文字卡片”变成信息层次丰富的杂志编排。
2. **用 `hero_event` 英文/数字打主锚**：保留简洁的 `event`（例如 `AMC 10/12`、`CCC`、`USACO`），主题脚本会自动按长度放大到 `96–146px` 作为首屏第一眼视觉重锤。
3. **按课程改换配色变量（别只照抄一种颜色）**：比如 `sprint` 用于生物 (`S04`) 时把钴蓝主色改写成深森绿 `#076a56` + 浅薄荷 `#22b596`；用于信息学 (`S03`) 亮色版时改写成明快电光紫 `#6c3de0` + 琥珀橙 `#ff7c34`；同时把主题内联 `HERO_*_SVG` 换成学科关联图形（如神经元/树状结构/天平/函数曲线）。
4. **不要往 `hero-art` 硬塞低质图或假二维码**：宁可精致简洁的内联分层 SVG，也不用粗糙剪贴画。

---

## 五、已有高颜值图片模型成品时的“保留原设计修字”路线

如果用户或设计师**已经用即梦 / Midjourney / GPT Image 生成了一张整体构图与画风极优秀、仅中文小字/课表模糊或 LOGO 不对的海报**，不要推翻重做：直接按 [references/preserve-design-text-repair.md](preserve-design-text-repair.md) 执行——保留原图画风、背景纹理、插画和大标题，把模糊区域局部抹平重绘为清晰独立 HTML/SVG 文字，并替换为 `assets/翰林国际教育-LOGO-02.jpg` 高倍导出。
