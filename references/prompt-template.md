# 5L 提示词装配结构 · 交付闸门（v19.0 · Muse Video 2.0 + 美区 2026-12 合规 + 尺寸真实性内置）

> 本文件是提示词装配车间。所有电商视频提示词按 **L1→L5 五层** 自上而下装配，每层只解决一类问题，层与层之间不重叠。
> 正向段只写「会发生什么」，禁止项全部集中在 L5，避免语义打架。
>
> **美区（TikTok Shop US）额外强制**：头部必须带 `[TikTok Shop US Compliance Lock — December 2026 · Size Fidelity Edition]` 与 `[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]` 块，尾部必须带 Listing + Clean Footage + Anatomical Integrity 三段声明。
> 完整合规细则见 `references/tiktok-us-compliance-2026-12.md`；尺寸比例专项见 `references/tiktok-us-size-fidelity-2026-12.md`。
> **Muse Video 2.0 额外强制**：头部必须带 `[Muse Video 2.0 Generation Lock]`，写明 Mode / Output resolution: 720P (fixed) / Duration: 1–60s / Reference manifest（图片+视频+音频合计 ≤30）；多素材参考必须带 `[Reference Manifest — MUSE2]`；首帧模式必须写 `First-Frame Lock`。详见 `references/muse-video-2.md`。

---

## 零、Muse Video 2.0 模型装配（2026-12-26 新增）

### 0.1 模型与输出锁

```text
[Muse Video 2.0 Generation Lock]
Model: Muse Video 2.0
Mode: {Text-to-Video | First-Frame Image-to-Video | Multi-Reference}
Output resolution: 720P (fixed)
Duration: {N} seconds (1–60 seconds)
Aspect ratio: {9:16 | 16:9 | 1:1}
Reference manifest: Images {i} / Videos {v} / Audio {a} = total {t} / 30
```

### 0.2 三种模式

| 模式 | 必写内容 | 边界 |
|---|---|---|
| **Text-to-Video** | `Reference manifest: Images 0 / Videos 0 / Audio 0 = total 0 / 30`；文字写全产品/人物/场景/动作/镜头/光线 | 无参考素材；产品一致性弱于参考模式 |
| **First-Frame Image-to-Video** | `@Image1` 固定为 exact first frame；写 `First-Frame Lock` | 后续运动从第一帧自然延续；禁止重设首帧产品/人物/背景 |
| **Multi-Reference** | `[Reference Manifest — MUSE2]`；逐项声明 `@Image/@Video/@Audio` 角色；总数 ≤30 | `@Image1` 产品身份第一基准；`@Video` 只参考运镜/节奏；`@Audio` 只参考音色/节奏/配乐 |

### 0.3 时长节拍（1–60 秒）

| 时长 | 结构 |
|---|---|
| 1–5s | 0–20% 钩子 / 20–75% 单一受控实证 / 75–100% 自然收束 |
| 6–15s | 0–20% 钩子 / 20–70% 单一受控实证 / 70–100% 生活化收束（10s 模板归此档） |
| 16–30s | 0–3s 钩子 / 3–20s 2–3 个受控微动作 / 20–30s 生活化收束 |
| 31–60s | 0–3s 钩子 / 3–15s 场景与产品 / 15–45s 多个受控实证节拍 / 45–60s 收束；每 5–8s 只做一个主要动作 |

> >60s 必须拆成多条（每条 ≤60s）；Muse Video 1.0 仍按旧版约 10 秒拆段。

---

## 一、5L 五层结构总览（v19.0）

| 层 | 名称 | 解决什么 | 缺了会怎样（真实翻车现象） |
|---|---|---|---|
| **L1** | 帧基 Frame Base | 画幅、时长、iPhone 原生色彩基底 | 画幅错、色调假、时长被压缩、AI 过度锐化 |
| **L2** | 主体锁 Subject Lock | **产品 5 大物理不变量 + 3D 装配密度 + 反通用先验 + 跨切镜守恒 + 人物绝对身份证 + 成人主导锁 + Listing 尺寸真实性/透视锁（美区）** | 换品类立刻变异、切镜头变型号、儿童独角戏被 -30 分、尺寸不符被 -8 分 |
| **L3** | 场域 Set Field | 目标市场真实环境、冷暖光源、4–6 件静止杂物 | 背景被 AI 清空、光位虚假悬浮、像空旷影棚 |
| **L4** | 演进 Beat Flow | 10s 模板：0–3 秒黄金钩子 + 3–7 秒单一实证 + 7–10 秒生活化收束；Muse2 1–60s 按总时长比例分配节拍 + 成人音色口播 | 动作僵硬穿模、第三只手、口播对不上、儿童配音违规、节拍挤在 10 秒 |
| **L5** | 闸门 Gate | 限制清单 + 负向先验封杀 + **美区三段合规声明（Listing / Clean Footage / Anatomical）** | 平台 Mismatch 扣 8 分、夸大尺寸词扣 8 分、遮挡小黄车限流、广告法极限词封号 |

