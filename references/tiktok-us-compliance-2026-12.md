# TikTok Shop 美区带货合规架构 · 2026年12月执行标准（2026-12-22 形态因子+防超大构型+社区/广告+尺寸真实性升级）

> **本文件是美区提示词的唯一法定合规基准，优先级高于任何历史写法。**
> 每次生成美区（TikTok Shop US）提示词，必须完整通过本文件的负向红线 + 正向白名单 + 22 项交付前自检。
> 数据来源：2026 年 11–12 月真实处罚案例（5 张官方违规截图）、CHR/PPS 双轨风控规则，以及 2026-12-20 核对的 TikTok Shop 官方 AIGC/误导内容/商品准确性政策。
> **尺寸与比例专项见 `tiktok-us-size-fidelity-2026-12.md`（2026-12-20 最新官方口径）。**
> **TikTok 社区准则与广告误导性内容政策见 `tiktok-us-community-ad-2026-12.md`（2026-12-21 核对）。**

---

## 零、双轨风控机制（为什么必须严格）

| 分值 | 名称 | 区间 | 后果 |
|---|---|---|---|
| **CHR** | 创作者健康评分 | 0–1,000（新号 200 起） | 200+ 健康；151–199 黄灯限挂车；1–150 不健康失大促；0 永久封禁带货 |
| **PPS** | 达人推广分 | 0.0–5.0（每日更新） | 跌破 3.0 强制移出大促、限制挂车 |

- **90 天扣分重置**：单次违规记录 90 天后自动清除；但 90 天内同类违规达 6 次 → 永久封号。
- **答题回血**：收到扣分后完成政策测试全对，可挽回 CHR 10 分（每 30 天限一次）。

**结论：一次 -30 分未成年违规 ≈ 打掉 15 次合规空间的全部余量，必须零容忍。**

---

## 一、四条一票否决红线（提示词绝对不能碰）

### 红线 1 · 未成年人商业行为（扣 30 分 + 封提现 60 天 + 掉小黄车 + 深度限流）
**这是本站最重的罚则。**

禁止清单：
- ❌ 单独未成年人出镜带货（Solo Minor）
- ❌ 儿童声音担任旁白、配音、推销（含 AI 生成的幼童声、正太音、萝莉音）
- ❌ 儿童在镜头前展示使用、介绍功能、说购买导向台词
- ❌ 虚假成人陪同（仅画面边缘伸出一只成人手，不算有效陪同）

官方原话：
> "People under 18 may appear or react briefly in the video, but should not endorse or present the product. Any voiceover, narration, or on-camera presentation must be provided by an adult. These requirements apply to promotional content even when an adult is present on-camera or supervising off-camera."

**推论：即便卖儿童玩具、毛毡树、气球树，只要挂了小黄车，儿童独角戏 = 直接 -30 分。**

### 红线 2 · 商品推广不一致（扣 8 分 + 封提现 60 天）
- ❌ **虚标尺寸**：视频展示大小与 Listing 物理规格不符
- ❌ **展示不存在的 SKU**：视频里有某个颜色/按键/附件，Listing 没这个选项
- ❌ **品类错配**：视频推 A，小黄车挂 B（如推投影灯挂毛毡树）
- ❌ **商品虚化**：产品全程只作模糊背景，没有清晰真实展示

机审原理：AI 多模态会提取字幕、口播台词、画面物体与人体相对比例，自动与 Listing SKU 对账。

### 红线 2A · 尺寸与比例真实性（2026-12-20 专项升级，官方最新口径）

> 官方依据：
> - TikTok Shop 学习中心《AIGC 商品图片要求（美国）》：https://seller.tiktokglobalshop.com/university/essay?identity=1&knowledge_id=5985989262411540
> - TikTok Shop 学习中心《Misleading Content》：https://seller.tiktokshopglobalselling.com/university/essay?identity=1&role=1&region=us&knowledge_id=4581457528194817
> - TikTok Shop 学习中心《Promote Products Accurately》：https://seller.tiktokshopglobalselling.com/university/essay?identity=1&role=1&region=us&knowledge_id=5769635937191681

