---
name: muse-video-prompt-skill
version: 21.0.0-douyin-commerce-dialect
author: Ayanlin1688
source: https://github.com/Ayanlin1688/muse-Tiktok-Skill
license: MIT (attribution required — retain copyright notice and source)
description: |
  Muse 内置视频（Muse Video）全类目电商带货提示词工厂 · v21.0 国内抖音电商双层合规 + 普通话/方言真人化口播 + 美区 TikTok 合规双平台自选；同时保留 KK API Muse / Muse Video 2.0 参数（muse-video-2.0 / -edit / -extend；旧版 muse；720p；1–60 秒；10000 字符；图片≤20/视频≤5/音频≤5 合计≤30）与 Listing/形态/比例/重力约束。
  只产「可直接粘贴的爆款提示词脚本」，生成由用户自己的工具完成。
  核心能力：
  ① Listing 规格硬锁（Listing Spec Lock）：生成美区提示词前强制读取挂车 Listing 的标题、SKU 变体、真实尺寸、件数、材质、颜色、配件；禁止编造。
  ② 比例真值锁（Proportion Truth Lock）：所有比例锚点必须由 Listing 实际尺寸 ÷ 成人/参照物真实尺寸换算；旧版随意用肩线/膝盖/桌面锚点的写法作废。
  ③ 透视与机位锁（Perspective Lock）：平视自然距离；禁止低角度仰拍、广角贴脸、鱼眼、强迫透视、前景放大、显大/显小。
  ④ SKU/数量/套装锁（Quantity & Variant Lock）：画面数量、颜色、型号、配件必须精确等于 Listing；不得多件/少件/重复/不同尺寸样品。
  ⑤ 2D 平面真实锁（2D Flatness Lock）：毛毡树/墙贴/海报/印刷品保持扁平薄片，禁止假 3D 浮雕、压纹、分层、旋转出厚度。
  ⑥ 画后像素比例复测：首帧产品/成人像素高度比与 Listing 比例误差 > ±10% 判失败，重生成。
  ⑦ 重力锚定 + 接触证据 + 深度层序 + 尺度守恒：每帧产品有可见支撑，不悬空、不穿模、不缩放。
  ⑧ TikTok Shop 美区 2026-12 合规架构：CHR/PPS 双轨、四条一票否决红线（-30 未成年、-8 Mismatch、-8 假贴纸、-8~24 绝对化）、成人主导、儿童软焦背景、防夸张清洗、纯净原片、小黄车留白、品牌中性化。
  ⑨ 多图主从消歧（2–4张）+ 视图锁定/运镜/剧情节奏 + 20s/30s 多段全状态遗传链 + 双锁一致性契约 + 三层动作安全分级 + iPhone bt709 实拍蒸馏光学。
  ⑩ 新增 TikTok 社区准则（Community Guidelines）与 TikTok 广告误导性内容政策（Advertising Policies）双层约束：禁止误导性宣称、假前后对比、保证结果、永久/无副作用/瞬间见效、假评论/假背书/假稀缺/假倒计时、暴力/仇恨/性暗示/危险行为/未成年人不当使用/隐私泄露/未授权商标或名人肖像；美区提示词必须含 `[Community & Ad Integrity Lock]` 块。
  ⑪ 47 项交付闸门 + 确定性校验脚本 bin/validate_ecommerce_prompt.py（Listing 规格/尺寸/透视/重力/美区合规/社区准则与广告政策扫描）。
  ⑫ 新增商品形态因子锁（Product Form Factor Lock）与防超大构型锁（Anti-Oversize Guard）：强制区分 `2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit`；Listing 写 `flat` 的 51 inch 气球、40.5"x27.5" 毛毡 DIY 套装，严禁生成 full standing / standing assembled / 3D volumetric / freestanding / oversized 形态；画后增加形态因子核对。
  ⑬ 新增 Muse Video 2.0 模型能力：文生视频（Text-to-Video）、首帧图生视频（First-Frame Image-to-Video）、多素材参考（Multi-Reference：图片、视频、音频合计最多 30 个）；固定 720p 输出；单条时长 1–60 秒可选；旧版 muse 兼容模式继续支持。
  ⑭ 按 KK API 配置文档核对并补齐：Muse Video 2.0 的 edit/extend、默认 5 秒、提示词最多 10000 字符、6 种比例、20 图/5 视频/5 音频、单个素材 ≤40MiB、官方引用 `@图片1/@视频1/@音频1`；旧版 `muse（按秒计费）`（仅 10/20/30/40 秒、≤4 图）与 `muse（按条计费）`（固定 10 秒、三类素材合计 ≤10）。
  ⑮ 抖音电商：抖音平台规则 + 中国广告法/电商法/消保法/反不正当竞争法/价格法/AI 内容标识办法双层约束；价格/优惠/销量/评价/绝对化/医疗功效/特殊类目门禁；全类目通用 Listing/形态/比例/数量/2D/重力锁对 CN 同步生效。
  ⑯ 口播真人化：默认标准普通话，常用方言按用户点名启用（川渝/东北/粤语/河南/上海吴语/闽南/客家/湘语/赣语等），方言口语写法 + 普通话对照；反播音腔/朗诵腔/广告腔/机械重复；单句建议≤18字、硬上限25字；成片音频由人试听终验。
  Use when asked to Muse提示词、电商带货提示词、全类目实拍脚本、Muse电商、TikTok Shop 美区合规、尺寸不符扣分、产品悬空修复、多模态参考生视频、产品一致性、人物一致性、换品类提示词、Muse防违规、Muse带货脚本。
