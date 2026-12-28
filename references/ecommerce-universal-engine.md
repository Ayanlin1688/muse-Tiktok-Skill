# 全类目电商一致性与实拍质感写死协议（v16.0 美区合规 + 尺寸真实性版）

> 本协议基于海量真实电商带货视频、汽车工具灯（点亮外壳吞噬/机械变形）、充气气球圣诞树（零件拆解图导致游泳圈变异）、毛毡圣诞树（100%成功标杆）等多轮实测逐帧复盘，并内置 TikTok Shop 美区 2026-12 官方合规架构。
> 解决的核心痛点：**多图输入零件特征平均化、未装配图导致变异、视角漂移致透视畸变、缺少剧情与运镜感、20s/30s跨段二次三次突变、美区四条一票否决红线扣分。**
>
> ⚠️ **美区合规细则以 `references/tiktok-us-compliance-2026-12.md` 为唯一法定基准。**

---

## 一、全类目通用写死底层协议（任何品类 100% 强制执行）

### 协议 0：多图（2–4张）主从消歧与防缝合规则（2–4 Multi-Image Disambiguation Protocol）★★★ 终结变异核心
- **病理**：
  当用户上传 2–4 张图片（如 Image 1 为成品全景，Image 2 为散装零件图，Image 3 为说明书充气嘴），多模态模型的 Vision-Encoder 会将所有图片的特征平均混合。模型不知道“哪张是最终形态”，会误把散装零件（如未组装的中空圆环气球、拆散的螺丝卡扣）直接当成主体，画成叠放的游泳圈或畸形怪胎！
- **写死规则**：
  1. **主从绝对法定层级**：提示词首行必须硬性声明：
     `[Multi-Image Hierarchy Lock (2-4 Images): @图片1 defines 100% of the overall assembled 3D geometry, external volume, and canonical silhouette. @图片2-@图片4 provide secondary surface print, color sheen, and accessory details only. The model must STRICTLY IGNORE any disassembled components, hollow rings, loose tubes, or tool close-ups present in @图片2-@图片4, and NEVER render individual unassembled parts or donut rings. The product is rendered SOLELY as the fully assembled, fully inflated, complete finished product matching @图片1.]`
  2. **终态容积连续性（Solid Finished Volume）**：组装件或充气件必须统一定义为实心连贯整体，绝不出现任何散装零件特征。

---

### 协议 1：视图锁定与影视级动态运镜体系（View Lock & Dynamic Cinematic Grammar）★★★ 运镜与透视核心
- **病理**：
  模型随意生成的“端头对穿垂直视角”或“无规则悬浮镜头”，会导致细长产品在 2D 投影中缩成一点（如细长工作灯缩成大圆饼哑铃），或者让立体树身失去透视层次。
- **写死规则**：
  1. **严禁极端畸变视角**：禁止正上方垂直俯拍、端头轴向透视；
  2. **锁定三大黄金展示视点（View Lock）**：
     - **V-Hero（45° 主视侧景）**：机位位于产品 45° 侧前方、与产品中段或人眼平视齐平，完整展现产品的正面发光面/标签面与真实比例；
     - **V-Orbit（平视慢摇弧形运镜）**：保持与产品中段/人物平视高度，缓慢弧形平移，展现产品真实轮廓；**禁止低角度仰拍/俯拍夸大**；
     - **V-Slide（平行滑移）**：镜头沿产品平面方向缓慢平移或轻微后拉，保持产品与参照物的相对像素比例不变；**禁止推近变焦放大产品**。
3. **单镜头单向平滑移动（Single Smooth Vector）**：旧版 `muse（按秒计费）` 的 10/20/30/40 秒或 `muse（按条计费）` 的 10 秒单段内只允许一个方向的平滑运镜；Muse Video 2.0 的 1–60 秒单条仍只允许一个主要运动方向，严禁 3 秒内来回晃动或突然切镜。

---

### 协议 2：剧情节奏与张力架构（Narrative Pacing & Tension Flow）★★★ 告别干瘪摆拍
为了让电商带货视频兼具爆款吸引力与高级质感，每一段必须具备明确的剧情动作流（旧版 `muse` 按 10/20/30/40 或固定 10 秒；Muse Video 2.0 按用户指定 1–60 秒缩放）：
- **0–3s 黄金钩子（Hook Beat）**：
  - 拒绝空镜头！0.0s 开场人物已经在特定场景中执行核心动作（手持产品展示、小孩兴奋跑向圣诞树、汽修工弯腰检修）；
  - 0.0s 真实环境底噪即刻同步，第一秒开口说大白话痛点（“还在为挑礼物发愁？” / “今年不买掉叶子的真树”）。
