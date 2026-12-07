# 全类目电商一致性与实拍质感写死协议（v8.0 全类目通用大师版）

> 本协议基于海量真实电商带货视频与汽车工具灯、气球组装树、美妆香水、毛毡树等跨品类翻车病理逐帧复盘而成。
> 解决的核心痛点：**换品类立刻外观突变、装配件变成抽象怪物、切镜头/换场景身份漂移、平台 Mismatch 扣分。**

---

## 一、全类目通用写死底层协议（任何品类 100% 强制执行）

### 协议 0：反通用先验劫持与负向排除锁（Anti-Category-Prior Hijack）★★★ 换品类核心
- **病理**：当你在提示词写品类词（如 `work light` / `balloon tree`）时，Muse 会优先激活模型预训练集里最泛滥的通用视觉先验（如修车默认画成大排横梁灯或粗手电筒；气球树默认画成光柱套游泳圈），直接无视你的参考图！
- **写死规则**：
  1. **L2 正向段物理别名重定义**：禁止仅用品类大词，必须拆解出其独特的物理结构定义（如将工作灯定义为 `a slim portable magnetic COB wand light with twin red cylindrical handles and rotatable twin-disc magnetic feet`；将气球树定义为 `a solid conical Christmas tree composed of tightly cascading tiers of pointed emerald-green foil balloon leaves stacked closely from floor to top`）。
  2. **L5 闸门显式负向封杀该品类的通用竞品/变形形态**：在末尾 Restrictions 里，逐一点名模型最爱脑补的通用替代物（如工作灯必须封杀 `no overhead crossbar lamp, no ceiling light fixture, no thick round tactical flashlight, no fluorescent tube`；气球树必须封杀 `no inflatable swim rings, no tire shapes, no bare pole gaps between layers, no twisted balloon animals`）。

---

### 协议 1：双锁一致性契约（Character & Product Contract）

#### 1.1 产品物理不变量（Product Invariants）：
必须从参考图提取 5 项并写死在提示词中：
1. `材质透光与表面质感`：如透明琥珀色玻璃 / 哑光无纺毛毡 / 金属高光祖母绿铝箔（glossy metallic emerald-green foil）/ 黑色磨砂工程塑料配红色握柄。
2. `本体 3D 几何形状与轮廓`：外轮廓究竟是长条圆柱棒、四层扇形墙贴、还是实心饱满圆锥体。
3. `颜色分区与边界`：明确各部位色彩，如两端红色、中间黑色、正面黄色长条灯板。
4. `附属组件白名单（Whitelist）`：只写参考图里有的配件，未列入者 100% 视为禁止脑补。
5. `解剖相对比例（零数字尺寸）`：用人手握持（如“一手可握”、“前臂长度”）或家居参照物（如“与两层茶几同高”、“占单人沙发靠背一半”）描述大小，**严禁出现任何 cm / inch / " / ft / mm / ml / oz 数字**。
6. `唯一文字白名单锁`：产品自带标签文字写清朝向（如“正面矩形标签始终朝镜头且正立”），未点名者排除。

#### 1.2 协议 1B：3D 几何装配密度与轮廓锁（Assembly Density & Silhouette Lock）★ 治组装件变形
- **适用**：气球树、积木、折叠架、带挂饰圣诞树等由多个部件拼装或层叠的产品。
- **写死语法**：必须显式声明组件间的咬合方式与密度：`The tiers of pointed foil leaves cascade downward and tightly overlap each other with ZERO vertical gaps between layers, completely concealing and encasing any inner central column or pole from top star to bottom base, maintaining a solid, full, dense Christmas tree silhouette throughout.`

#### 1.3 协议 1C：跨分镜单实例守恒锁（Cross-Cut Object Permanence Lock）★ 治切镜头换产品
- **病理**：在 20 秒多镜头或带机位推进的视频中，一旦镜头切换（Cut / Pan），模型在下一帧会重新采样，导致产品外观、型号或安装位置突变（如远景是手电，特写变吊灯）。
- **写死语法**：每逢镜头切换必须前置声明：`Every shot, cut, and angle change features the EXACT SAME physical unit of [Product Description]. When the camera transitions from wide shot to close-up, the product remains identical in shape, color distribution, and mounting, NEVER replaced by another tool or model.`