---

# Muse 提示词工厂 · v21.0 抖音电商合规 + 方言真人化口播 + 美区 TikTok 双平台版（含 Muse Video 2.0）

## 定位
只产**电商带货提示词**。核心目标七件事：**尺寸不扣分、产品不悬空、美区不违规、产品 1:1 一致、人物全程一致、20s/30s 拼接不崩、画面真机实拍有剧情**。

生成、剪辑、拼接由用户自己的工具完成，本 skill 不碰。

> **2026-12-20 最新升级**：TikTok Shop 美区因「尺寸与 Listing 不符」扣分后，新增 Listing Spec Lock、比例真值换算、透视锁、SKU/数量锁、2D 平面锁、画后像素比例复测。旧版“用人体/家居比例锚点替代数字”的写法**作废**。
> 官方依据：TikTok Shop 学习中心《AIGC 商品图片要求（美国）》《Misleading Content》《Promote Products Accurately》。详见 `references/tiktok-us-size-fidelity-2026-12.md`。

---

## Muse 系列模型路由（2026-12-26 新增，按 KK API 文档核对）

| 模型编码（提交值） | 模式/用途 | 关键参数 |
|---|---|---|
| `muse-video-2.0`（默认） | 文生视频 / 首帧图生视频 / 多素材参考 | 固定 **720p**；**1–60 秒整数，默认 5 秒，步长 1**；图片 ≤20、视频 ≤5、音频 ≤5，合计 **≤30**；单素材 ≤40 MiB、公网 URL；**prompt ≤10000 字符**；比例 16:9/9:16/1:1/4:3/3:4/21:9 |
| `muse-video-2.0-edit` | 保留动作/运镜，编辑风格/服装/背景 | 固定 720p；`duration` 为编辑后成片秒数 **4–30，默认 4**；**原视频必须放 `videos[0]`**；其余参考上限/10000 字符同标准版 |
| `muse-video-2.0-extend` | 从原视频最后一帧继续生成 | 固定 720p；`duration` 为**新增片段秒数 4–30，默认 4**；原视频必须放 `videos[0]`；其余参考上限/10000 字符同标准版 |
| `muse（按秒计费）`（上游 `muse-2`） | 旧版 muse（按秒） | 固定 720p；**仅 10/20/30/40 秒**；**最多 4 张图片，0 视频，0 音频**；比例 1:1/16:9/9:16/4:3/3:4；prompt 上限文档未注明 |
| `muse（按条计费）`（上游 `muse`） | 旧版 muse（按条） | 固定 720p；**固定 10 秒**；图片/视频/音频各 ≤10，但**合计 ≤10**；比例 1:1/16:9/9:16/4:3/3:4；prompt 上限文档未注明 |

> 旧称呼 `Muse Video 1.0` 无额外说明时，按 `muse（按秒计费）` 兼容处理（10/20/30/40 秒、≤4 图、无视频/音频）；需要 `muse（按条计费）` 时明确该编码。

**Muse Video 2.0 三种标准模式：**

1. **文生视频（Text-to-Video）**：无参考素材，文字定义产品/人物/场景/动作/镜头/光线；产品一致性风险高于参考图模式。
2. **首帧图生视频（First-Frame Image-to-Video）**：图片放 `images`，`@图片1` 固定为第一帧；后续运动从第一帧自然延续，禁止重设首帧的产品/人物/场景。
3. **多素材参考（Multi-Reference）**：图片、视频、音频可混合参考，合计最多 **30 个**；每个 `@` 素材必须声明参考角色：
   - `@图片1` 产品身份第一基准；其他图片只补细节；
   - `@视频` 只参考运镜/动作/节奏/场景气质，不得混入其他商品身份；
   - `@音频` 只参考音色/节奏/配乐/环境声，成人音色，不得儿童推销/虚假代言/误导性宣称；
   - 总数 `i + v + a ≤ 30`，且 `i ≤20, v ≤5, a ≤5`；单个参考素材 ≤40 MiB，使用公网 URL。