- **3–7s 沉浸实证与物理反馈（Tactile Proof）**：
  - 人物执行 1 个克制的物理交互动作：用手指轻弹金属铝箔叶片产生清脆反光微动、用手轻按发热管、或微倾瓶身让日光掠过；
  - 镜头配合做平滑微推（Push-In），展现材质真实纹理与光影。
- **7–10s 情绪定格与生活化收束（Slice-of-Life Landing）**：
  - 人物自然收回手，后退半步或向镜头露出满意的日常微笑，镜头自然停留在产品与人物同框的温馨/专业全景，在动作中间自然切断。

---

### 协议 3：多段拼接（20s/30s）全状态遗传与对剪流（Chaining & Match Cut Continuity）
- **镜头对剪逻辑（Match Cut）**：
  - Part 1 结尾如果是人物侧面中景，Part 2 开头必须顺滑接续为同一人物的 45° 主动视角或特写推进，保持运动轴线连贯；
- **全状态继承语句（Part 2 / Part 3 必填）**：
  `[Segment Continuity: This is Part 2 continuing directly from Part 1. The product, character, wardrobe, and scene remain 100% physically identical to Part 1, strictly inheriting the exact same physical unit of @图片1. ZERO re-sampling, ZERO model changes across cuts.]`
- **L2 主体锁整段逐字原样复用**，确保拼接点前后产品与人物 100% 同一人、同一物。

---

### 协议 4：双锁一致性契约（Character & Product Contract）

#### 4.1 产品物理不变量（Product Invariants）：
必须从主参考图 `@图片1` 提取 5 项写死：
1. `材质与高光透光`：如金属光泽祖母绿铝箔（glossy metallic emerald-green foil）/ 磨砂工程塑料 / 琥珀色厚玻璃。
2. `3D 宏观几何外廓`：实心饱满圆锥体 / 10:1 纤细笔直长杆 / 刚性瓶身。
3. `色彩分区与连续性`：主色与辅色边界清晰，主功能面（如黄色发光条/绿色叶片）连续不被截断。
4. `组件白名单（Whitelist）`：点名顶饰金星、挂饰，严禁脑补白名单外物品。
5. `Listing 尺寸换算比例`：所有比例锚点必须由挂车 Listing 的实际尺寸 ÷ 成人/参照物真实尺寸换算得出；除 `[Listing Spec Lock]` 元数据块外严禁写 cm/inch 等数字；Listing 未知时使用 `neutral framing with no size reference object`，禁止随手写肩/膝/桌/门锚点。

#### 4.2 人物身份不变量（Immutable Persona Passport）：
- 跨场景全片冻结人物特征：发型发饰、固定耳饰、服装材质与颜色（如纯棉海军蓝长袖卫衣 + 浅灰色束口长裤）、自然微表情，全片绝对不换衣服、不换发型。

---

### 协议 5：三层动作安全分级（Zero Mutation & Third-Hand）
- **Tier 1（默认微动）**：呼吸起伏、发丝微动、自拍轻微呼吸感手持晃动。
- **Tier 2（唯一受控主动作）**：单手轻按产品表面、单指轻抚叶片、微倾产品展示反光。
- **Tier 3（高危禁止）**：严禁 10 秒内连续拆装、拔盖、双手交叠抓捏同一处、空中组装充气。

---

### 协议 6：iPhone 17 Pro Max 实拍蒸馏光学（固定注入）
- `Apple iPhone 17 Pro Max 24mm main wide camera, 9:16 vertical, bt709 native color profile, deep focus with natural phone auto-exposure (warm indoor fireplace shadows carrying faint sensor grain, natural window highlight clipping), subtle handheld drift and slight shutter softness on wrist movement. Zero beauty filter, zero studio bokeh, zero cinematic grading.`

---

### 协议 7：美区 2026-12 合规架构内置（TikTok Shop US Compliance Engine）★★★

> **美区全部合规细则以 `references/tiktok-us-compliance-2026-12.md` 为唯一法定基准。本节只列注入位置。**

美区提示词必须按顺序注入以下五道防火墙，缺一条即视为不合规：