#### 1.4 协议 1D：发光凹槽与机械外壳硬边界锁（Emissive Inset & Housing Boundary Lock）★★★ 治发光类产品外壳消失
- **病理**：针对工作灯、手电、屏幕、灯条等发光产品，模型在点亮时会产生“漫射光团膨胀先验”，强光直接吞噬黑色外壳、把手和关节，使产品退化为一根纯白色的“日光荧光灯管”！
- **写死语法**：必须明确发光体只存在于机身正面的凹槽内，外壳轮廓永远不透明：`The white/yellow light is emitted ONLY from the flat rectangular COB strip recessed inside the front matte black plastic casing. While bright directional light illuminates the car engine bay, the hard, opaque matte black plastic borders of the wand body and the vibrant red cylindrical handles at both ends remain 100% visible with sharp, defined physical edges, completely untouched and NEVER washed out or engulfed by glare. It never turns into a bare white fluorescent tube.`

#### 1.5 协议 1E：机械折叠与活动关节定态锁（Mechanical Joint Stance Lock）★★★ 治折叠/旋转件被抹平
- **病理**：对于有 90° 旋转脚、折叠臂、活动关节的五金工具或车载支架，若未锁死姿态，模型无法理解铰链动力学，会直接抹去活动关节，退化成两个死塑料套块！
- **写死语法**：必须锁定当前工作状态下的唯一机械折叠姿态：`The dual-disc magnetic base feet at both ends are rigidly folded at a fixed 90-degree right angle, mechanically locking their flat magnetic discs flush against the dark car steel frame. The hinges maintain this precise 90-degree bend throughout all motion, never flattening into a straight line and never detaching.`

#### 1.6 协议 1F：三段式几何与色彩比例冻结锁（Tri-Zone Proportion Freeze）
- **写死语法**：写死产品各色彩分区的长宽比例与顺序（如“中间 60% 为细长圆柱哑光黑工程塑料外壳，正面凹嵌长条黄色 COB 发光板与小屏幕；两端各 20% 为圆柱形亮红握把套管；两端最外端为黑色 90 度旋转折叠双圆磁铁脚”），严禁模型颠倒配色。

---

### 协议 V：全类目成品态唯一准则与连续鱼鳞咬合锁（Finished Assembled State & Shingle Lock）★★★ 彻底解决气球树变游泳圈、家具变板材

#### V1. 全类目参考图【成品态唯一准则】（Finished State Exclusivity）
- **致命病理**：
  在生成气球树视频时，若传入了带 8 个圆环气球叶片的零件拆解白底图（如 `主图-02.jpg`）或带打气筒插进气嘴的说明图（如 `主图-05.jpg`），Muse 会直接提取未组装的中空环状特征，并在生成视频时强行在树身上画出**“巨大的充气游泳圈或汽车内胎”**！
- **写死规则**：
  1. **所有输入参考图（最高 4 张，最低 2 张）必须 100% 为【已经完全充气/组装完毕的完整成品形态】（如 `主图-03` 门廊实拍、`主图-06` 卖场实拍）！**
  2. **严禁在视频生成任务中传入零件拆解图、白底爆炸图、充气扁平皮囊图、工具配件图！** 如需说明组装简易，必须在提示词用台词口播说明，画面绝不能出现未组装零件！

#### V2. 连续鱼鳞向下咬合锁（Conical Shingle Overlap Lock）
- **写死语法**：
  禁止使用 `rings`（圆环）、`stacked layers`（层叠柱）等词汇，防止模型画成游泳圈串糖葫芦！
  必须统一定义为：`A solid, full-bodied conical Christmas tree composed of dense, pointed, downward-sloping emerald-green metallic foil foliage shingles that tightly overlap like fish scales from the gold top star all the way to the floor, completely encasing and concealing any inner support, forming a dense solid cone with ZERO circular swim-ring bulges, ZERO horizontal doughnut shapes, and ZERO hollow gaps.`

#### V3. 镜头语言运镜与剧情推进锁（Cinematic Motion & Narrative Flow）
- **运镜规整**：从客厅暖光全景（Master Shot）起始，平滑慢速推进（Smooth Forward Dolly/Track）至 45° 侧前方中景，镜头带有真实 iPhone 手持轻微呼吸感，杜绝生硬乱切机位。
- **互动剧情**：人物（如 3 岁金发男孩）进行轻柔触碰或围绕树身欣赏，树身保持稳固立地，铝箔叶片产生轻微清脆的物理反光微动。

#### E1. 多图输入（2–4 张）法定职责层级
- **痛点病理**：
  若同时传 4 张不同角度或带有放大的图片，Muse 模型无法进行 3D CAD 级装配，而是把 4 张图的视觉特征在特征空间做平均。例如图 1 是正面黄色长发光条，图 3 是背面黑色凹槽，模型平均后在视频里就会生成“一条被黑色块切成上下两截的发光条”！