**提示词字符上限：** `muse-video-2.0` / `-edit` / `-extend` 的 prompt 最多 **10000 字符**；提示词正文含强制锁块的总长度必须 ≤10000。旧版 `muse` 文档未注明上限。

完整参数表见 `references/kkone-muse-video-api.md`；装配模板与校验规则见 `references/muse-video-2.md`。

---

## 三十条写死铁律（全类目 100% 强制）

### 第一组 · 重力与物理真实性（全类目第一底线）

1. **重力锚定硬锁（Gravity Anchor Lock）★★★**
   - 每一帧产品都必须能被看出「被什么托住」。6 种合法支撑：五指稳握 / 台面静置 / 墙面平贴 / 钩钉悬挂 / 金属磁吸 / 地面直立。
   - 必须写 `Support Lock:` 明确支撑方式，禁止模糊表述。
2. **接触面证据锁（Contact Evidence Lock）**
   - 接触处必须有：柔和接触阴影 + 环境面在四周连续 + 贴合边缘的遮挡交界。产品绝不被画成半透明叠加图层。
3. **深度层序锁（Depth Order Lock）**
   - 明确人物在产品前方或后方，产品平面绝不切过人体、手臂、手掌。杜绝半透明穿模与幽灵叠加。
4. **尺度守恒锁（Scale Constancy Lock）**
   - 产品相对人物的视觉高度全片固定，不缩放、不突变；该高度必须来自 Listing 尺寸换算，不是随手写「齐肩/齐膝」。
5. **数量与变体排他锁（Exact Quantity & Variant Lock）**
   - 画面中的件数、颜色、型号、配件必须精确等于挂车 Listing；单品只出现一件，套装按 Listing 件数展示，严禁多件、少件、重复、未列明变体。

### 第二组 · 美区尺寸真实性（2026-12-20 最新官方口径）

6. **Listing 规格硬锁（Listing Spec Lock）★★★**
   - 生成任何美区提示词前，必须先读取并核对：`listing_title` / `sku_variant` / `listed_dimensions`（长×宽×高/直径/厚度/容量/重量）/ `listed_pack_count` / `listed_material` / `listed_color` / `listed_accessories`。
   - **不得凭空编造数字或规格**。Listing 缺失时输出 `⚠ 待核对 Listing 尺寸`，提示词改用中性无参照构图。
- 提示词必须包含 `[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]` 块。
7. **比例真值锁（Proportion Truth Lock）★★★**
   - 比例锚点必须由 `Listing 产品高度 ÷ 成人/参照物真实尺寸` 换算得出；禁止凭感觉写「齐肩/齐膝/桌面/门框」。
   - 参照物必须真实、已知尺寸、与产品同一深度平面；禁止用小件放人旁显大、前景放大、用儿童/宠物/家具制造虚假比例。
   - Listing 尺寸未知：只允许 `neutral framing with no size reference object`，不得写任何比例锚点。
8. **透视与机位锁（Perspective Lock）★★★**
   - 机位平视产品中段或成人平视；自然站立距离；产品与参照物同深度平面。
   - 禁止：`forced perspective` / `wide-angle distortion` / `fisheye` / `low-angle hero shot` / `foreground enlargement` / `close-up wide-angle` / `product appears larger/smaller` / `exaggerated scale`。
9. **SKU / 数量 / 套装锁（Quantity & Variant Lock）**
   - 只展示挂车 SKU 的颜色、型号、尺寸、图案、材质；件数严格等于 Listing；不得展示未列明配件/颜色/型号。
   - 不得展示不同尺寸样品；若 Listing 与样品不同，默认不用于美区视频。
10. **2D 平面真实锁（2D Flatness Lock）**
    - 毛毡树、墙贴、贴纸、海报、印刷品、横幅、装饰画等平面商品必须保持扁平、薄片、平面；不得呈现为凸起、浮雕、压纹、木纹立体、分层悬浮、旋转出厚度或假 3D 体积。
11. **画后像素比例复测（Pixel Ratio QA）**
    - 成片首帧/关键帧：`产品像素高度 ÷ 同一深度平面成人像素高度` 与 `Listing 产品高度 ÷ 成人估算身高` 误差 **≤ ±10%**。
    - 同时核对长宽比、厚度/容量视觉、SKU 颜色、套装件数、2D 是否被做成 3D、透视是否夸大。
    - 误差 > ±10% → 判定尺寸失真，必须重生成或调整机位。

### 第三组 · 美区合规（TikTok Shop US 2026-12）

