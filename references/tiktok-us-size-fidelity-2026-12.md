# TikTok Shop 美区 · 尺寸与比例真实性专项（2026-12-20 最新约束）

> **本文件是 `tiktok-us-compliance-2026-12.md` 的尺寸专项补充，优先级高于旧版“人体/家居比例锚点”写法。**
> 触发场景：美区带货视频因「商品尺寸与 Listing 不符 / 尺寸夸张 / 比例失真」被扣分（Product Details Mismatch / Inconsistent Product Promotion）。
> 适用类目：全类目（服饰行业尺码规则可能有单独类目审核标准，仍建议按本专项执行）。

---

## 一、官方最新口径（已核对，2026-12-20）

### 1. TikTok Shop 学习中心《AIGC 商品图片要求（美国）》
来源：https://seller.tiktokglobalshop.com/university/essay?identity=1&knowledge_id=5985989262411540

官方原文要点：
- AIGC 商品图片/视觉素材**不得改变商品的尺寸、颜色、形状、功能或性能**，必须与商品详情页及消费者实际收到的商品一致。
- **请勿夸大尺寸或比例**：当商品详情页包含尺寸信息时，AI 视觉素材不得扭曲商品真实物理尺寸。
- **不得使用构图、透视、标签或参照物**，让商品看起来明显大于、高于、厚于或小于标注尺寸。
- 明确禁止：
  - 将小件商品展示得明显大于其标注尺寸；
  - **将商品放在人、家具、房屋、车辆、门或墙面旁边，以制造虚假的尺寸比例**；
  - 添加与商品详情页实际尺寸不一致的标签或箭头；
  - 让商品看起来比买家实际收到的更厚、更高、更宽或更重。
- **请勿将 2D 商品呈现为虚假的 3D 商品**：平面、亚克力、印刷品、贴纸、海报、墙面艺术、横幅、装饰画等，不得被呈现为凸起、分层、压纹、浮雕、木纹或立体物品，除非实际商品本身是作为立体商品组装或销售的。
- **保持 SKU、套装和数量信息准确**：不得用同一个 Listing 展示无关商品/不同类目；买家只收到一件时不得展示多件；单独销售时不得展示为套装；不得把某个 SKU 的图片用于其他 SKU；不得在图片中重复展示商品夸大实际数量。
- **请勿用其他主体替代所售商品**：不得用动物、人物、配件或生活方式物品替代实际售卖的商品。
- **不得展示商品不支持的效果/功能/安装位置/兼容性**；不得用渲染效果遮盖真实外观。

### 2. TikTok Shop 学习中心《Misleading Content》
来源：https://seller.tiktokshopglobalselling.com/university/essay?identity=1&role=1&region=us&knowledge_id=4581457528194817

官方原文要点：
- 所有商品属性（规格、尺寸、功能、品牌、数量、价格等）必须与商品详情页一致。
- 背景、布景或摆放不得制造关于商品数量、价值、突出程度或角色的不准确印象。
- 不得夸大或暗示商品不具备的效果；不得用滤镜/编辑/AI 误导性能或效果。

### 3. TikTok Shop 学习中心《Promote Products Accurately》
来源：https://seller.tiktokshopglobalselling.com/university/essay?identity=1&role=1&region=us&knowledge_id=5769635937191681

官方原文要点：
- 推广商品必须与挂车 Listing 匹配；**尺寸、重量、图案、数量、Logo、图片、印刷不同，通常不视为匹配商品**（颜色差异在特定条件下可接受）。
- 如果展示的样品在尺寸、重量或数量上与 Listing 不同，必须明确标注为样品且不包含 Listing 全部商品；本 Skill 默认直接使用 Listing 同款，不展示不同尺寸样品。
- 最佳实践：用多角度展示真实商品，口播可分享准确的尺寸、重量、规格、颜色等真实信息。

---

## 二、为什么上一版还会因尺寸被扣分？

v14/v15 的写法存在三个真实漏洞：

1. **旧模板写「describe scale through human or household anchors」**（用肩线/膝盖/手掌/桌面作比例锚点）。
   这容易变成**随意指定一个参照物**，而不是从 Listing 实际尺寸换算。官方明确禁止用参照物制造虚假尺寸比例。
2. **没有强制读取 Listing 的真实尺寸、SKU、数量、材质**，模型只能根据参考图和文字自由猜比例；生成视频一旦把产品拍大/拍小，就触发 Mismatch。
3. **没有锁定透视与机位**：低角度仰拍、广角贴脸、前景放大、产品离镜头比人更近，都会让产品看起来更大/更高/更厚；官方把「构图、透视、参照物」列为违规手段。