- **写死规则**：
  1. **Image 1 必须是【唯一全局 3D 轮廓图】（白底或纯净背景，包含产品最完整的色彩与整体轮廓）**，享有 100% 几何与配色法定基准。
  2. **Image 2–4 只能是【同形态的辅助细节补充】（最多支持 4 张，最低支持 2 张）**。绝对禁止传入被局部放大失真的特写，绝不能与 Image 1 的宏观长宽比产生冲突！
  3. 提示词第一句必须写死主从关系：`[Primary Visual Anchor: @Image1 is the sole canonical reference for overall geometry, colors, and proportions. @Image2-@Image4 are strictly secondary references for surface finish and cannot alter the shape of @Image1.]`

#### E2. 单实例绝对排他锁（Absolute Single-Instance Exclusivity）★★★ 终结产品自我复制
- **痛点病理**：
  在多场景或切镜头视频中（如从车头切到后备箱），模型经常会“在后备箱天花板凭空新生成一根横梁灯，而在工人手边又掉落一根手电筒”，一个产品分裂成两个！
- **写死规则**：
  1. 提示词中明确：`There is strictly and solely ONE SINGLE physical [Product Name] in the entire environment. The actor brings this exact same unit from scene A to scene B. NEVER spawn a second light, NEVER generate an overhead ceiling crossbar fixture, NEVER leave a duplicate duplicate on the floor or in bags.`
  2. 限制清单明确封杀：`duplicate products, multiple units, second tool, overhead crossbar light, ceiling fixtures.`

#### E3. 高内聚宏观块面法则（High-Cohesion Macro-Block Principle）★★★ 向毛毡树成功看齐
- **痛点病理**：
  写得越繁琐，模型越容易顾此失彼。毛毡树之所以 100% 成功，是因为抓住了“绿色4层扇形布 + 黄星 + 棕树干”三大块面。
- **写死规则**：
  任何品类必须归纳提炼为 **3 个不可分割的宏观视觉大块**：
  - 块 1【几何外轮廓与比例】：如直棒（10:1 细长比）/ 圆锥体 / 扁平墙贴。
  - 块 2【主功能识别面】：如正面一整条连续未被截断的黄色发光条 / 正面不变量标签。
  - 块 3【配色与端头分界】：如两端鲜红手柄包裹，黑色工程塑料机身。
  微观螺钉、电量屏幕微小字符不要过度展开，交给模型自适应渲染。

#### U1. 宏观轮廓绝对统治，严禁微观部件词注意力溢出（Macro-Silhouette Dominance）
- **致命病理**：
  在生成细长工作灯时，如果在正向提示词中反复强调“dual-disc magnetic feet（双圆磁铁盘）”，扩散模型的 Cross-Attention 会把大量权重分配给“圆盘”，在图像两端画出巨大的圆形底盘，直接把原本 10:1 纤细长棒画成了**哑铃、杠铃或千斤顶**！
- **写死规则**：
  1. 必须优先用最简单直观的宏观几何词死磕外形：`a straight, slender, elongated cylindrical wand with a strict 10-to-1 aspect ratio, perfectly straight like a baton or light stick, exactly matching the overall silhouette of @Image1.`
  2. 严禁在正向段对微观铰链、小螺栓、小磁铁圆片做过度复杂的文字放大，两端统一收敛定义为：`compact black end caps`，严禁让模型把紧凑的端帽理解成巨大轮子！

#### U2. 唯一就绪定态法则，严禁空中做机械变形交互（Ready-Stance Lock - Zero Articulation）
- **核心逻辑（毛毡树和香水为什么稳？）**：
  - **毛毡树**：贴在墙上一动不动，小孩只贴挂件，**树自身形状绝不发生物理变化**！
  - **香水**：稳握在手里，盖子绝不拆开，只倾斜反射光线，**瓶子自身绝不发生物理变化**！
  - **工作灯崩盘的原因**：提示词试图让它在 10 秒内在空中“从直变折、旋转磁铁、寻找吸附”。扩散模型没有 3D 动力学骨骼，空中变形必导致整体坍塌！
- **写死规则**：
  任何产品在进入单段 10 秒视频时，必须处于**唯一的、已经准备好的工作形态**：
  - **展示镜头**：产品保持完全笔直状态，由人物手持正面水平展示；
  - **工作镜头**：产品开场就**已经牢固水平吸附在金属车架横梁上**，发出明亮定向光芒，人物双手在光照区域内进行正常的修理或拿取工具动作，**产品自身在全片中零位移、零物理形变**！