12. **成人主导硬锁（Adult Presenter Lock）★★★**
    - 主角必须声明 `25-42 year old American adult creator`，由其主导全部演示与台词。
13. **未成年人被动约束（Minor Passive Lock）★★★ -30 分红线**
    - 儿童仅可软焦背景出现：`never looking at the lens, never speaking, never presenting, under twenty percent of frame time`。配音 100% 成人。
14. **客观度量与防夸张清洗（Size & Claim Purge）★★★ -8 分红线**
    - 禁用 `oversized / extra-large / giant / huge / massive / jumbo / enormous / gigantic / life-size / full-size / king-size / xl / xxl`。
    - 不再自动替换为 `comfortable lap scale` 等随意锚点；只用 Listing 尺寸换算出的 `Derived scale anchor`。
15. **纯净原片与小黄车安全区（Clean Footage Lock）★★★ -8 分红线**
    - 全片无字幕、无假价签、无倒计时贴纸；右下角强制留白给 orange basket。
16. **品牌商标中性化（Brand Neutralization）★★★ -8~16 分红线**
    - 严禁 Tesla / Ford / Toyota / BMW / Mercedes / Apple / Samsung Logo，改中性描述。
17. **绝对化宣称清零（Zero Absolute Claims）**
    - 禁 `100% / unbreakable / indestructible / cures / guaranteed / forever / cheapest / factory bankrupt`，全改主观体验句式。

### 第四组 · 产品与人物一致性

18. **多图主从消歧法则（2–4 张图）**
   - `@图片1` 为 100% 成品几何唯一基准；辅助图仅补充表面细节，绝不可拆散主图。
19. **3D 装配密度与轮廓锁（Assembly Density Lock）**
    - 组装/多层 3D 产品锁死层叠零缝隙、完全包覆隐藏立柱、实心饱满轮廓；2D 产品改用 Flatness Lock，不得做成假 3D。
20. **唯一就绪定态法则（Ready-Stance - Zero Articulation）**
    - 产品开场即就绪工况，人动产品不动，严禁空中机械形变。
21. **跨分镜单实例守恒与跨场景人物绝对身份证**
    - 多机位切换同一物理实体、同一变体、同一数量；人物脸型、发饰、衣着跨场景冻结复用。
22. **多段拼接全状态遗传链（Multi-Segment Inheritance）**
    - 20s（2×10s）/ 30s（3×10s）后续段强制继承声明，L2 主体锁与 Listing Spec Lock 逐字复用。

### 第五组 · TikTok 社区准则与广告政策（平台层一票否决）

23. **社区准则硬锁（Community Guidelines Lock）★★★**
    - 不得出现暴力、血腥、仇恨、骚扰、性暗示/色情、危险行为、自伤、非法武器/毒品、盗版假冒商品；
    - 不得泄露隐私、冒充他人、盗用他人影像/声音、使用未授权名人肖像；
    - 不得利用未成年人进行商业代言或不当展示；
    - 美区提示词必须包含 `[Community & Ad Integrity Lock — December 2026]` 块。
24. **广告误导性内容零容忍（Advertising Misleading Content Lock）★★★**
    - 禁止 `misleading claims / false before-and-after comparison / guaranteed results / permanent results / no side effects / instant results / works for everyone`；
    - 禁止假评论、假背书、假专家、假销量、假稀缺、假倒计时、假折扣、假赠品；
    - 禁止用滤镜、拼接、AI 生成虚假前后效果或夸大性能；
    - 所有商品宣称必须与 Listing/落地页一致，只说主观体验与真实功能。
    - 完整细则见 `references/tiktok-us-community-ad-2026-12.md`。

### 第六组 · 镜头、剧情与光学

25. **视图锁定 + 运镜 + 剧情节奏**
    - V-Hero 45° 侧景 / 平视慢摇 / 平行滑移，严禁轴向透视与低角度夸大；
    - 10s 模板：0–3s 黄金钩子 + 3–7s 单一物理实证 + 7–10s 生活化收束；Muse Video 2.0 的 1–60s 按总时长比例分配节拍（见 `references/muse-video-2.md`）。
26. **iPhone 实拍蒸馏光学 + 三层动作安全 + 双平台语种硬隔离**
    - iPhone 17 Pro Max / bt709 / 自然过曝 / 动态微糊；`exactly two natural human hands, one left and one right`；美区纯英文、抖音纯中文，严禁串台。

### 第七组 · 形态因子与防超大构型（2026-12-22 新增，针对 51 inch 气球 / 40.5"x27.5" 毛毡违规）