官方明确禁止（AIGC 视觉素材 / 商品图片与视频）：
1. **不得改变商品真实尺寸、比例、厚度、容量、重量**；不得让商品看起来明显大于、高于、厚于或小于 Listing 标注尺寸。
2. **不得使用构图、透视、标签或参照物**制造虚假尺寸比例；禁止把商品放在人、家具、房屋、车辆、门、墙旁边故意显大/显小。
3. **不得用参照物/镜头夸大**：低角度仰拍、广角贴脸、前景放大、鱼眼畸变、强迫透视均属高风险。
4. **不得将 2D 平面商品做成虚假 3D**：平面、亚克力、印刷品、贴纸、海报、墙面艺术、横幅、装饰画等不得被呈现为凸起、分层、压纹、浮雕、木纹或立体物品。
5. **SKU / 套装 / 数量必须准确**：尺寸、重量、图案、数量、Logo、图片、印刷不同通常不视为匹配商品；不得多展示、少展示、重复展示或把单品展示成套装。
6. **不得用其他主体替代所售商品**；不得展示商品不支持的配件、安装位置、兼容性或效果。

**本 Skill 的硬性修正：**
- 旧版「describe scale through human or household anchors」写法**作废**，不再允许随意用肩线/膝盖/桌面/门框作锚点。
- 所有比例锚点必须由 **Listing 实际尺寸 ÷ 成人/参照物真实尺寸** 换算得出，并写入 `[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]` 块。
- Listing 尺寸未知时：**禁止编造数字、禁止使用人物/家具/门窗做比例参照**；改用中性无参照构图，并标注 `⚠ 待核对 Listing 尺寸`。
- 详细换算表、透视锁、数量锁、2D 平面锁与画后复测方法见 `tiktok-us-size-fidelity-2026-12.md`。

### 红线 3 · 欺诈性 AI 合成内容（限流 / 0 播放 / 扣 8 分）
- ❌ AI 渲染乱码英文、无意义拼写、畸变字符
- ❌ AI 生成虚假促销角标（假 `$0.99`、假折扣横幅、假倒计时气泡）
- ❌ **遮挡右下角官方交互区（Orange Basket）**——严禁任何字幕、图标、手势压在右下角

### 红线 4 · 绝对化功效与虚假宣称（扣 8–24 分）
| 类型 | 禁用表达 |
|---|---|
| 绝对安全 | `100% theft-proof`, `impossible to steal`, `guarantees zero break-ins` |
| 绝对材质 | `unbreakable`, `indestructible`, `military-grade armor`, `lasts forever` |
| 极限功效 | `instant cold in 1 second`, `cools 50 degrees instantly` |
| 医疗根治 | `cures pain permanently`, `eliminates inflammation`, `medical-grade therapy` |
| 虚假紧迫 | `Factory bankrupt`, `Selling for $1 today only`, `TikTok pays 95%` |

### 附加红线 · 第三方知识产权（扣 8–16 分）
- ❌ 特写汽车品牌 Logo（Tesla / Ford / BMW / Mercedes / Toyota）
- ❌ 特写数码品牌 Logo（Apple / Samsung）
- ❌ 奢侈品、动漫 IP、潮牌大牌无授权露标

**处理方式：一律中性化描述。**
`an American pickup truck` / `a compact modern SUV` / `a common household laptop` / `a standard smartphone`。

---

## 二、正向白名单（合法且算法加权，不要过度保守）

防违规不能把画面做成死板广告，以下结构是官方认可并推荐的。

### 白名单 1 · 未成年人参与的唯一合规结构

适用品类：母婴用品、儿童玩具、童装童鞋。

**「成人主导 + 儿童被动试用」四要素：**

| 位置 | 内容 |
|---|---|
| 画面前景 | 25–40 岁成年人（宝妈/奶爸）手持商品，面对镜头或第一人称自然解说 |
| 画面背景/中景 | 儿童在旁边自然玩耍、试穿、佩戴，**不直视镜头，不背书不推销** |
| 声音轨道 | **100% 成年人自然嗓音**配音或现场同期声 |
| 出镜比例 | 儿童单独画面 **≤ 全片 20%**，且绝不独立主导 |