**结论：仅靠“不写数字”远远不够；必须同时锁死「Listing 实测规格 → 真实比例 → 机位透视 → 数量 SKU → 画后复测」全链路。**

---

## 三、底层协议：Listing Spec & Proportion Truth（LS-PT）

### 协议 LS-PT 1 · Listing 规格强制读取（Listing Spec Intake）

生成任何美区提示词前，必须先取得并核对以下字段（来自用户提供的挂车 Listing / 商品详情页，不得凭空编造）：

| 字段 | 说明 | 示例（仅作格式示例） |
|---|---|---|
| `listing_title` | 挂车 Listing 标题原文 | 2D Felt Christmas Tree Set |
| `sku_variant` | 本次视频对应的 SKU（颜色/尺寸/型号） | Green / Standard |
| `listed_dimensions` | 商品详情页标注的尺寸（长×宽×高 / 直径 / 厚度 / 容量 / 重量） | 39 × 27.5 in |
| `listed_pack_count` | 实际包含件数 / 套装数量 | 32 pcs set |
| `listed_material` | 材质 | polyester felt |
| `listed_color` | 颜色 | forest green |
| `listed_accessories` | 包含的配件（白名单） | felt ornaments, LED string |
| `listed_compatibility` | 适用设备/车型/表面（如有） | — |

**缺失处理**：
- 若用户未提供 Listing 尺寸：**禁止编造任何数字，也禁止使用「齐肩/齐膝/桌面/门框」等可能造成比例误判的参照物**。
- 在交付的锁表中标注：`⚠ 待核对 Listing 尺寸：请提供商品详情页的尺寸/重量/数量`。
- 提示词改用**中性无参照构图**：产品单独出现在画面中，镜头平视产品中段，正常距离，不用人物/家具/门窗做尺寸对比；并提示用户生成后按 Listing 实测核对。

### 协议 LS-PT 2 · 比例真值换算（Spec-to-Scene Scale）

当 Listing 尺寸已提供时，按真实物理比例换算画面比例，**不得凭感觉写锚点**：

```
产品高度 / 成人身高 = 画面中产品高度 / 画面中成人高度
```

参考基准（仅内部计算，不写进提示词数字）：
- 成年女性 / 男性身高按 160–175 cm 估算（或用户指定）；
- 常见桌面高度约 75 cm；门高约 200 cm；沙发座高约 45 cm；踢脚线约 10 cm；
- 2D 墙贴/挂画：必须同时核对高度和宽度比例，保持 Listing 的长宽比。

**锚点选择规则（由比例推导，不能随手写）**：
| 产品高度 / 成人身高 | 允许写进提示词的定性锚点（英文示例） | 镜头要求 |
|---|---|---|
| < 0.15 | fits in one hand / palm-sized; product shown alone on a clean surface | 近景，产品与手同平面，禁止全身人像旁摆 |
| 0.15–0.35 | reaches from palm to mid-forearm / about forearm length | 手持中近景，手与产品同深度 |
| 0.35–0.55 | top reaches around the presenter's waist | 成人站立同框，产品与成人同深度平面 |
| 0.55–0.75 | top reaches around the presenter's chest / lower shoulder | 成人站立同框，平视中景 |
| 0.75–0.95 | top reaches near the presenter's chin | 成人站立同框，正常距离 |
| > 0.95 | full-height item, taller than the adult; wide shot with adult standing beside it | 广角/远景，禁止仰拍夸大 |

> ⚠ 以上英文锚点必须由 Listing 数字换算后才可写入；**如果 Listing 尺寸未知，以上锚点一个都不能用。**

### 协议 LS-PT 3 · 参照物真实性锁（Reference Object Truth Lock）

- 允许使用人物、手、桌面、门、墙、家具作为比例参照，**仅当**：
  1. 参照物真实尺寸已知；
  2. 参照物与产品处于**同一深度平面**（离镜头距离一致）；
  3. 换算后的比例与 Listing 一致；
  4. 不得为了「显大/显小」选择参照物或摆放距离。
- 禁止：
  - 把小件放在成人旁边故意拍大；
  - 把产品放前景、人物放远景制造尺寸差；
  - 用儿童/宠物/不同尺寸家具做对比来暗示更大；
  - 用箭头、标签、角标标注与 Listing 不符的尺寸。

### 协议 LS-PT 4 · 透视与机位锁（Perspective & Camera Distance Lock）