27. **商品形态因子锁（Product Form Factor Lock）★★★**
    - 必须从 Listing 标题 + 主图提取并写入 `Product form factor`：`2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit`；
    - Listing 出现 `flat / 2D / sticker / poster / wall art / print / decal / felt` 或主图是平面 → 强制 `2D flat sheet` 或 `flat balloon`，**绝不能升级成 `full standing`、`standing assembled`、`freestanding`、`3D standing`、`3D volumetric tree`**；
    - `flat balloon` 必须写 `one single flat foil balloon layer; inflated thin flat film; no full standing assembled tree; no 3D volumetric tree`；
    - `DIY felt kit` 必须写 `flat wall-hanging felt sheet; keep the tree flat against the wall; no freestanding 3D tree`。
28. **防超大构型锁（Anti-Oversize Guard）★★★**
    - 必须写 `Scale Guard: never present the product larger than the listed dimensions; ...`；
    - 必须用 `Listing 产品高度 ÷ Presenter height` 算出比例锚点，且 `Derived scale anchor` 中写明 `about X of her/his standing height`；
    - 画后复测除 ±10% 像素比例外，增加形态核对：2D 商品出现站立/落地/立体体积感 → 直接 FAIL，不管数字是否对；
    - 违反以上任一条，判为「尺寸/形态不符」高风险，禁止投放。

### 第八组 · Muse Video 2.0 模型能力锁（2026-12-26 新增）

29. **模型与输出锁（Muse Video 2.0 Generation Lock）★★★**
    - 默认路由 `muse-video-2.0`；编辑/续写分别用 `muse-video-2.0-edit` / `muse-video-2.0-extend`；旧版 `muse（按秒计费）` 与 `muse（按条计费）` 按各自参数执行；
    - Muse2 提示词必须写 `[Muse Video 2.0 Generation Lock]`：`Model: Muse Video 2.0`、`API model: muse-video-2.0`、`Mode`、`Output resolution: 720p (fixed)`、`Duration`、`Aspect ratio`、`Prompt limit: 10000 characters max`、`Reference manifest`；
    - 标准生成 1–60 秒整数（默认 5）；编辑/续写 4–30 秒整数（默认 4）；旧版 `muse（按秒计费）` 仅 10/20/30/40 秒，`muse（按条计费）` 固定 10 秒；禁止在生成锁里请求 1080P/4K/8K；
    - 所有 Muse2 三款 prompt 总字符数必须 ≤10000。
30. **参考素材角色锁（Reference Manifest Lock）★★★**
    - 多素材参考必须写 `[Reference Manifest — MUSE2]`，逐项声明 `@图片/@视频/@音频` 的参考角色；
    - 图片 ≤20、视频 ≤5、音频 ≤5，合计最多 30 个；单个素材 ≤40 MiB，公网 URL；超过必须删减/合并；
    - 首帧模式必须把首帧放 `images` 并锁定 `@图片1` 为 exact first frame；文生视频不得声明参考素材；多素材模式不得用参考视频里的其他商品替换目标产品；
    - 编辑/续写必须把原视频放 `videos[0]`，提示词用 `@视频1` 指代；`muse-video-2.0-edit` duration 为成片秒数，`muse-video-2.0-extend` duration 为新增片段秒数；
    - 参考素材的合规要求与主提示词相同：无儿童推销、无虚假代言、无未授权名人声音/肖像、无品牌侵权。

### 第九组 · 抖音电商合规与真人化口播（2026-12-28 新增）

31. **抖音电商双层合规锁（Douyin Commerce Compliance Lock）★★★**
    - 按“抖音电商平台规则 + 中国法律法规”双层执行，取更严标准；来源/日期见 `references/douyin-ecommerce-compliance-2026-12.md`；
    - 商品真实/完整/一致：不货不对板，不虚构品牌/规格/数量/材质/产地/资质/认证/专利/检测报告；不虚构销量/评价/好友购买/抢购画面/库存告急/倒计时；
    - 价格与营销：不虚构原价/折扣/优惠券/赠品/限量/限时/清仓，不以低价 SKU 引流，不诱导私域/二次消费/炒退，不承诺高额收益/保值增值/改运转运/虚假公益；
    - 绝对化与功效：禁止第一/最好/最佳/最高级/最便宜/国家级/顶级/绝对/100%/永久/根治等；普通商品不宣称疾病治疗、不替代药物/医疗器械；非特殊化妆品不暗示医疗作用；保健食品/特医食品/药品/器械只按获批/备案范围；
    - 特殊类目命中时必须写 `【特殊类目门禁】`，注明实际资质/批准文号待核验；平台准入与广告审查由商家/发布方确认；
    - AI 生成内容按《人工智能生成合成内容标识办法》及平台要求由发布端/工具标识，提示词不伪造、不删除标识；
    - 抖音提示词必须含 `【抖音电商合规锁】`，且 `--market cn` 校验脚本会硬检。