#### 7.1 成人主导硬锁（Adult Presenter Hard-Lock）→ 注入 L2 人物层
```text
A 25-42 year old American adult creator leads every demonstration and delivers all spoken dialogue in a warm natural American adult voice.
```
如涉及母婴/玩具/童装，追加被动约束：
```text
A young child plays quietly in the soft-focus background, never looking at the lens, never speaking, never presenting the product, occupying well under twenty percent of frame time.
```

#### 7.2 客观度量清洗（Size & Claim Purge）→ 注入 L2 产品层
禁用词库：`oversized / extra-large / giant / huge / massive / jumbo / enormous / gigantic / life-size / full-size / king-size / xl / xxl / super-size`
替换方案：**不再自动替换成 `comfortable lap scale / tabletop footprint / forearm length` 等随意锚点**；必须使用 `[Listing Spec Lock]` 中由真实尺寸换算出的 `Derived scale anchor`；Listing 未知则用 `neutral framing with no size reference object`。
尺寸真实性完整协议见 **协议 11** 与 `references/tiktok-us-size-fidelity-2026-12.md`。

#### 7.3 纯净原片与小黄车安全区（Clean Footage）→ 注入 L5 闸门
```text
Clean raw camera footage, entirely free of on-screen text, no titles, no subtitles, no discount stickers, no floating price badges, no watermarks. The lower-right corner is kept completely clear and unobstructed for the TikTok Shop orange basket UI.
```

#### 7.4 解剖学完整性（Anatomical Integrity）→ 注入 L5 闸门
```text
Exactly two natural human hands, one left and one right, five fingers each, zero extra limbs, zero anatomical distortion.
```

#### 7.5 品牌商标中性化（Brand Neutralization）→ 注入 L3 场域层
车厂/数码/潮牌一律替换：
`an American pickup truck` / `a compact modern SUV` / `a standard smartphone` / `a common household laptop`
严禁出现 Tesla / Ford / Toyota / BMW / Mercedes / Audi / Honda / Nissan / Jeep / Apple logo / Samsung / Nike / Adidas / Gucci / Disney 等字样。

---

### 协议 8：中国抖音电商零违规防火墙（2026-12-28 双层规则版）

> 完整来源与类目门禁见 `references/douyin-ecommerce-compliance-2026-12.md`。

#### 8A. 平台规则 + 中国法律双层
- **抖音电商平台规则**：商品信息真实/完整/一致；标题/主图/详情/SKU/价格/促销不误导；不虚构销量/评价/库存/好友购买/倒计时/资质/专利/检测报告；不做虚假公益、二次充值、炒退、私域诱导。
- **《广告法》**：真实合法、不得虚假或引人误解；性能/功能/成分/价格等准确清楚；禁“国家级/最高级/最佳”等绝对化用语；医疗/药品/器械/保健食品/酒类按广告内容准则；普通商品不涉疾病治疗。
- **《电子商务法》《消费者权益保护法》《反不正当竞争法》《价格法》**：商品信息真实全面、不虚构交易/评价、不虚假宣传、不明码标价欺诈。
- **《人工智能生成合成内容标识办法》（2025-09-01 施行）**：按显式/隐式标识要求；发布端/工具标识，提示词不伪造/删除。

#### 8B. 受管制类目
医疗/药品/器械、保健食品/特医食品、化妆品（特殊化妆品）、食品/酒类、金融/保险、教育培训、母婴/儿童等命中时，提示词写 `【特殊类目门禁】`，列出实际资质/批准文号待核验，不替代平台准入与广告审查。

#### 8C. 全类目商品规格与物理锁
- 抖音模板必须写 `【商品规格锁】`：商品标题/SKU/Product form factor/Presenter height/Listing 尺寸/件数/材质/颜色/配件/比例锚点/Scale Guard/Form Factor Lock；
- 与美区共用全类目通用锁：Listing 真实、形态因子、比例真值、数量/变体、2D 平面真实、透视真实、重力四锁；
- 美区 CHR/PPS、Orange Basket、TikTok Community Guidelines 不套给抖音。