---

## 二、中文装配模板（抖音电商 / 中文提示词直用）

```text
【L1 帧基】9:16 竖屏，约 10 秒。Apple iPhone 17 Pro Max 主摄原生直出，bt709 手机色彩，深景深全画面清晰，保留自然自动曝光：窗外日光轻微过曝、室内暗部带细微传感器颗粒，单手举机有轻微呼吸晃动与手腕移动时的动态微糊。

【L2 主体锁 · 产品】全片全程仅此一件物理实体。
物理不变量：{材质与表面透光性}、{3D本体几何形状与轮廓}、{颜色分区与边界}、{附属部件白名单}、{相对参照占比（必须由商品详情页真实尺寸换算，严禁随手写人体/家具锚点；Listing 未知则用中性无参照构图）}。
3D 装配与几何锁：{若为组装/多层产品：层叠紧密咬合零垂直缝隙，完全包裹隐藏内部支撑，保持实心饱满轮廓}。
反通用先验定义：它是一件 {具体形态定义}，绝非 {该品类最容易误判的通用替代形态}。
跨切镜单实例守恒：全片所有镜头与角度推拉中，始终为同一台物理实体，绝不更换型号、绝不改变安装形态。{产品自带标签/标识} 全程正面朝向镜头、正立静止可读。

【重力锚定与接触锁】支撑方式：产品 {平稳放在实木台面上 / 紧贴墙面 / 稳握在右手 / 挂在可见金属钩上 / 吸附在裸露钢板 / 直立在客厅地毯上}，每一帧都能看见明确的物理接触。
接触证据：产品与{墙面/台面/手掌}接触处有一圈柔和接触阴影，接触面四周的环境保持连续不断，贴合边缘有一条细微的遮挡交界。产品绝不被画成半透明叠加图层。
深度层序：人物明确站在产品前方，产品平面绝不切过人物身体、手臂或手掌，绝无半透明重叠。
尺度恒定：产品相对人物的视觉高度保持固定——{由商品详情页尺寸换算出的固定比例锚点；Listing 未知时写中性无参照构图}，全片不缩放、不突变。

【L2 主体锁 · 人物】{25–45 岁中国本土成年人}、{发型 + 固定发饰}、{固定耳饰}、{上衣与裤装材质颜色}、{穿戴配饰}，以上跨场景全程保持原位。神态只做自然松弛的日常微表情（自然眨眼与说话微动作，严禁夸张大笑或瞪眼），保留真实毛孔与零碎细发。全程由成年人主导讲解与操作，儿童如有出现仅作生活场景自然背景。

【L3 场域】{真实中国家庭/私家车场景}，{主光源 + 辅光源及其冷暖关系}，周围有 {4–6 件静止日常杂物}，全程不动。

【L4 演进】
  0–3 秒（黄金钩子）：动作已在进行中——{具体的持握、操作或困境反差动作}。从 0.0 秒起有真实环境底噪，人物自然开口说第一句大白话（≤10 字）："{开场白}"
  3–7 秒（单一实证）：只做一个克制的受控验证动作（Tier 2 动作）——{单一物理动作}。自然接下一句："{大白话卖点感受}"
  7–10 秒（生活化收束）：{顺手放下或自然收尾动作}，在动作中间自然结束，不做摆拍或推销手势。

【L5 闸门】
一致性声明：产品比例、颜色、结构、材质严格对应后台商品详情页。
限制清单：不要第三只手、不要多余手指、不要手指遮挡或穿过产品、不要改变产品颜色或结构、不要产品文字乱码、不要夸张表情或磨皮脸、不要单反虚化、不要自动生成字幕或价签、不要出现任何数字尺寸或价格，【针对该品类的通用反向封杀词】。
```