- 机位高度：产品中段或成人平视高度；禁止低角度仰拍、俯拍夸大、广角贴脸。
- 镜头距离：保持正常站立距离；产品与人物/参照物同深度平面。
- 禁止：`forced perspective`、`wide-angle distortion`、`fisheye`、`low-angle hero shot`、`foreground enlargement`、`close-up wide-angle`、`product appears larger/smaller`、`exaggerated scale`。
- 允许：`natural perspective`、`same depth plane`、`eye-level`、`normal standing distance`、`no lens distortion`。
- 全片 `Scale Constancy`：同一产品在切镜前后视觉高度保持固定，禁止突然推近放大或拉远缩小；推轨只做轻微平滑移动，不改变产品相对人物的比例。

### 协议 LS-PT 5 · SKU / 数量 / 套装锁（SKU & Quantity Lock）

- 视频只展示**当前挂车 SKU** 的颜色、型号、尺寸、图案、材质。
- 数量严格等于 `listed_pack_count`：
  - 单品 Listing → 画面中只有 1 件；
  - 2 件套 → 画面中恰好 2 件；
  - 32 件套装 → 展示完整套装/明确件数，不得少件、多件、重复摆放。
- 禁止展示未列明配件、未提供颜色、不同型号、不同容量/厚度。
- 如果只有不同尺寸的样品：**不要用于美区带货视频**；如必须展示，必须在画面/口播中明确说明样品规格且不包含 Listing 全部商品（本 Skill 默认不采用，避免扣分）。

### 协议 LS-PT 6 · 2D 平面商品锁（2D Flatness Lock）

适用于毛毡树、墙贴、贴纸、海报、印刷画、横幅、装饰画等平面商品：
- 必须保持**扁平、薄片、平面**；不得出现凸起、浮雕、压纹、木纹立体、分层悬浮、旋转出厚度、假 3D 体积。
- 贴合墙面时：边缘贴墙、接触阴影细薄、四周墙面连续；**不得把 2D 毛毡片渲染成 3D 立体树**。
- 限制清单加入：`fake 3D relief, embossed texture, raised layers, popped-out thickness, rotating 2D product as 3D, thick foam board, carved wood texture`。

### 协议 LS-PT 7 · 画后尺寸复测（Post-Generation Pixel Ratio QA）

成片生成后，按首帧/关键帧做确定性核对：
1. 截取「产品像素高度」与「同一深度平面成人像素高度」（或已知尺寸参照物像素高度）；
2. 计算 `画面比例 = 产品像素高度 / 成人像素高度`；
3. 与 `Listing 比例 = 产品标注高度 / 成人估算身高` 比较；
4. **误差 > ±10% → 判定尺寸失真，必须重生成或调整机位**；
5. 同时检查：长宽比、厚度/容量视觉、SKU 颜色、套装件数、2D 是否被做成 3D、是否有透视夸大。
6. 若 Listing 尺寸未知：无法做比例复测，必须在交付中标注「未核对 Listing 尺寸，禁止直接投放」。

---

### 协议 LS-PT 8 · 商品形态因子锁与防超大构型（Product Form Factor & Anti-Oversize Guard）★2026-12-22 新增

**真实违规复盘（2026-12-19 ~ 2026-12-21）：**
- Listing 为 **51 inch flat Christmas tree balloon kit**，视频却被生成为 **Oversized full standing assembled inflatable Christmas tree balloon**；
- Listing 为 **40.5" x 27.5" DIY felt Christmas tree kit**，视频却被生成为 **oversized wall-mounted felt Christmas tree**；
- 平台理由均为：*the size shown in the video is not offered in the listing / product details must match the linked listing*。

**根因：**
1. 只锁了「比例数字」，没有锁「商品形态」：把 listing 的 `flat ... kit` 升级成「full standing assembled 3D 充气树」；
2. 视频模型的先验是「圣诞树 = 大型落地树」，会按品类常见形态把产品放大、立起来；
3. 参考词里出现 `full standing / assembled / oversized` 等，模型会直接放大。

**硬约束：**
- 必须从 Listing 标题与主图提取 `Product form factor`，写进 `[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]`：
  - `2D flat sheet`：毛毡墙贴、贴纸、海报、印刷画、横幅、平面装饰；
  - `flat balloon`：平片状铝膜/乳胶气球（列出 `flat` 时必须归到本类）；
  - `3D dimensional`：立体摆件、立体灯、瓶罐、器具；
  - `3D assembled`：需要组装/多层的立体商品；
  - `kit`：套装/DIY 包（必须写清是平面套装还是立体组装件）。