标准注入句：
```text
The adult presenter (late twenties to early forties) stands in the foreground holding the product and speaks directly to camera with a warm natural American adult voice. A young child plays quietly in the soft-focus background, never looking at the lens, never speaking, never presenting the product, occupying well under twenty percent of the frame time.
```

### 白名单 2 · 商品展示 1:1 物理真实感
- **真实人体比例**：手持时手指与产品边缘接触自然，比例与实物 1:1，不用广角夸大
- **真实生活切片交互**：
  - 家居类 → 真实沙发、地毯、玄关完成开箱、安装、抚摸材质、折叠收纳
  - 厨房/3C 类 → 真实插电、按键、指示灯微弱亮起、运转微振动
  - 服饰类 → 真实面料褶皱、垂坠感、走动时动态拉伸

### 白名单 3 · 合规口播句式（主观体验替代客观断言）

| ❌ 禁用（客观绝对） | ✅ 推荐（主观真实体验） |
|---|---|
| This blanket is oversized and huge. | This fits across my lap comfortably. |
| 100% leak-proof forever. | Kept everything dry on our two-hour drive. |
| Best quality on the market. | Honestly didn't expect this quality for a daily household item. |
| Cures back pain permanently. | Made my back feel less stiff after a long day of sitting. |

标准句式库（直接可用）：
```text
"In my personal routine, this made packing so much easier."
"The fabric feels noticeably thick and soft to the touch."
"Keeps my backseat organized without taking up extra space."
"Honestly didn't expect this quality for a daily household item."
```

### 白名单 4 · AIGC 披露准则
- 允许使用 AI 生成或实拍增强，但**发布时必须勾选 "AI-generated content" 标签**
- 画面必须追求 100% 真实原生摄影质感：iPhone 原生、自然光、弱噪点、真实皮肤毛孔
- 交付时固定提醒用户勾选标签

---

## 三、隐形限流因素（不扣分但杀流量）

| 现象 | 算法后果 | 提示词防御写法 |
|---|---|---|
| **蜡像假人 / 恐怖谷** | 额头镜面反光、磨皮过度、眼球呆滞不眨眼 → 自动降权 | 写 `matte natural skin texture with visible pores, faint forehead sheen from real body heat, natural blinking` |
| **肢体畸变 / 第三只手** | 三条手臂、悬浮手指、手掌正反错乱 → 入劣质内容池禁投流 | 写 `exactly two natural human hands, one left and one right, five fingers each, no extra limbs` |
| **动态穿模 / 物体融化** | 手指穿透瓶身、管子与地面融合、盒子像橡皮泥变形 | 写接触面分界 + 刚体形态锁 |
| **纯 PPT 幻灯片** | 3 张白底图加动效转场 → 极度降权 | 必须真实动态交互连贯实拍 |

---

## 四、类目特殊准入细则

### 美妆个护（Beauty & Personal Care）
- ❌ 禁："7天祛斑"、"永久除皱"、`100% chemical-free`、`pure natural zero irritation`
- ❌ 禁：滤镜制造夸张前后对比（前调黑后调亮磨皮）
- ✅ 允许：展示乳霜延展性、吸收质感、上妆服帖度、真实肤质变化

### 保健补剂（Health Supplements）
- ❌ 禁：治疗、诊断、预防任何疾病（无 FDA 认证声明）；快速减肥、不运动暴瘦
- ✅ 允许：日常健康习惯配合、口感风味、独立便携包装

### 汽车用品（Auto Accessories）
- ❌ 禁：露出车厂车标；"100%防盗"、"永不损坏"
- ✅ 允许：`an American pickup truck`、`a compact modern SUV`；展示物理防撬阻力、遮阳隔热真实体感

### 节日装饰与玩具（Holiday Decor & Toys）
- ❌ 禁：独留幼儿出镜推广；`Oversized` 等虚标尺寸词
- ✅ 允许：年轻父母人设展示悬挂、点亮、收纳过程，强调家庭温馨

---

## 五、五大代码级防火墙（每条美区提示词强制注入）

### 防火墙 1 · 人设年龄与主导者硬锁（Persona Hard-Lock）
主角必须声明为 `25-42 year old adult creator / mother / father`。