---

## 三、英文装配模板（TikTok Shop 美区直用 · 2026-12 尺寸真实性版）

> **这份模板已内置五大防火墙 + Listing Spec Lock，可直接套用。**
> 五处不可删：头部 Compliance Lock、`[Community & Ad Integrity Lock]`、`[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]`、L2 的 Adult Presenter Lock、尾部三段声明。
> **先做 Listing 规格核对**：见下方「四、Listing Spec Intake」；Listing 尺寸未知时不得编造数字，也不得使用人物/家具比例锚点。

```text
[TikTok Shop US Compliance Lock — December 2026 · Size Fidelity Edition]
Adult presenter only: a 25-42 year old American creator leads every demonstration and delivers all spoken dialogue in a warm natural American adult voice. If a child appears at all, the child stays in the soft-focus background, never addressing the lens, never speaking, occupying well under twenty percent of frame time.
Single-product fidelity: only the linked listing product appears in frame, in the exact listed variant and quantity. This product's proportions, colors, closures, material and included accessories strictly reflect the linked TikTok Shop listing.
True-to-listing sizing only: all scale and proportion must be derived from the linked listing's actual dimensions. Never use composition, perspective, labels or reference objects to make the product look larger, taller, thicker, smaller or lighter than listed.

[Community & Ad Integrity Lock — December 2026]
All content complies with TikTok Community Guidelines and TikTok Advertising Policies. No deceptive, misleading or false claims; no fake before-and-after results; no guaranteed or permanent outcomes; no unrealistic performance; no fabricated reviews, endorsements or scarcity; no harmful, violent, hateful, sexually explicit or exploitative content; no misuse of minors; no unauthorized trademarks, celebrity likeness or private information.
All claims are limited to firsthand sensory experience grounded in the product's actual functions and the linked listing. No AI-filtered or composited fake results. Content is disclosed as AI-generated where applicable.

[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]
Linked listing: {exact listing title} | SKU variant: {exact SKU/color/size/model} | Product form factor: {2D flat sheet | flat balloon | 3D dimensional | 3D assembled | kit — classify from listing title and main image; never upgrade a flat/2D listing to a full standing 3D item} | Presenter height: {adult height in cm — for scale math only, never spoken or rendered} | Listed dimensions: {exact dimensions from listing — metadata only, never render as on-screen text or speak aloud} | Listed pack count: {exact count} | Listed material: {material} | Listed color: {color} | Listed accessories: {exact included accessories}.
Proportion Truth: the product's rendered size, height, width, thickness and capacity must exactly match the linked listing's stated dimensions. Derived scale anchor: {only if listing dimensions are known — spec-derived truthful anchor, e.g. top reaches around the presenter's chest; product and presenter share the same depth plane}. If listing dimensions are unknown, write "neutral framing with no size reference object" and do not invent numbers.
Perspective Lock: eye-level camera at a natural standing distance; no low-angle hero shot, no wide-angle distortion, no fisheye, no forced perspective, no foreground enlargement; product and any reference object share the same depth plane; no zoom that changes apparent product size.
Quantity & Variant Lock: exactly {listed count} unit(s) of {listed variant}; no extra units, no unlisted colors, no unlisted accessories, no different size sample.
2D Flatness Lock (if product is flat/2D): the product stays flat, thin and planar; no fake 3D relief, no embossed texture, no raised layers, no popped-out thickness, no rotation that invents depth.
Scale Guard: never present the product larger than the listed dimensions; do not show a flat/2D listing as a full standing 3D assembled item; product height must not exceed the listed height; camera distance and perspective must not make it appear taller, wider or thicker.
Form Factor Lock: {if 2D flat sheet: one flat single-layer sheet only, stays flat and planar in every frame; if flat balloon: one flat single-layer foil balloon with thin inflated film, never a full standing assembled tree and never a 3D volumetric tree; if 3D: maintain the exact listed 3D geometry; never convert between 2D and 3D forms}

[L1 Frame Base] Vertical 9:16, ~10s. Shot handheld on an Apple iPhone 17 Pro Max main wide camera, native bt709 color profile, deep focus with natural phone auto-exposure (bright window light clips slightly, indoor shadows carry faint sensor grain), subtle single-arm drift and slight motion softness on wrist movement. Realistic skin pores with faint natural forehead sheen from body heat, real sheen-free matte texture. Natural perspective at a normal standing distance, no lens distortion.

[L2 Subject Lock · Product & View Lock] Exactly the listed quantity of the single linked SKU throughout all cuts.
View Lock (V-Hero 45-Degree Master Angle): the camera holds an eye-level 45-degree three-quarter angle at normal standing distance, showing the full product from base to top with no axial distortion and no low-angle exaggeration.
Physical invariants: {material & surface finish}, {3D geometry & silhouette / for 2D items: flat thin planar die-cut shape}, {color zoning & boundaries}, {component whitelist}, {spec-derived scale anchor; ZERO numbers outside the Listing Spec Lock block}.
3D Assembly & Silhouette Lock: {for multi-part/tiered 3D items only: cascading shingles tightly overlap with ZERO vertical gaps, completely concealing any inner frame, forming a solid dense volume; for 2D flat items: keep the product flat and planar — no fake 3D relief, no embossed texture, no raised layers, no popped-out thickness}.
Anti-Category-Prior Definition: It is a {specific physical definition}, definitely not a {common generic category look-alike}.
Cross-Cut Permanence: Across all cuts, pans and angle shifts it remains the exact same physical unit in the exact same variant and quantity, never substituted, never enlarged or shrunk. {Product label} faces the lens upright and legible.

[L2 Subject Lock · Gravity & Contact] Support Lock: the product rests {flush against the painted wall | on the solid tabletop | firmly in the right hand | hung from a visible brass hook | magnetically clamped to the bare steel frame | standing upright on the carpet}, with unmistakable physical contact at every frame.
Contact Evidence: a soft contact shadow pools exactly where the product meets the surface, the surrounding surface stays continuous behind and beside it, and a faint occlusion seam runs along the touching edge. The product is never drawn as a floating overlay.
Depth Order Lock: the presenter stands clearly in front of the product, and the product plane never intersects or slices through her body, arms or hands. Zero translucent overlap, zero ghosted layers.
Scale Constancy: the product's apparent height stays fixed at the spec-derived anchor — {only if listing dimensions are known: derived anchor; if unknown: neutral framing with no size reference object} — across the entire clip, with zero zoom drift and zero size jump between cuts.

[L2 Subject Lock · Person & Adult Presenter Lock] A 25-42 year old American creator: {hair with fixed clip/band}, {fixed earrings}, {top and bottom with fabric texture}, {worn accessories}, all holding position across all scenes. Calm conversational micro-expressions only, natural blinking, real pores and fine flyaway hair. This adult leads every demonstration and speaks all lines aloud.

[L3 Set Field] {Authentic US home / car / patio / garage setting}, {key light plus fill light and their color temperature relationship}, plus {4–6 static everyday props} that stay still the whole clip. Reference objects, if any, are real, unbranded, and placed on the same depth plane as the product; they are never used to exaggerate product size.

[L4 Beat Flow · Adult Spoken Delivery]
  0–3s (0.0s Audio-Onset Hook): Action already underway — {specific hold or interaction}. Continuous low room tone from 0.0s. [Voiceover]: warm natural American adult female voice, conversational, no salesy shouting. "Numeric-free hook line, max 12 words."
  3–7s (Single Controlled Proof): One restrained verification action only — {single action}. Continues smoothly with a first-person sensory claim: "{personal experience line, max 14 words}"
  7–10s (Slice-of-Life Landing): {casual put-down gesture} and the clip ends mid-gesture, with no posed smile and no call to action.

[L5 Gate]
Listing Compliance Note: Proportions, colors, closures, components, materials, variant and quantity strictly reflect the linked TikTok Shop listing. Rendered size must match the listing's stated dimensions; no composition, perspective, label or reference-object trick exaggerates or shrinks the product.
Clean Footage: entirely free of on-screen text, subtitles, discount stickers, floating price badges and watermarks. The lower-right corner is kept completely clear and unobstructed for the TikTok Shop orange basket.
Anatomical Integrity: exactly two natural human hands, one left and one right, five fingers each, zero extra limbs, zero anatomical distortion.
Restrictions: solo minor presenting, child voiceover, child endorsing the product, oversized, extra-large, giant, huge, massive, jumbo, life-size, full-size, king-size, xl, xxl, 100%, unbreakable, indestructible, cures, guaranteed, forever, cheapest, factory bankrupt, on-screen text, subtitles, price stickers, countdown bubbles, lower-right corner obstruction, Tesla, Ford, Toyota, BMW, Mercedes, Apple logo, Samsung logo, glossy plastic skin, waxy forehead sheen, third hand, extra fingers, product morphing, different product category, numeric size labels, specific prices, forced perspective, wide-angle distortion, fisheye, low-angle hero shot, foreground enlargement, close-up wide-angle, product appears larger than listing, product appears smaller than listing, extra units beyond listed pack count, unlisted variant, unlisted accessories, fake 3D relief, embossed texture, raised layers, popped-out thickness, rotating 2D product as 3D, misleading claims, false before-and-after comparison, fake results, guaranteed results, permanent results, no side effects, instant results, works for everyone, fake reviews, fake endorsements, fake scarcity, fake countdown, harmful content, violent content, hateful content, sexually explicit content, exploitation of minors, unauthorized celebrity likeness, private information, {specific generic category exclusions}.
```