#### U3. 正交清晰展示机位锁（Canonical View Angle Lock）
- 严禁从端头正对着镜头的极端轴向视角拍摄（会造成透视缩聚形变），必须保持 45° 侧前方或正侧面中景拍摄，使产品的长条棒状比例、黑红色彩分区与黄色凹槽 COB 板在画面中一览无余。

#### M1. 主参考图绝对统治法则（Master Reference Absolute Dominance）
- **病理**：当传入多张参考图（如全貌图 + 局部底座特写 + 背面折叠图）时，扩散模型的 Vision-Encoder 会发生“特征平均污染与部件缝合”。模型无法自动理解“图 1 是全貌，图 4 只是脚”，会误把图 4 特写放大，缝合成一个怪胎产品（如把底座做成了手电头发光体）！
- **写死规则**：
  1. 提示词第一段必须明确声明：`[Primary Visual Anchor: @Image1 is the SOLE canonical product reference for overall 3D geometry, form factor, colors, and proportions. @Image2, @Image3, @Image4 are strictly secondary auxiliary detail views for mounting hinges and magnets, and must NEVER replace, morph, or override the overall form factor of @Image1.]`
  2. 严禁让辅助特写图争夺产品主形态。

#### M2. 首帧（0.0s）像素级图钉锁（First-Frame Anchor Lock）
- **写死规则**：
  视频在 0.0 秒开场第一毫秒，产品外貌必须与主参考图 1 在形态、黑红三段式比例、黄色 COB 凹槽发光面上 100% 对应，严禁从模型想象中随机采样新工具。

#### M3. 多段拼接（20s/30s）全状态遗传链（Multi-Segment Invariant Inheritance Chain）
- **病理**：20 秒或 30 秒多段（2×10s / 3×10s）视频在分段生成时，后一段如果缺少显式继承约束，模型会在交界处重新随机采样，造成产品在第 11 秒或第 21 秒发生“二次改变”、“三次改变”！
- **写死规则**：
  后续每一段（Part 2 / Part 3）的开头必须写死继承声明：
  `[Segment Continuity: This is Part 2 continuing directly from Part 1. The product, character, wardrobe, and scene remain 100% physically identical to Part 1, strictly inheriting the exact same physical unit of @Image1. ZERO re-sampling, ZERO model changes across cuts.]`
  正向 L2 主体锁段落必须整段逐字复用，一个字都不改！

---

### 协议 2：跨场景人物绝对身份证（Immutable Persona Passport）★ 治换场景变脸

当带货脚本包含剧情推进（如从客厅切换到小院、从小院切到车库、或从第三人称切到手持 POV）时，必须构建不可变人物身份证：
1. **面部与生理锚点**：年龄段、发型与固定发饰（如棕色杂乱盘发配玳瑁色抓夹）、固定耳饰、自然微表情（眨眼/轻微点头，禁夸张大笑与瞪眼）。
2. **绝对衣着与穿戴纹理（跨场景不可变）**：无论场景如何变动，人物全身衣着（如“芥末黄棉质卫衣带真实褶皱 + 深灰色纯棉长裤”）全程锁定不变，防止一转场演员衣服和人种被全部重置。
3. **神态纪律**：只做日常交流级微表情，单段最多 1 次表情变化。

---

### 协议 3：三层动作安全分级（防穿模与第三只手）

- **Tier 1（持续微动 · 默认层）**：呼吸起伏、自然眨眼、轻微点头、手机自拍臂的 1cm 轻微晃动、发丝微动。
- **Tier 2（唯一受控主动作 · 限 1 个）**：手指稳稳捏住/托住产品向镜头前倾、用食指轻触某按键或表面、单手将挂饰按平。
- **Tier 3（高危禁止动作 · 默认封杀）**：**严禁在单段 10 秒内做“拔盖+喷洒+盖回”或“两只手交叠抓捏同一小件”！** 复杂交互必须拆分镜头。

---

### 协议 4：真实视频蒸馏光学模型（Apple iPhone 17 Pro Max 原生质感）

- **原生色彩与色彩空间（bt709）**：深景深全画面清晰，自然手机自动曝光（高光允许自然微过曝，暗部保留真实传感器底噪）。
- **动态微糊（Real Motion Softness）**：手持轻微呼吸晃动与快速移动时的自然快门微糊，拒绝 AI 逐帧超锐化塑料感。
- **严禁**：`cinematic, bokeh, 8k, studio lighting, color grading`。