#### 8D. 口播真人化与普通话/方言
- 默认标准普通话；用户点名方言时启用常用方言：川渝、东北、粤语、河南、上海吴语、闽南、客家、湘语、赣语等；冷门/未验证方言标注 `需真人后期配音 + 先跑小样`。
- 必须写 `【口播真人化锁】`；方言必须“方言口语写法 + 普通话对照”。
- 正向段禁：播音腔、朗诵腔、字正腔圆、念稿、广告腔、机械重复、逐字念稿、一字一顿。
- 单句建议 ≤18 字、硬上限 25 字；按 2.5–3 字/秒估时长；不强制每句塞语气词。
- 画面纯净：不生成假字幕/假价签/假倒计时；成人主导，儿童仅生活背景；交付写 `待终验：音频（台词/口音/环境音）`。

---

### 协议 9：重力锚定与深度层序锁（Gravity Anchor & Depth Order Lock）★★★ 全类目通用，根治灵异悬空

> **本协议适用于全部品类，优先级与美区合规并列。**
> 任何一帧画面里，产品都必须能被观众一眼看出「被什么托住」。看不出来 = 悬空 = 假片。

#### 9A. 重力支撑声明（Gravity Support Declaration）
每一段提示词必须在 L2 主体锁中明确写出产品的支撑方式，只能从下列 6 种中选一种（不允许模糊表述）：

```text
Support Lock: the product rests {on the solid oak tabletop | flush against the painted wall | firmly in the right hand | hung from a visible brass ceiling hook | magnetically clamped to the bare steel frame | standing upright on the carpet floor} with unmistakable physical contact at every frame.
```

#### 9B. 接触面证据锁（Contact Evidence Lock）
光写「放在桌上」不够，必须写出**可观察的接触证据**，否则模型会画成悬浮贴纸：

```text
Contact Evidence: a soft contact shadow pools exactly where the product meets {the wall / the table / the palm}, the surrounding surface stays continuous behind and beside it, and a faint occlusion seam runs along the touching edge. The product is never drawn as a translucent overlay.
```

#### 9C. 深度层序锁（Depth Layer Order Lock）
必须显式声明产品与人物、场景的前后关系，禁止产品切穿人体：

```text
Depth Order Lock: {the presenter stands clearly in front of the wall-mounted product, her body fully occluding the wall behind her} — the product plane never intersects or slices through the presenter's body, arms or hands. Zero translucent overlap, zero ghosted layers.
```

可选写法（按场景替换）：
- 墙贴类：`the presenter stands in front of the flat wall product, the wall stays physically behind her`
- 桌面类：`the product sits on the table between the presenter and the lens`
- 手持类：`the product is in the presenter's hand, the hand occludes the product edge correctly`

#### 9D. 尺度守恒锁（Scale Constancy Lock）
产品相对人物必须有由 Listing 尺寸换算出的固定基准，全片不得缩放；禁止随手写肩线/膝盖/桌面锚点：

```text
Scale Constancy: the product's apparent height stays fixed at the spec-derived anchor — {only if listing dimensions are known: derived truthful anchor; if unknown: neutral framing with no size reference object} — across the entire clip, with zero zoom drift and zero size jump between cuts.
```

#### 9E. 支撑方式白名单（Support Whitelist）
仅允许以下 6 种支撑，其余一律视为悬空：

| 支撑方式 | 适用品类 | 必须写出的证据 |
|---|---|---|
| 五指稳握 | 手持类（香水 / 工具 / 瓶罐 / 数码小件） | 手指接触压痕、指甲与产品分界、投影落在手背 |
| 台面静置 | 桌面类（家电 / 摆件 / 收纳） | 底部接触阴影、底部反光、周围台面连续 |
| 墙面平贴 | 墙贴类（毛毡树 / 墙贴 / 挂画 / 装饰片） | 四周墙面连续、边缘接触阴影、墙面纹理微透出、人物在树前方 |
| 钩钉悬挂 | 悬挂类（灯串 / 挂饰 / 晾衣架 / 吊饰） | 挂钩与基面连接可见、垂坠张力、轻微摆动而非平移漂移 |
| 金属磁吸 | 磁吸类（车载支架 / 检修灯 / 磁吸配件） | 磁铁与钢板贴合边缘、吸附处高光被遮挡 |
| 地面直立 | 落地类（气球树 / 落地灯 / 地毯 / 大件家具） | 底部与地面接触、地面接触阴影向外扩散、无悬空缝隙 |

**任何「无支撑物」的构图，包括：**
- 产品飘在墙面之前但没贴住
- 产品与人物身体半透明重叠
- 产品浮在半空、下方无投影
- 同一产品在画面里出现两份以上

→ **全部判为不可交付，必须重写。**