---

## 四、Listing Spec Intake（美区生成前必须先做）

> 目的：防止「随意写肩线/膝盖/桌面」造成尺寸不符扣分。完整官方依据与换算表见 `references/tiktok-us-size-fidelity-2026-12.md`。

### 1. 必填字段（来自用户挂车 Listing，不得编造）

| 字段 | 必填 | 说明 |
|---|---|---|
| `listing_title` | ✅ | 挂车 Listing 标题 |
| `sku_variant` | ✅ | 本次视频对应的颜色/尺寸/型号 |
| `listed_dimensions` | ✅（或标注未知） | 商品详情页标注的长×宽×高 / 直径 / 厚度 / 容量 / 重量 |
| `listed_pack_count` | ✅ | 实际件数 / 套装数量 |
| `listed_material` | ✅ | 材质 |
| `listed_color` | ✅ | 颜色 |
| `listed_accessories` | ✅ | 实际包含的配件白名单 |

### 2. 比例换算公式

```text
画面产品高度 / 画面成人高度 = Listing 产品高度 / 成人真实身高
```

- 成人身高默认按 160–175 cm 估算（用户指定优先）。
- 只有换算后才能写定性锚点（如 `top reaches around the presenter's chest`）。
- **Listing 尺寸未知 → 不写任何人物/家具比例锚点，不用数字；写 `neutral framing with no size reference object`，并在交付中标 `⚠ 待核对 Listing 尺寸`。**