---

### 协议 5：T1–T5 全类目外观冻结自适应槽位

| 档位 | 涵盖品类 | 强制交互与外观语法（写死在提示词中） |
|---|---|---|
| **T1 微型/精巧件** | 口红、眼影、耳机、饰品、毛毡单片挂饰 | 单手拇指+食指捏外缘（Pinch Grip）；禁止双手叠抓同一小件；薄片件加“3mm 刚体不融化锁” |
| **T2 瓶罐/纤细长条手持件** | **便携式磁吸工作灯**、香水、水杯、防晒、吹风机 | **单手五指稳握红色手柄段（绝不遮挡正面长条凹槽黄色 COB 板/标签）**；单段 10s 内禁止高危拆装；正面结构始终朝镜头；手持长度约为前臂一半；**发光时严格锁定凹槽内发光，黑色磨砂塑料外壳与红色握柄绝不被强光吞噬；两端折叠磁铁脚写死 90° 展开定态锁** |
| **T3 柔软/织物/折叠件** | 针织玫瑰毯、四件套、毛衣、收纳袋 | 展开比例参照家居物体（床沿/沙发靠背）；禁止边缘花朵/流苏数量变化；手部指尖贴合织物纹理 |
| **T4 组装结构/立体悬挂件** | **立体气球组装圣诞树**、毛毡墙贴树、落地灯、晾衣架 | **层叠叶片垂直零缝隙、紧密包覆隐藏中心支架**；整体实心饱满轮廓；高度约到站立儿童肩膀或胸前；全貌留白构图锁 |
| **T5 车载/家电/固定件** | 车载水杯架、引擎盖磁吸吸附、空气炸锅、显示器 | **产品底座/磁铁 100% 紧密贴合固定面，本体零位移**，只演示单手放入/按键的物理反馈 |

---

## 二、双平台 2026/Q4 最新电商合规红线与防 Mismatch 规范

### 1. TikTok Shop 美区（US Market）防扣 8 分红线：
- **SNAD / Product Details Mismatch（核心处罚项）**：
  - 严厉打击“视觉尺寸夸大”与“参数不一致”：视频严禁出现任何具体数字尺寸（如 51"、130cm、32PCS），所有大小严格对标真实人体比例（例如树高到小孩胸口、灯管长如小臂）。
  - 必须嵌入 Listing 一致性声明：`Visual proportions, colors, and physical components strictly reflect the linked TikTok Shop listing.`
- **禁止绝对化承诺与虚假促销**：禁止 `best`, `100%`, `guaranteed`, `cheapest`, `only $xx`。
- **纯英文与地道口播**：100% 纯英文提示词 + 北美本地人设 + 地道美式英语（或美西语）口播，零中文。

### 2. 中国抖音电商（Douyin CN Market）合规红线：
- **新广告法极限词绝对清零**：禁“第一、全网销冠、绝对不掉、顶级、永久、100%”。
- **禁止价格欺诈与虚假促销**：不写具体价格数字与秒杀诱导。
- **纯中文与普通话/方言**：100% 纯中文提示词 + 中国本土人设 + 接地气大白话，零英文串台。

---

## 三、全网爆款 0–3s 黄金钩子原型库（H1–H4 剧情注入）

1. **H1 痛点反差/意外困境（Crisis / Pain Hook）**：
   - 0.0s 一开场孩子正在哭闹/抱怨没有好玩具，或者汽修工正对着一片漆黑的发动机舱皱眉叹气；第 1 秒产品立刻切入解决困境。
2. **H2 自嘲与反常识怀疑（Anti-Hype Confessional）**：
   - 创作者对着镜头坦白自己原本完全不相信这个小东西能解决问题（`"Honestly, I thought this DIY set would be total junk..."`），结果一用啪啪打脸。
3. **H3 反转剧情实证（Reverse Proof / Stress Test）**：
   - 一上来直接做破坏性或极限测试（用手猛扯魔术贴不掉毛、用强磁铁咔哒一声吸在引擎盖内侧稳固如焊死、气球树被孩子拍打纹丝不倒）。
4. **H4 场景与痛点对比（Before vs After Reality Check）**：
   - 镜头快速摇过传统落叶难清理的真松树或被电线缠绕的笨重插电灯，镜头一转切到干净整齐的墙面/磁吸即用的便携神器。