#### 9F. 墙面贴饰专用锁（Wall-Flush Decor Lock）
扁平墙贴类产品（毛毡树、墙贴、挂画、装饰片）最容易悬空，必须额外写死：

```text
Wall-Flush Lock: the flat felt tree is pressed perfectly flush against the painted interior wall, with the wall surface visibly continuous above, below and around every branch tier. A thin contact shadow traces the entire outer silhouette. The tree never floats in front of the wall plane, never appears semi-transparent, and never renders a second copy anywhere in the room. The presenter stands clearly in front of the tree at all times.
```

#### 9G. 数量与变体排他（Exact Quantity & Variant Exclusivity）· 墙面装饰场景加强
墙面装饰的模型先验里有「壁纸重复铺满」的倾向，必须额外封杀：

```text
Exactly the listed pack count of the single linked SKU exists in the room — for a single-unit listing: exactly one unit; for a multi-pack listing: exactly the listed count. No extra unit, no repeated wall pattern, no mirrored copy, no partial duplicate at the frame edge, no unlisted variant.
```

限制清单同步封杀：`floating product, hovering object, ghosted duplicate, second unit, repeated wall pattern, translucent overlay, product slicing through the body, product behind the presenter while overlapping her, size jump, scale drift, product suspended in mid-air`

---

### 协议 10：交付前五问验收（Five-Question Gravity Check）★★★ 任何类目通用

一条提示词交付前，必须能用提示词内容回答以下五问。任一问答不出，立即重写：

| # | 问题 | 对应协议 | 答不出的后果 |
|---|---|---|---|
| 1 | **它被什么托住？** 支撑物在画面里能看到吗？ | 9A / 9E | 产品灵异悬空 |
| 2 | **接触处在哪？** 有没有阴影或遮挡交界？ | 9B | 悬浮贴纸感 |
| 3 | **它和人物谁在前？** 会不会切过身体？ | 9C | 半透明穿模叠加 |
| 4 | **它多大？** 相对人物有固定基准吗？ | 9D | 产品忽大忽小 |
| 5 | **全片只有它一个吗？** | 9G | 产品自我复制 |

这五问不需要写进提示词正文，但**生成提示词时必须先在心里答一遍，答不出就补写对应段落**。

---

### 协议 11：Listing 尺寸真实性与透视锁（Listing Spec & Proportion Truth）★★★ 全类目通用，2026-12-20 最新

> **官方依据**：TikTok Shop 学习中心《AIGC 商品图片要求（美国）》明确禁止用构图、透视、标签或参照物让商品看起来明显大于/高于/厚于/小于标注尺寸；禁止将 2D 商品做成虚假 3D；要求 SKU/数量/材质/颜色/配件准确。完整换算表与自检见 `references/tiktok-us-size-fidelity-2026-12.md`。

#### 11A. Listing 规格读取（Listing Spec Intake）
美区生成前必须从挂车 Listing 读取并写入 `[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]`：
`listing_title` / `sku_variant` / `listed_dimensions` / `listed_pack_count` / `listed_material` / `listed_color` / `listed_accessories`。
缺失时不得编造数字，也不得使用人物/家具/门窗比例锚点；标注 `⚠ 待核对 Listing 尺寸`，改用中性无参照构图。

#### 11B. 比例真值换算（Spec-to-Scene Scale）
`画面产品高度 / 画面成人高度 = Listing 产品高度 / 成人真实身高`。只有换算后才允许写定性锚点（如 `top reaches around the presenter's chest`）；参照物必须真实、已知尺寸、与产品同一深度平面；禁止用小件放人旁显大、前景放大、儿童/宠物/不同尺寸家具制造虚假比例。

#### 11C. 透视与机位锁（Perspective Lock）
平视产品中段或成人平视，自然站立距离；禁止 `forced perspective / wide-angle distortion / fisheye / low-angle hero shot / foreground enlargement / close-up wide-angle / product appears larger or smaller / exaggerated scale`。全片 `Scale Constancy`，禁止推近变焦导致产品视觉放大。

#### 11D. SKU / 数量 / 套装锁（Quantity & Variant Lock）
只展示挂车 SKU 的颜色/型号/尺寸/图案/材质；件数严格等于 `listed_pack_count`；不得展示未列明配件、颜色、型号；不得展示不同尺寸样品（若必须展示样品，需明确标注且不包含 Listing 全部商品；本 Skill 默认不用）。