### 3. 换算示例

| Listing 实际高度 | 成人身高估算 | 比例 | 允许写的定性锚点 |
|---|---|---|---|
| 约 100 cm 墙贴树 | 165 cm | 0.61 | `top reaches around the presenter's chest / lower shoulder` |
| 约 130 cm 气球树 | 170 cm | 0.76 | `top reaches near the presenter's chin` |
| 约 52 cm 工作灯 | 170 cm | 0.31 | `about forearm length, held in one hand` |
| 小于 25 cm 小件 | 170 cm | <0.15 | `palm-sized, shown alone on a clean surface` |

> ⚠ 以上仅为换算示例；**实际必须以用户 Listing 的精确数值重新计算**。严禁直接把示例数字复制进提示词正文（只能放进 `[Listing Spec Lock]` 元数据块，且不得朗读/渲染成画面文字）。

---

## 五、美区母婴 / 玩具 / 童装专用模板（白名单合规模板）

> 品类为 **Baby Products / Toys & Hobbies / Kids' Fashion** 时专用。这是唯一被官方认可的「儿童可出现在画面」结构。

```text
[TikTok Shop US Compliance Lock — December 2026 · Kids Category Whitelist Structure · Size Fidelity Edition]
Adult-led only: the parent-presenter runs the whole video. The child is a passive background presence, never the presenter.
True-to-listing sizing only: all scale and proportion must be derived from the linked listing's actual dimensions. Never use composition, perspective, labels or reference objects to make the product look larger, taller, thicker, smaller or lighter than listed.
[Community & Ad Integrity Lock — December 2026]
All content complies with TikTok Community Guidelines and TikTok Advertising Policies. No deceptive, misleading or false claims; no fake before-and-after results; no guaranteed or permanent outcomes; no unrealistic performance; no fabricated reviews, endorsements or scarcity; no harmful, violent, hateful, sexually explicit or exploitative content; no misuse of minors; no unauthorized trademarks, celebrity likeness or private information.
All claims are limited to firsthand sensory experience grounded in the product's actual functions and the linked listing. No AI-filtered or composited fake results. Content is disclosed as AI-generated where applicable.
[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]
Linked listing: {exact listing title} | SKU variant: {exact SKU} | Product form factor: {2D flat sheet | flat balloon | 3D dimensional | 3D assembled | kit — classify from listing title and main image; never upgrade a flat/2D listing to a full standing 3D item} | Presenter height: {adult height in cm — for scale math only} | Listed dimensions: {exact dimensions from listing — metadata only, never render as on-screen text or speak aloud} | Listed pack count: {exact count} | Listed material: {material} | Listed color: {color} | Listed accessories: {exact included accessories}.
Proportion Truth: rendered size must match the listing dimensions. Derived scale anchor: {only if listing dimensions are known — spec-derived truthful anchor; if unknown write "neutral framing with no size reference object"}.
Perspective Lock: eye-level camera at a natural standing distance; no low-angle hero shot, no wide-angle distortion, no fisheye, no forced perspective, no foreground enlargement; product and reference share the same depth plane.
Quantity & Variant Lock: exactly {listed count} unit(s) of {listed variant}; no extra units, no unlisted colors, no unlisted accessories, no different size sample.
2D Flatness Lock (if product is flat/2D): the product stays flat, thin and planar; no fake 3D relief, no embossed texture, no raised layers, no popped-out thickness, no rotation that invents depth.
Scale Guard: never present the product larger than the listed dimensions; do not show a flat/2D listing as a full standing 3D assembled item; product height must not exceed the listed height; camera distance and perspective must not make it appear taller, wider or thicker.
Form Factor Lock: {if 2D flat sheet: one flat single-layer sheet only, stays flat and planar in every frame; if flat balloon: one flat single-layer foil balloon with thin inflated film, never a full standing assembled tree and never a 3D volumetric tree; if 3D: maintain the exact listed 3D geometry; never convert between 2D and 3D forms}

[L1 Frame Base] Vertical 9:16, ~10s. iPhone 17 Pro Max native bt709, deep focus, natural indoor daylight, faint sensor grain, subtle handheld drift.

[L2 Subject Lock · Product] Exactly {listed count} unit(s): {product invariants}, {spec-derived scale anchor; ZERO numbers outside the Listing Spec Lock block}.

[L2 Subject Lock · Adult Presenter] A 28-38 year old American mother, {hair}, {top with fabric texture}, standing in the foreground holding the product, speaking directly to camera in a warm natural American adult voice. All narration, voiceover and on-camera explanation is performed by this adult.

[L2 Subject Lock · Child Background Constraint] A young child plays quietly in the soft-focus background: never looking at the lens, never speaking, never holding the product up for camera, never presented as endorsing anything, occupying well under twenty percent of frame time.

[L3 Set Field] {US living room with rug and window light}, four to six static household props.

[L4 Beat Flow]
  0–3s: The mother is already holding the product up at chest height, speaking: "I finally found one that survives a real toddler afternoon."
  3–7s: She turns the product slowly to show the seam and texture while the child plays blurred behind her.
  7–10s: She sets it down on the rug and the clip ends mid-motion.

[L5 Gate]
Listing Compliance Note: Proportions, colors, closures, components, materials, variant and quantity strictly reflect the linked TikTok Shop listing. Rendered size must match the listing's stated dimensions; no composition, perspective, label or reference-object trick exaggerates or shrinks the product.
Clean Footage: no on-screen text, no subtitles, no price stickers. Lower-right corner kept completely clear for the TikTok Shop orange basket.
Anatomical Integrity: exactly two natural human hands on the adult, one left and one right.
Child Safety Clause: the child never endorses, never demonstrates, never speaks, and never occupies the frame alone.
Restrictions: solo minor, child voiceover, child presenting the product, child as primary subject, oversized, extra-large, giant, huge, massive, jumbo, life-size, full-size, king-size, xl, xxl, 100%, unbreakable, guaranteed, on-screen text, price stickers, third hand, brand logos, forced perspective, wide-angle distortion, fisheye, low-angle hero shot, foreground enlargement, close-up wide-angle, product appears larger than listing, product appears smaller than listing, extra units beyond listed pack count, unlisted variant, unlisted accessories, fake 3D relief, embossed texture, raised layers, popped-out thickness, rotating 2D product as 3D, misleading claims, false before-and-after comparison, fake results, guaranteed results, permanent results, no side effects, instant results, works for everyone, fake reviews, fake endorsements, fake scarcity, fake countdown, harmful content, violent content, hateful content, sexually explicit content, exploitation of minors, unauthorized celebrity likeness, private information.
```