有儿童参与时强制注入：
```text
The adult presenter leads all demonstrations in the foreground. A child appears only in the soft-focus background playing quietly, never looking at the lens, never speaking, never presenting the product.
```

### 防火墙 2 · 客观度量与防夸张词汇清洗（Size & Claim Purge）
正则过滤词库：
```regex
/\b(oversized|extra-large|extra large|giant|huge|massive|jumbo|enormous|gigantic|life-size|full-size|king-size|xxl|xl|super-size|100%|cure|cures|indestructible|unbreakable|bankrupt|cheapest|best|guaranteed|forever|miracle)\b/gi
```
**不再自动替换成随意的「lap scale / tabletop footprint / forearm length」**（这类锚点若未经 Listing 尺寸换算，仍会构成虚假比例）。
替换原则：
- 删除所有主观尺寸词；
- 只用 `[Listing Spec Lock]` 中由真实尺寸换算出的 `Derived scale anchor`；
- 无法取得 Listing 尺寸时，使用 `neutral framing with no size reference object`（中性无参照构图），并标注待核对。

**透视/比例违规词库（正向段禁止，否定式除外）：**
`forced perspective, wide-angle distortion, fisheye, low-angle hero shot, foreground enlargement, close-up wide-angle, product appears larger, product appears smaller, looks bigger, looks smaller, exaggerated scale, exaggerated proportions, perspective trick`

### 防火墙 3 · 纯净原片指令注入（Clean Footage Directive）
每条美区提示词 L5 闸门强制追加：
```text
Clean raw camera footage, entirely free of on-screen text, no titles, no subtitles, no discount stickers, no floating price badges, no watermarks. Keep the lower-right corner completely clear and unobstructed for the TikTok Shop orange basket UI.
```

### 防火墙 4 · 真人实拍光学与解剖学约束（Realism & Hand Conservation）
```text
Shot on an Apple iPhone 17 Pro Max main wide camera, 9:16 vertical, native bt709 color profile, deep focus with natural phone auto-exposure, realistic skin pores and fine flyaway hair, soft natural room lighting. Exactly two natural human hands, one left and one right, five fingers each, zero anatomical distortion, zero extra limbs.
```

### 防火墙 5 · 成人台词与主观体验口播焊死（Adult Spoken Dialogue）
```text
[Voiceover]: Warm natural American adult female voice, conversational, no salesy shouting, sharing an everyday honest reaction. All narration, voiceover and on-camera speech is performed by an adult.
```

---

### 防火墙 6 · 社区准则与广告政策锁（Community & Ad Integrity Lock）
每条美区提示词必须新增：
```text
[Community & Ad Integrity Lock — December 2026]
All content complies with TikTok Community Guidelines and TikTok Advertising Policies. No deceptive, misleading or false claims; no fake before-and-after results; no guaranteed or permanent outcomes; no unrealistic performance; no fabricated reviews, endorsements or scarcity; no harmful, violent, hateful, sexually explicit or exploitative content; no misuse of minors; no unauthorized trademarks, celebrity likeness or private information.
All claims are limited to firsthand sensory experience grounded in the product's actual functions and the linked listing. No AI-filtered or composited fake results. Content is disclosed as AI-generated where applicable.
```
完整细则见 `tiktok-us-community-ad-2026-12.md`。

---

## 六、22 项交付前自检（任何一项 FAIL 禁止交付）