32. **抖音全类目商品规格与物理锁（CN Universal Product Lock）★★★**
    - 抖音同样执行全类目通用锁：商品真实与 Listing/商详一致、Product form factor、比例真值、数量/变体、2D 平面真实、透视真实、重力四锁；
    - 以中文模板写 `【商品规格锁】`：商品标题、SKU、Product form factor、Presenter height、Listing 尺寸、件数/套装、材质、颜色、配件；缺关键规格不得编造；
    - 2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit 形态分类与 `Scale Guard` / `Form Factor Lock` 同步适用；
    - 美区特有 CHR/PPS、Orange Basket、TikTok Community Guidelines 不复制到抖音；
    - 医疗/药品/器械/保健食品/特医食品/特殊化妆品/食品/酒类/金融/教育/母婴等按 `【特殊类目门禁】` 处理。
33. **普通话与方言口播锁（Mandarin & Dialect Lock）★★★**
    - 默认口播语言：标准普通话；用户点名时可切换常用方言：川渝、东北、粤语、河南、上海吴语/上海话、闽南、客家、湘语、赣语等；
    - 方言必须使用“方言口语写法 + 普通话对照”；口播声明写 `口播语言：{方言名}`，并写 `普通话对照：`；
    - 冷门/未验证方言必须标注 `需真人后期配音 + 先跑小样`，不承诺模型原声可准确生成；
    - 抖音中文提示词不得混英文口播；产品型号等必要英文除外。
34. **口播真人化锁（Natural Human Speech Lock）★★★**
    - 必须写 `【口播真人化锁】`：口播语言、中国本土成年人、自然生活口吻、短句、自然停顿/换气，允许轻微口语重复或自我修正，不播音、不朗诵、不念广告稿、不机械重复；
    - 单句建议 ≤18 字、硬上限 25 字；超过 25 字直接拦截；按 2.5–3 字/秒估算；
    - 正向段禁用：播音腔、朗诵腔、字正腔圆、念稿、广告腔、机械重复、逐字念稿、一字一顿（否定式限制清单除外）；
    - 不强制每句塞“嗯/啊/家人们”；自然感来自信息、停连、动作与说话目的，不来自堆语气词；
    - 成片音色/口音由实际模型决定，交付固定写 `待终验：音频（台词/口音/环境音）`。

---

## 美区合规架构速查（2026-12 执行标准）

> 完整细则见 `references/tiktok-us-compliance-2026-12.md`；尺寸专项见 `references/tiktok-us-size-fidelity-2026-12.md`；社区准则与广告政策见 `references/tiktok-us-community-ad-2026-12.md`。

### 双轨风控
- **CHR 创作者健康分**：0–1000（新号 200 起）。90 天重置，但 90 天内同类违规 6 次 → 永久封号。
- **PPS 达人推广分**：0.0–5.0 每日更新。跌破 3.0 强制移出大促、限制挂车。

### 四条一票否决
| 红线 | 处罚 | 防御 |
|---|---|---|
| 未成年人商业行为 | **-30 分** + 封提现 60 天 | 成人主导 + 儿童软焦背景 + 成人配音 |
| 商品推广不一致（含尺寸） | -8 分 + 封提现 60 天 | Listing Spec Lock + 比例真值 + 透视锁 + SKU/数量锁 + 画后复测 |
| 欺诈性 AI 合成 | 限流 / -8 分 | Clean Footage + 小黄车留白 |
| 绝对化功效 | -8~24 分 | 主观体验句式 |
| **社区准则 / 广告误导** | 内容下架 / 限流 / 账号处罚 / 广告拒审 | Community & Ad Integrity Lock + 误导词/前后对比/保证结果清零 |

### 正向白名单（母婴/玩具/童装唯一合规结构）
**成人主导 + 儿童被动试用**：成人前景手持讲解，儿童背景自然玩耍不直视镜头不出声，配音 100% 成人，儿童单独画面 ≤20%。

---

## 抖音电商合规速查（2026-12-28 核对）

> 完整规则、来源与类目门禁见 `references/douyin-ecommerce-compliance-2026-12.md`；口播与方言见 `references/dialogue.md`。