---

## 六、交付闸门总表

### A 组 · 帧基（L1）
1. 首行有画幅（9:16）+ 时长（~10s）
2. 写明 iPhone 17 Pro Max（或 16 Pro）原生直出与 bt709
3. 写明深景深与自然自动曝光特征
4. 写明手持轻微晃动与动态微糊
5. 零出现 cinematic / bokeh / 8k / 电影感

### B 组 · 产品锁（L2）
6. 五项物理不变量全部写全（材质/几何/颜色/白名单/相对占比）
7. 反通用先验排除锁：显式排除该品类最容易误判的 2–3 种通用形态
8. 3D 装配与密集度锁：组装/多层产品锁死层叠无缝隙与实心饱满轮廓
9. 跨切镜单实例守恒锁：切镜头时写死为同一台物理实体
10. 产品自带标识写清朝向，或明确排除主图促销大字
11. 产品大小由 Listing 实际尺寸换算出的比例锚点（不得随手用人体/家居锚点；Listing 未知则中性无参照构图），除 `[Listing Spec Lock]` 元数据块外无任何数字尺寸

### C 组 · 人物锁（L2）
12. 发饰、耳饰、衣着、穿戴物逐项点名并声明不动
13. 跨场景剧情中人物衣着材质颜色保持一致
14. 神态限定为自然微表情，禁夸张表情
15. 保留真实毛孔与零碎细发
16. **（美区）成人主导者声明：25–42 岁成年人主导全部演示与台词**