| # | 检查项 | FAIL 条件 |
|---|---|---|
| 01 | 主角年龄 | 核心演示者不是成年人（儿童独角戏） |
| 02 | 配音属性 | 台词声音不是成年人音色（儿童配音/萝莉音） |
| 03 | 尺寸词汇 | 未排除 Oversized / Extra-large / Giant / Huge / Massive |
| 04 | 挂车单一性 | 展示了非目标商品（卖树却特写投影灯） |
| 05 | 画面纯净度 | 未声明无字幕、无假价格角标、无水印 |
| 06 | 功效宣称 | 出现 100% / 根治 / 永不损坏 / unbreakable |
| 07 | 紧迫感合规 | 出现工厂破产、仅剩3件、Selling for $1 |
| 08 | 解剖学完整 | 未锁死左右两只手，存在多肢风险 |
| 09 | 皮肤光学 | 出现 glossy smooth skin / 蜡像塑料反光 |
| 10 | 品牌商标 | 特写 Tesla / Ford / Apple / Samsung 等 Logo |
| 11 | 小黄车安全 | 未预留右下角安全区 |
| 12 | 生活切片感 | 动作是死板广告摆拍而非自然生活使用 |
| **13** | **Listing 规格完整** | 未读取 Listing 标题/SKU/尺寸/数量/材质/颜色/附件，或凭空编造 |
| **14** | **比例锚点来源** | 使用肩/膝/腰/手掌/桌面/门框等锚点，但没有由 Listing 尺寸换算；或 Listing 未知仍写锚点 |
| **15** | **透视真实性** | 出现低角度仰拍、广角贴脸、鱼眼、强迫透视、前景放大、产品显大/显小 |
| **16** | **SKU/数量/套装** | 画面件数 ≠ Listing 数量；出现未列明颜色/型号/配件；展示不同尺寸样品 |
| **17** | **2D 平面真实** | 平面商品被做成 3D 浮雕/层叠/厚板/旋转出厚度 |
| **18** | **画后比例复测** | 首帧产品/成人像素高度比与 Listing 比例误差 > ±10% |
| **19** | **社区准则合规** | 出现暴力/仇恨/性暗示/危险行为/未成年人不当使用/隐私泄露/假冒背书；未写 `[Community & Ad Integrity Lock]` |
| **20** | **广告误导性内容合规** | 出现 before/after 造假、guaranteed/permanent/no side effects/instant results/works for everyone、假评论假背书假稀缺/假倒计时、夸大功效、AI 伪造效果 |
| **21** | **商品形态因子** | Listing 写 flat/2D/flat balloon/felt/kit，却被生成为 full standing / standing assembled / freestanding / 3D volumetric；或缺 `Product form factor` |
| **22** | **防超大构型与比例换算** | 缺 `Scale Guard` / `Presenter height`；`Derived scale anchor` 比例与 `Listing 高度 ÷ Presenter height` 误差 > ±15%；仍出现 oversized/放大透视 |

---

## 七、美区提示词强制首尾模板

### 头部（放在提示词最前）
```text
[TikTok Shop US Compliance Lock — December 2026 · Size Fidelity Edition]
Adult presenter only: a 25-42 year old American creator leads every demonstration and delivers all spoken dialogue in a warm natural American adult voice. If a child appears at all, the child stays in the soft-focus background, never addressing the lens, never speaking, occupying well under twenty percent of frame time.
Single-product fidelity: only the linked listing product appears in frame, in the exact listed variant and quantity. This product's proportions, colors, closures, material and included accessories strictly reflect the linked TikTok Shop listing.
True-to-listing sizing only: all scale and proportion must be derived from the linked listing's actual dimensions. Never use composition, perspective, labels or reference objects to make the product look larger, taller, thicker, smaller or lighter than listed.
[Community & Ad Integrity Lock — December 2026]
All content complies with TikTok Community Guidelines and TikTok Advertising Policies. No deceptive, misleading or false claims; no fake before-and-after results; no guaranteed or permanent outcomes; no unrealistic performance; no fabricated reviews, endorsements or scarcity; no harmful, violent, hateful, sexually explicit or exploitative content; no misuse of minors; no unauthorized trademarks, celebrity likeness or private information.
All claims are limited to firsthand sensory experience grounded in the product's actual functions and the linked listing. No AI-filtered or composited fake results. Content is disclosed as AI-generated where applicable.
[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]
Linked listing: {exact listing title} | SKU variant: {exact SKU} | Product form factor: {2D flat sheet | flat balloon | 3D dimensional | 3D assembled | kit} | Presenter height: {adult height in cm — for scale math only} | Listed dimensions: {exact dimensions from listing — metadata only, never render as on-screen text or speak aloud} | Listed pack count: {exact count} | Listed material: {material} | Listed color: {color} | Listed accessories: {exact included accessories}.
Proportion Truth: the product's rendered size, height, width, thickness and capacity must exactly match the linked listing's stated dimensions. Derived scale anchor: {only if listing dimensions are known — spec-derived truthful anchor; if unknown write "neutral framing with no size reference object"}. Product and reference object share the same depth plane.
Perspective Lock: eye-level camera at a natural standing distance; no low-angle hero shot, no wide-angle distortion, no fisheye, no forced perspective, no foreground enlargement; product and any reference object share the same depth plane; no zoom that changes apparent product size.
Quantity & Variant Lock: exactly {listed count} unit(s) of {listed variant}; no extra units, no unlisted colors, no unlisted accessories, no different size sample.
2D Flatness Lock (if product is flat/2D): the product stays flat, thin and planar; no fake 3D relief, no embossed texture, no raised layers, no popped-out thickness, no rotation that invents depth.
Scale Guard: never present the product larger than the listed dimensions; do not show a flat/2D listing as a full standing 3D assembled item; product height must not exceed the listed height; camera distance and perspective must not make it appear taller, wider or thicker.
Form Factor Lock: {if 2D flat sheet: one flat single-layer sheet only, stays flat and planar in every frame; if flat balloon: one flat single-layer foil balloon with thin inflated film, never a full standing assembled tree and never a 3D volumetric tree; if 3D: maintain the exact listed 3D geometry; never convert between 2D and 3D forms}
```