- **商品真实/完整/一致**：不货不对板；不虚构品牌、规格、数量、材质、产地、资质、专利、认证、检测报告、销量、评价、好友购买、库存告急、倒计时。
- **价格/促销**：不虚构原价/折扣/优惠券/赠品/限量/限时/清仓；不以低价 SKU 引流；不诱导私域交易/二次充值；不承诺高额收益/保值增值/改运转运/虚假公益。
- **绝对化/功效**：禁“第一/最好/最佳/最高级/最便宜/国家级/顶级/绝对/100%/永久/根治”；普通商品不宣称疾病治疗、不替代药物/器械；特殊化妆品/保健食品/特医食品/药品/器械按批准/备案与平台资质。
- **AI 内容标识**：按《人工智能生成合成内容标识办法》及平台要求由发布端/工具标识，提示词不伪造/删除标识。
- **受管制类目**：命中医疗/药品/器械、保健食品/特医食品、化妆品、食品/酒类、金融/保险、教育培训、母婴/儿童等，必须写 `【特殊类目门禁】`，实际资质/批准文号待核验。
- **默认口播**：标准普通话；方言仅用户点名启用（川渝/东北/粤语/河南/上海吴语/闽南/客家/湘语/赣语等）；方言必须“方言口语写法 + 普通话对照”；冷门方言标 `需真人后期配音 + 先跑小样`。
- **口播真人化**：必须写 `【口播真人化锁】`；单句建议 ≤18 字、硬上限 25 字；不播音腔/朗诵腔/广告腔/机械重复；不强制每句塞语气词；交付写 `待终验：音频（台词/口音/环境音）`。
- **平台选择**：用户选美区走美区锁，选抖音走抖音锁；未指定平台默认双版本输出（美区英文版 + 抖音中文版）。

---

## 唯一交付物：六块标准结构

1. **一句话说明**：模型编码（`muse-video-2.0` / `muse-video-2.0-edit` / `muse-video-2.0-extend` / `muse（按秒计费）` / `muse（按条计费）`）/ 模式 / 平台 / 品类档位（T1–T5）/ 画幅 / 时长 / 语言
2. **Muse Video 2.0 Generation Lock + Reference Manifest**：Model / API model / Mode / Output resolution: 720p (fixed) / Duration / Aspect ratio / Prompt limit: 10000 characters max / Reference manifest（Images i + Videos v + Audio a = total t ≤ 30）/ 每个 `@` 素材的参考角色
3. **Listing 规格核对表**：美区必填完整 Listing 字段；抖音中文用 `【商品规格锁】`（标题、SKU、Product form factor、Presenter height、尺寸、件数、材质、颜色、配件）与 `【抖音电商合规锁】`、`【口播真人化锁】`
4. **重力 + 合规 + 一致性锁表**：支撑方式 + 接触证据 + 深度层序 + 尺度基准 + 数量 + 成人主导 + 儿童约束 + 透视方案 + 产品不变量 + 人物身份证 + 运镜方案
5. **可直接复制的提示词正文**（代码块；美区必须含头部 Compliance Lock、`[Community & Ad Integrity Lock]`、`[Listing Spec Lock]`、尾部三段声明；抖音必须含 `【抖音电商合规锁】`、`【口播真人化锁】`、`【商品规格锁】`；Muse2 还必须含 `[Muse Video 2.0 Generation Lock]` 与 Reference Manifest；全部必须含重力四锁）
6. **风险与合规提示**：AIGC 标签 / 参考素材裁剪 / 锁脸边界 / 挂车单一性 / 画后比例复测提醒 / 文生视频产品一致性风险 / 抖音 `待终验：音频（台词/口音/环境音）`

---

## 工作流

1. **模型路由（第一步）**：未指定 / Muse Video 2.0 → `muse-video-2.0`（720p / 1–60s / 三模式 / 20图+5视频+5音频合计 ≤30 / ≤10000 字符）；编辑 → `muse-video-2.0-edit`（4–30s，原视频 `videos[0]`）；续写 → `muse-video-2.0-extend`（4–30s 新增片段）；旧版 → `muse（按秒计费）`（10/20/30/40s，≤4图）或 `muse（按条计费）`（10s，图片/视频/音频各≤10但合计≤10）。
2. **模式路由（Muse 2.0）**：文生视频 / 首帧图生视频 / 多素材参考 / Video-Edit / Video-Extend；确定 `@图片/@视频/@音频` 角色与计数；首帧放 `images` 并在 prompt 明确 `@图片1 作为首帧`；素材合计 ≤30 且分项不超限。
3. **Listing 规格读取（美区）**：从用户挂车 Listing 提取标题/SKU/Product form factor/Presenter height/真实尺寸/件数/材质/颜色/配件；缺失标注待核对，禁止编造。
4. **比例真值换算**：用 Listing 尺寸 ÷ 成人/参照物真实尺寸，得出允许的定性锚点；Listing 未知则中性无参照构图（美区缺尺寸按硬错误拦截）。
5. **社区/广告合规预检**：确认无社区准则违规（暴力/仇恨/性暗示/危险/未成年人不当使用/隐私/未授权商标或名人）；确认无广告误导性内容（假前后对比、保证/永久/无副作用/瞬间见效、假评论/假背书/假稀缺/假倒计时）。
6. **看图识品**：提取产品几何、装配密度、支撑方式、T1–T5 档位，判定最易误判的通用先验。
7. **平台路由**：用户选美区走美区 2026-12 合规 + 尺寸真实性 + 社区准则/广告政策；选抖音走抖音电商平台规则 + 中国法律法规 + `【抖音电商合规锁】`/`【口播真人化锁】`；未指定平台同时输出美区英文版 + 抖音中文版，内容独立生成。
8. **装配 5L 模板 + Model Lock + Listing/商品规格锁 + Reference Manifest + 口播锁**：美区模板/抖音中文模板；抖音默认标准普通话，用户点名方言时加方言口语写法 + 普通话对照。
9. **过交付闸门 + 运行脚本**：`bin/validate_ecommerce_prompt.py --market us --model auto|muse2|muse1` 校验美区；`--market cn --model auto|muse2|muse1` 校验抖音合规、口播真人化、方言对照、商品规格与通用物理锁；任一硬错误禁止交付。
10. **交付后画后复测**：首帧像素高度比例与 Listing 误差 ≤ ±10%；不合格重生成。