### D 组 · 场域（L3）
17. 场景对应目标市场（美区美式 / 抖音中式）
18. 写明主辅光源与冷暖关系
19. 列出 4–6 件静止杂物并声明全程不动

### E 组 · 演进（L4）
20. 0–3 秒动作已在进行中（H1–H5 钩子）
21. 每段最多一个主要动作（Tier 2 动作）
22. 手部接触点 ≤2，单手操作小件
23. 台词词数合规（英文 ≤25 词 / 中文 ≤35 字），单句短促
24. 结尾在动作中间自然结束
25. **（美区）台词标注 [Voiceover] 成人自然音色**

### F 组 · 重力锚定（L2 重力块，全类目必过）
G1. 有 `Support Lock:` 明确写出 6 种支撑方式之一
G2. 有 `Contact Evidence:` 接触阴影与连续表面声明
G3. 有 `Depth Order Lock:` 人物在前、产品不切过身体
G4. 有 `Scale Constancy:` 由 Listing 尺寸换算的固定比例、不缩放
G5. 有数量排他：精确等于 Listing 件数（单品仅一件；套装按 Listing 件数，不得多/少/重复）
G6. 正向段无 floating / hovering / mid-air / translucent overlay 等悬空表述

### G 组 · 闸门（L5）
26. 价格、尺寸数字、夸大词、医疗功效词全部为零
27. 限制清单包含针对该品类的通用反向封杀词
28. **（美区）Listing 一致性声明已写入**
29. **（美区）Clean Footage 声明含右下角小黄车留白**
30. **（美区）Anatomical Integrity 声明左右各一只手**
31. **（美区）限制清单含 oversized / extra-large / 品牌商标 / 假价签**

### H 组 · 美区形态因子 + 尺寸真实性（2026-12-22 最新，全类目必过）
S1. 有 `[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]` 块，且列出标题/SKU/尺寸/数量/材质/颜色/附件
S2. 比例锚点由 Listing 实际尺寸换算（`Derived scale anchor`），不是随手写肩线/膝盖/桌面；Listing 未知时写 `neutral framing with no size reference object`
S3. 有 `Perspective Lock:`：平视自然距离、无低角度仰拍/广角畸变/鱼眼/强迫透视/前景放大
S4. 有 `Quantity & Variant Lock:`：精确等于 Listing 数量与 SKU 变体，无未列明配件/颜色/不同尺寸样品
S5. 平面/2D 商品有 `2D Flatness Lock`：保持扁平，无假 3D 浮雕/压纹/分层/旋转出厚度
S6. 画后比例复测：首帧产品/成人像素高度比与 Listing 比例误差 ≤ ±10%
S7. 有 `Product form factor:`（2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit）；Listing 写 flat/2D/felt/kit 的，不得升级为 full standing / standing assembled / freestanding / 3D volumetric
S8. 有 `Scale Guard:` 与 `Presenter height:`；`Derived scale anchor` 中的比例必须等于 Listing 高度 ÷ Presenter height（误差 ≤ ±15%），不得照抄示例比例