### 尾部（L5 闸门末尾）
```text
Listing Compliance Note: Proportions, colors, components and materials strictly reflect the linked TikTok Shop listing.
Clean Footage: entirely free of on-screen text, subtitles, discount stickers, floating price badges and watermarks. Lower-right corner kept completely clear for the TikTok Shop orange basket.
Anatomical Integrity: exactly two natural human hands, one left and one right, five fingers each, zero extra limbs, zero anatomical distortion.
Restrictions: solo minor presenting, child voiceover, child endorsing the product, oversized, extra-large, giant, huge, massive, jumbo, life-size, full-size, king-size, xl, xxl, 100%, unbreakable, indestructible, cures, guaranteed, forever, cheapest, factory bankrupt, on-screen text, subtitles, price stickers, countdown bubbles, lower-right corner obstruction, brand logos of Tesla, Ford, Toyota, BMW, Mercedes, Apple, Samsung, glossy plastic skin, waxy forehead sheen, third hand, extra fingers, product morphing, different product category, numeric size labels, specific prices, forced perspective, wide-angle distortion, fisheye, low-angle hero shot, foreground enlargement, close-up wide-angle, product appears larger than listing, product appears smaller than listing, extra units beyond listed pack count, unlisted variant, unlisted accessories, fake 3D relief, embossed texture, raised layers, popped-out thickness, rotating 2D product as 3D.
```

---

## 八、与旧版美区规则的差异（迁移说明）

| 项目 | 旧版（v13 及以前） | 新版（2026-12 合规架构） |
|---|---|---|
| 未成年人 | 没写，甚至有儿童独角戏案例 | **绝对硬锁**：成人主导，儿童仅软焦背景，成人配音 |
| 夸大词 | 只禁 best/100%/guaranteed | **新增** oversized / extra-large / giant / huge / massive |
| 画面文字 | 禁字幕价签 | **新增** 右下角小黄车安全区硬性留白 |
| 品牌商标 | 没写 | **新增** 车标/数码 Logo 必须中性化 |
| 人设年龄 | 模糊 | **锁定 25–42 岁成年人** |
| 解剖学 | 提第三只手 | **升级为左右各一、五指的确定性约束** |
| 正向白名单 | 无 | **新增** 母婴/节日类合法结构、主观口播句式库 |
| 自检项 | 26 项通用 | **12 项美区专有 Pre-Flight + 6 项尺寸真实性硬检 + 2 项社区准则/广告政策 + 2 项形态因子/防超大构型 = 22 项** |
| **尺寸真实性（2026-12-20）** | 只禁数字尺寸与 oversized，仍用随意的人体/家居锚点 | **新增 Listing Spec Lock + 真值比例换算 + 透视锁 + SKU/数量锁 + 2D 平面锁 + 画后复测；旧「human/household anchors」写法作废** |