#### 11E. 2D 平面真实锁（2D Flatness Lock）
毛毡树、墙贴、贴纸、海报、印刷品、横幅、装饰画等平面商品必须保持扁平薄片；禁止凸起、浮雕、压纹、木纹立体、分层悬浮、旋转出厚度或假 3D 体积。

#### 11F. 画后像素比例复测（Pixel Ratio QA）
首帧/关键帧：`产品像素高度 / 同深度平面成人像素高度` 与 `Listing 产品高度 / 成人估算身高` 误差 **≤ ±10%**；同时核对长宽比、厚度/容量、SKU 颜色、套装件数、2D 是否被做成 3D、透视是否夸大。超差 → 重生成或调整机位。

#### 11G. 形态因子锁（Product Form Factor Lock）★2026-12-22
必须从 Listing 标题与主图提取 `Product form factor`：`2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit`。Listing 写 `flat / 2D / sticker / poster / wall art / print / decal / felt` 或主图是平面的，强制归为 `2D flat sheet` 或 `flat balloon`，**绝不能生成 `full standing`、`standing assembled`、`freestanding`、`3D standing`、`3D volumetric tree`**。`flat balloon` 必须写 `one single flat foil balloon layer; inflated thin flat film`；`DIY felt kit` 必须写 `flat wall-hanging felt sheet; keep the tree flat against the wall`。

#### 11H. 防超大构型锁（Anti-Oversize Guard）★2026-12-22
必须写 `Scale Guard: never present the product larger than listed dimensions; do not show a flat/2D listing as a full standing 3D assembled item; product height must not exceed listed height`。`Derived scale anchor` 的比值必须等于 `Listing 高度 ÷ Presenter height`（误差 ≤ ±15%）；画后复测增加形态因子核对：2D 商品出现站立/落地/立体体积感直接 FAIL，不管数字是否对。

---

### 协议 12：Muse Video 2.0 模型能力与多素材参考锁（2026-12-26 新增）

#### 12A. 模型路由
- 默认路由 `muse-video-2.0`；编辑 `muse-video-2.0-edit`；续写 `muse-video-2.0-extend`；旧版 `muse（按秒计费）`（10/20/30/40s、≤4 图、无视频/音频）或 `muse（按条计费）`（固定 10s、三类素材合计 ≤10）。
- Muse Video 2.0 标准单条 **1–60 秒整数（默认 5）**、固定 **720p**；支持文生视频、首帧图生视频、多素材参考；prompt **≤10000 字符**。

#### 12B. Generation Lock
必须写：
```text
[Muse Video 2.0 Generation Lock]
Model: Muse Video 2.0
API model: {muse-video-2.0 | muse-video-2.0-edit | muse-video-2.0-extend}
Mode: {Text-to-Video | First-Frame Image-to-Video | Multi-Reference | Video-Edit | Video-Extend}
Output resolution: 720p (fixed)
Duration: {N} seconds (standard 1–60; edit/extend 4–30)
Aspect ratio: {16:9 | 9:16 | 1:1 | 4:3 | 3:4 | 21:9}
Prompt limit: 10000 characters max
Reference manifest: Images {i} / Videos {v} / Audio {a} = total {t} / 30
```

#### 12C. 三模式
- **Text-to-Video**：无参考素材；文字写全产品/人物/场景/动作/镜头/光线；产品一致性弱于参考模式。
- **First-Frame Image-to-Video**：图片放 `images`，`@图片1` 固定为 exact first frame；写 `First-Frame Lock`，后续运动从首帧自然延续。
- **Multi-Reference**：图片 ≤20、视频 ≤5、音频 ≤5，合计 **≤30**；必须写 `[Reference Manifest — MUSE2]`；官方引用 `@图片1/@视频1/@音频1`；`@图片1` 产品身份第一基准，`@视频` 只参考运镜/动作/节奏/场景气质，`@音频` 只参考音色/节奏/配乐/环境声；不得用参考视频里的其他商品替换目标产品。
- **Video-Edit / Video-Extend**：原视频必须放 `videos[0]`；edit 的 duration 是成片秒数，extend 的 duration 是新增片段秒数（4–30，默认 4）。

#### 12D. 时长节拍
1–5s / 6–15s / 16–30s / 31–60s 按比例分配钩子、单一受控实证、生活化收束；标准 >60s 拆多条；时长变长不增加 Tier 3 高危连续拆装；旧版 `muse` 按各自离散/固定时长执行。