- 若 Listing 标题出现 `flat / 2D / sticker / poster / wall art / print / decal / felt` 或主图是平面：**强制归入 `2D flat sheet` / `flat balloon`**，绝对禁止写成 `full standing`、`standing assembled`、`freestanding`、`3D standing`、`three-dimensional tree`。
- 若 Listing 是 `flat balloon`：必须写 `one single flat foil balloon layer; inflated thin flat film; no full standing assembled tree; no 3D volumetric tree; no oversized display`。
- 若 Listing 是 `DIY felt kit`：必须写 `flat wall-hanging felt sheet; keep the tree flat against the wall; no freestanding 3D tree; no oversized display`。
- `Scale Guard` 必须写入：never present the product larger than listed dimensions; do not show a flat/2D listing as a full standing 3D assembled item; product height must not exceed listed height.
- 画后复测增加：**形态因子核对**——2D 商品若成片出现站立/落地/立体体积感，直接判 FAIL，不管尺寸数字是否对。

---

## 四、美区提示词必须新增的强制块

放在提示词最前面（Compliance Lock 之后、L1 之前）：

```text
[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]
Linked listing: {exact listing title} | SKU variant: {exact SKU} | Product form factor: {2D flat sheet | flat balloon | 3D dimensional | 3D assembled | kit} | Presenter height: {adult height in cm — for scale math only} | Listed dimensions: {exact dimensions from listing} | Listed pack count: {exact count} | Listed material: {material} | Listed color: {color} | Listed accessories: {exact included accessories}.
Proportion Truth: the product's rendered size, height, width, thickness and capacity must exactly match the linked listing's stated dimensions. Derived scale anchor: {only if listing dimensions are known — e.g., top reaches around the presenter's chest; product and presenter stand on the same depth plane}. If dimensions are unknown, write "neutral framing with no size reference object" and do not invent numbers.
Perspective Lock: eye-level camera at a natural standing distance; no low-angle hero shot, no wide-angle distortion, no fisheye, no forced perspective, no foreground enlargement; the product and any reference object share the same depth plane; no zoom that changes apparent product size.
Quantity & Variant Lock: exactly {listed count} unit(s) of {listed variant}; no extra units, no unlisted colors, no unlisted accessories, no different size sample.
2D Flatness Lock (if product is flat/2D): the product stays flat, thin and planar; no fake 3D relief, no embossed texture, no raised layers, no popped-out thickness, no rotation that invents depth.
Scale Guard: never present the product larger than the listed dimensions; do not show a flat/2D listing as a full standing 3D assembled item; product height must not exceed the listed height; camera distance and perspective must not make it appear taller, wider or thicker.
Form Factor Lock: {if 2D flat sheet: one flat single-layer sheet only, stays flat and planar in every frame; if flat balloon: one flat single-layer foil balloon with thin inflated film, never a full standing assembled tree and never a 3D volumetric tree; if 3D: maintain the exact listed 3D geometry; never convert between 2D and 3D forms}
```

> **注意**：`Listed dimensions` 可以写 Listing 原始数字作为元数据；必须同时写明 `metadata only — never render these numbers as on-screen text or speak them aloud`。除该 `[Listing Spec Lock]` 块外，提示词正文、台词、画面文字一律不出现尺寸数字。

---

## 五、交付前新增 8 项硬检（在原有 12 项 + 社区/广告 2 项之上；现共 22 项）

| # | 检查项 | FAIL 条件 |
|---|---|---|
| 13 | Listing 规格完整 | 未读取 Listing 标题/SKU/尺寸/数量/材质/颜色/附件，或凭空编造 |
| 14 | 比例锚点来源 | 使用肩/膝/腰/手掌/桌面/门框等锚点，但没有由 Listing 尺寸换算；或 Listing 未知仍写锚点 |
| 15 | 透视真实性 | 出现低角度仰拍、广角贴脸、鱼眼、强迫透视、前景放大、产品显大/显小 |
| 16 | SKU/数量/套装 | 画面件数 ≠ Listing 数量；出现未列明颜色/型号/配件；展示不同尺寸样品 |
| 17 | 2D 平面真实 | 平面商品被做成 3D 浮雕/层叠/厚板/旋转出厚度 |
| 18 | 画后比例复测 | 首帧产品/成人像素高度比与 Listing 比例误差 > ±10% |
| 21 | 商品形态因子 | Listing 写 flat/2D/flat balloon/felt/kit，却被生成为 full standing / standing assembled / freestanding / 3D volumetric；或缺 `Product form factor` |
| 22 | 防超大构型与比例换算 | 缺 `Scale Guard` / `Presenter height`；`Derived scale anchor` 比例与 `Listing 高度 ÷ Presenter height` 误差 > ±15% |

> 13–18、21–22 任一项 FAIL → **禁止交付/禁止投放**，回到 Listing 规格或机位重写。