> 机械项交 `bin/validate_ecommerce_prompt.py --market us` 跑一遍，零错误再交付。

---

## 七、现象 → 改法速查表

| 你看到的翻车现象 | 改哪一层 | 具体改法 |
|---|---|---|
| **换品类产品被掉包成常见款** | L2 + L5 | 加反通用先验排除锁，L5 点名封杀通用替代品 |
| **组装件层间露空隙/露柱子** | L2 | 加 3D 装配密度锁，声明层叠零缝隙、包裹隐藏立柱 |
| **切镜头后产品换型号** | L2 | 加跨切镜单实例守恒锁 |
| **换场景后人物变脸/换衣服** | L2 | 加跨场景人物绝对身份证 |
| **产品形状花纹变形变扁** | L2 | 物理不变量补到几何外轮廓粒度 |
| **产品标签乱码或被转走** | L2 | 写死正面标签朝向镜头且正立静止可读 |
| **配饰中途消失** | L2 | 逐项点名并声明全程保持原位 |
| **表情夸张、脸发胖、塑料牙** | L2 | 限定自然微表情，夸张表情写进 L5 |
| **第三只手 / 手指粘连** | L4 + L5 | 接触点 ≤2 + Anatomical Integrity 声明 |
| **产品部件丢失** | L4 | 封杀 Tier 3 高危连续拆装 |
| **背景被清空** | L3 | 补 4–6 件静止杂物 |
| **色彩发灰发假** | L1 | 补 bt709 与自然过曝描述 |
| **过度锐利像渲染** | L1 | 补手持晃动与快门微糊 |
| **AI 自造字幕或价签** | L5 | Clean Footage 声明点名禁止 |
| **🆕 儿童独角戏被扣 30 分** | L2 + L5 | 改成人主导结构，儿童退软焦背景，配音换成人 |
| **🆕 用了 oversized 被扣 8 分** | L2 | 删除主观尺寸词；改为 Listing 尺寸换算出的 `Derived scale anchor` |
| **🆕 尺寸不符 / 比例失真被扣 8 分** | Listing Spec Lock + L2 | 读取 Listing 真实尺寸→换算比例锚点→锁平视透视→锁 SKU/数量→画后像素比例复测（误差≤±10%） |
| **🆕 小件被拍得巨大 / 产品被拍小** | L2 + L4 | 禁止低角度仰拍/广角贴脸/前景放大/鱼眼；产品与参照物同深度平面；按 Listing 比例重算 |
| **🆕 2D 墙贴被做成 3D 浮雕** | L2 | 加 `2D Flatness Lock`：保持扁平薄片，无浮雕/压纹/层叠/假厚度 |
| **🆕 套装少件/多件/颜色不符** | Listing Spec Lock + L5 | 加 `Quantity & Variant Lock`：精确 Listing 数量、颜色、型号、配件 |
| **🆕 右下角压字幕被限流** | L5 | 补下角小黄车留白声明 |
| **🆕 特写车标被扣 8 分** | L2 | 改 an American pickup truck / a compact modern SUV |
| **🆕 推 A 挂 B 被判跨类目** | 交付前 | 核对画面只出现挂车那一件商品 |
| **🆕 产品灵异悬空 / 飘在半空** | L2 重力块 | 补 `Support Lock` + `Contact Evidence`，指明 6 种支撑之一 |
| **🆕 产品复制出两三份** | L2 + L5 | 补单实例排他，L5 封杀 second unit / repeated wall pattern |
| **🆕 产品半透明切过人体** | L2 重力块 | 补 `Depth Order Lock`，声明人物在前、产品不切过身体 |
| **🆕 产品忽大忽小** | L2 重力块 | 补 `Scale Constancy`，锚定齐肩或齐膝固定基准 |
| **🆕 墙贴飘在墙面前方** | L2 重力块 | 补 `Wall-Flush Lock`，四周墙面连续 + 边缘接触阴影 |