---

## 文件地图

| 需要什么 | 读哪个 |
|---|---|
| ★ **美区 2026-12 合规架构（唯一法定基准）** | `references/tiktok-us-compliance-2026-12.md` |
| ★ **尺寸与比例真实性专项（2026-12-20 最新官方口径）** | `references/tiktok-us-size-fidelity-2026-12.md` |
| ★ **TikTok 社区准则 + 广告误导性内容政策（2026-12-21）** | `references/tiktok-us-community-ad-2026-12.md` |
| ★ **抖音电商合规架构（平台规则 + 中国法律法规，2026-12-28）** | `references/douyin-ecommerce-compliance-2026-12.md` |
| ★ **Muse Video 2.0 模型能力、三模式与参考素材锁（2026-12-26）** | `references/muse-video-2.md` |
| ★ **重力锚定 + 深度层序 + 支撑白名单（协议 9/10/11）** | `references/ecommerce-universal-engine.md` |
| ★ 5L 装配结构 + 47 项闸门 + 美区合规模板 | `references/prompt-template.md` |
| ★ 双平台硬隔离矩阵 + 钩子库 + 抖音红线 | `references/douyin-vs-tiktok-rules.md` |
| 我的默认项全表 | `references/personal-defaults.md` |
| 普通话/方言真人化口播写法 | `references/dialogue.md` |
| 人物一致性写法 | `references/consistency.md` |
| 能力边界 → 写法要求 | `references/model-notes.md` |
| 实测案例库 | `references/cases/INDEX.md` |
| 确定性校验脚本（尺寸/透视/重力/美区合规/Muse2 参数/10000字符扫描） | `bin/validate_ecommerce_prompt.py` |
| KK API Muse / Muse Video 2.0 实际参数核对表 | `references/kkone-muse-video-api.md` |

---

## 调用示例

**Muse Video 2.0 · 多素材参考（美区）**
```
用 muse-video-prompt-skill 写 Muse Video 2.0 美区带货提示词
模式：多素材参考（@图片1 产品主图、@图片2 细节图、@视频1 运镜参考、@音频1 成人女声音色参考，共 4 个素材）
Listing 规格：（贴商品标题、SKU、Product form factor、Presenter height、尺寸、件数、材质、颜色、配件）
时长：30 秒
画幅：9:16
人设：35 岁美国妈妈，客厅
要求：固定 720p，走美区 2026-12 合规 + 尺寸真实性 + 形态因子 + 重力锚定
```

**Muse Video 2.0 · 首帧图生视频**
```
用 muse-video-prompt-skill 写 Muse Video 2.0 首帧图生视频提示词
首帧：@图片1（上传到 images，作为第一帧成品图）
Listing 规格：（贴 Listing 信息）
时长：10 秒
画幅：9:16
要求：固定 720p，从首帧自然延续，保持产品 1:1 一致
```

**Muse Video 1.0 兼容**
```
用 muse-video-prompt-skill 写 Muse Video 1.0 美区带货提示词
产品：（附图）
Listing 规格：（贴 Listing 信息）
时长：10 秒
```

脚本自动执行 Muse Video 2.0 模型锁、Listing 规格锁、比例锚点检查、透视真实性检查、SKU/数量锁、2D 平面锁、形态因子锁、防超大构型、重力四锁、成人主导锁、Clean Footage、解剖学约束、社区准则/广告政策与 22 项 Pre-Flight 自检。
