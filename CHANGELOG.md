# 版本演进记录

本项目从「一个通用的 Muse 视频提示词流程」逐步演化为「电商带货一致性引擎」。以下是关键节点。

---

## v21.0.0-douyin-commerce-dialect · 2026-12-28

**补齐国内抖音电商规则 + 全类目同步 + 普通话/方言真人化口播**

### 规则来源（核对日期 2026-12-28）
- 抖音电商学习中心《创作者【严重违规营销】处置细则》（页面更新 2026-12-23）：承诺诱骗、严重价格虚假宣传、二次交易诱骗、营销炒退、违规公益捐赠。
- 抖音电商学习中心《商品信息发布规范》（2026-12-03 历史意见征集稿，非正式生效版本）：商品信息真实/完整/一致、标题/主图/详情/价格/SKU 要求。
- 抖音电商学习中心《商品价格管理规则》（2026-07-01）、《创作者【虚假宣传】处置细则》（2026-08-07）。
- 《中华人民共和国广告法》（2021-04-29 修正）、《电子商务法》《消费者权益保护法》《反不正当竞争法》《价格法》。
- 《人工智能生成合成内容标识办法》（国信办通字〔2025〕2号，2025-09-01 施行）。
- 完整链接与条款摘要见 `references/douyin-ecommerce-compliance-2026-12.md`。

### 新增/更新
- **新增 `references/douyin-ecommerce-compliance-2026-12.md`**：平台规则 + 中国法律双层；商品真实性、价格/促销、绝对化/功效、AI 内容标识、未成年人/隐私/人格权、受管制类目专项门禁。
- **新增 `references/dialogue.md` v21**：标准普通话 + 方言支持表（川渝/东北/粤语/河南/上海吴语/闽南/客家/湘语/赣语等）；方言口语写法 + 普通话对照；口播真人化规则与机器可检口径。
- **`references/douyin-vs-tiktok-rules.md`**：由 6 条简版红线升级为完整抖音合规摘要；保留双平台矩阵、钩子库、美区规则索引；明确未指定平台默认双版本输出。
- **`SKILL.md` v21**：新增第九组 31–34 条（抖音双层合规、CN 全类目商品规格锁、普通话/方言锁、口播真人化锁）；平台路由、交付物、工作流、文件地图同步更新。
- **`references/prompt-template.md`**：中文模板新增 `【商品规格锁】`、`【抖音电商合规锁】`、`【口播真人化锁】`；同步比例/形态/2D/重力锁。
- **`references/ecommerce-universal-engine.md`**：协议 8 扩展为抖音双层合规防火墙；`personal-defaults.md` 更新 CN 默认项。
- **`bin/validate_ecommerce_prompt.py`**：新增 `scan_douyin_compliance`；`--market cn` 硬检合规锁、商品规格、比例换算、形态因子、绝对化/医疗/功效、价格促销、虚假营销、受管制类目门禁、口播真人化、普通话/方言声明、方言普通话对照、口播句长、英文口播。
- **新增 `tests/test_validator_cn.py`**：13 项回归测试（含 CN + Muse2 组合用例）。
- **README**：升级 v21 展示、抖音规则/方言入门示例与测试命令。

### 测试结果
- 普通话自然口播正例：**0 错误**。
- 四川话 + 普通话对照正例：**0 错误**。
- 绝对化、医疗功效、价格违约、机械播音腔、超长句、英文口播、方言缺对照、受管制类目门禁缺失：**均被拦截**。
- 美区旧样例 `compact_muse2_us.txt`、`felt_tree_v18b_us.txt`：**仍 0 错误**。
- `python -m unittest discover -s tests -v`：**13/13 通过**。
- 边界：成片音频仍需人耳试听；交付固定写 `待终验：音频（台词/口音/环境音）`。

---

## v20.0.0-kkone-muse-params · 2026-12-26

**按 KK API 配置文档核对 Muse / Muse Video 2.0 参数 + 10000 字符提示词上限 + 模板压缩**

**核对来源**：`https://docs.kkone.vip/docs.html#muse-videos` 与 `GET https://docs.kkone.vip/api/models`（2026-12-26 抓取；能力资料更新于 2026-12-24）。

### 关键修正/补充
- `muse-video-2.0`：固定 720p；`duration` **1–60 秒整数，默认 5 秒，步长 1 秒**；6 种比例（新增官方 16:9/9:16/1:1/4:3/3:4/21:9）；图片 ≤20、视频 ≤5、音频 ≤5，**合计 ≤30**；单个参考素材 **≤40 MiB**、公网 URL；**prompt 最多 10000 字符**。
- `muse-video-2.0-edit`：必须原视频放 `videos[0]`；duration 为编辑后成片秒数 **4–30，默认 4**；prompt ≤10000 字符。
- `muse-video-2.0-extend`：必须原视频放 `videos[0]`；duration 为新增片段秒数 **4–30，默认 4**；prompt ≤10000 字符。
- 旧版两个 `muse` 不是同一参数集：
  - `muse（按秒计费）`（上游 `muse-2`）：**仅 10/20/30/40 秒**；最多 **4 张图片**，0 视频/0 音频；5 种比例（无 21:9）；文档未注明 prompt 上限。
  - `muse（按条计费）`（上游 `muse`）：**固定 10 秒**；图片/视频/音频各 ≤10，但**合计 ≤10**；5 种比例（无 21:9）；文档未注明 prompt 上限。
- 官方引用标签为 `@图片1`、`@视频1`、`@音频1`（按各自数组顺序）；首帧放 `images` 并在 prompt 明确 `@图片1 作为首帧`；编辑/续写原视频放 `videos[0]` 并用 `@视频1` 指代。
- 计费快照（仅记录）：Muse2 三款 `$0.7/秒`；`muse（按秒计费）` `$1.2/秒`；`muse（按条计费）` `$10/次`。以站点价格接口为准。

### 文件更新
- 新增 `references/kkone-muse-video-api.md`：完整模型参数表、字段规则、引用标签、旧版差异、计费快照。
- `references/muse-video-2.md`：更新模型路由、Generation Lock（新增 `API model`、`Prompt limit`、6 比例）、4.4 编辑/续写、旧版差异。
- `SKILL.md` 升级 **v20.0.0-kkone-muse-params**：模型路由改为真实提交编码；新增 edit/extend/旧版路由；rule 29/30 更新为 720p、10000 字符、分项素材上限、官方引用标签。
- `references/model-notes.md` 重写 v20：Muse2 三款 + 旧版 muse 两套参数集 + 10000 字符预算。
- `references/prompt-template.md`：Muse2 装配块更新（API model / 10000 字符 / 21:9 / edit/extend）；**美区通用模板从 10275 字符压缩到约 7549 字符**，为 Muse2 锁和 Reference Manifest 留出预算。
- `references/ecommerce-universal-engine.md` 协议 12 更新为官方参数；`personal-defaults.md` / `integration.md` 同步。
- `bin/validate_ecommerce_prompt.py` 升级 v20：
  - 自动识别 `muse-video-2.0` / `-edit` / `-extend`；
  - 校验 `API model`、Mode、720p、duration（标准 1–60，edit/extend 4–30）、`Images ≤20 / Videos ≤5 / Audio ≤5 / total ≤30`；
  - **校验 prompt 总长度 ≤10000 字符**；
  - 支持官方 `@图片/@视频/@音频` 引用并允许它们出现在英文美区提示词中（不算语种污染），同时兼容旧 `@Image/@Video/@Audio`；
  - 校验首帧 `@图片1` + `First-Frame Lock`、编辑/续写 `@视频1` + `videos[0]` 说明。

### 测试结果
- 由 v20 紧凑模板生成的 Muse2 多素材样例（2 图 + 1 视频 + 1 音频 = 4/30，10s，720p）：**7687 字符，0 错误**；
- Muse2 edit（8s）/ extend（6s）样例：**0 错误**；
- Prompt 长度 11688 字符：**拦截 [提示词超长]**；
- Duration 61s：**拦截**；
- Output resolution 1080P：**拦截**；
- Reference total 31/30：**拦截**；
- 首帧缺 First-Frame Lock / 多素材缺 Reference Manifest：**拦截**；
- 旧 v18 样例（无 Muse2 声明）仍通过。

---

## v19.0.0-muse-video-2 · 2026-12-26

**新增 Muse Video 2.0 模型支持（保留 Muse Video 1.0 兼容）**

- Muse Video 2.0 支持三种模式：
  - 文生视频（Text-to-Video）
  - 首帧图生视频（First-Frame Image-to-Video）
  - 多素材参考（Multi-Reference）：图片 + 视频 + 音频合计最多 30 个
- 输出固定 **720P**；单条时长 **1–60 秒** 可选；超过 60 秒必须拆段。
- 新增 `references/muse-video-2.md`：模型路由、Generation Lock、三模式骨架、Reference Manifest、Reference 角色铁律、时长节拍表、校验规则。
- `SKILL.md` 升级 **v19.0.0-muse-video-2**：
  - 默认路由 Muse Video 2.0；明确说 Muse Video 1.0 时走旧版兼容模式；
  - 新增第八组「Muse Video 2.0 模型能力锁」第 29/30 条；30 条铁律；
  - 交付物改为六块，新增 Generation Lock + Reference Manifest；
  - 调用示例更新为 Muse Video 2.0 多素材参考 / 首帧图生视频 / Muse Video 1.0 兼容。
- `references/model-notes.md` 重写为 Muse Video 1.0 / 2.0 双模型边界表：
  - 1.0：约 10 秒、仅图片参考、音频输入不支持（历史口径）；
  - 2.0：1–60 秒、图片/视频/音频多素材参考合计 ≤30、固定 720P。
- `references/prompt-template.md` 新增「零、Muse Video 2.0 模型装配」：Generation Lock、三模式、时长节拍；5L 标题升级 v19.0。
- `references/ecommerce-universal-engine.md` 新增协议 12（模型路由 / Generation Lock / 三模式 / 时长节拍）。
- `references/personal-defaults.md` 更新为 v19.0：默认 Muse Video 2.0、720P、1–60 秒，并清理旧版“零数字尺寸/人体家居参照”的过时表述。
- `references/integration.md` / `references/stitch-workflow.md` 更新：Muse2 >60s 才拆段；Muse1 仍按约 10 秒拆段。
- `bin/validate_ecommerce_prompt.py` 升级 v19：
  - 新增 `--model auto|muse1|muse2`；
  - 自动检测 `Muse Video 2.0` 并校验 `[Muse Video 2.0 Generation Lock]`；
  - 拦截非 720P、Duration 不在 1–60s、Reference manifest 总数 >30 / i+v+a 与 total 不符、Mode 非法、首帧缺 `@Image1` 或 `First-Frame Lock`、多素材缺 `[Reference Manifest — MUSE2]`、文生视频声明参考素材；
  - Muse Video 1.0 提示词不走 Muse2 检查，避免旧版误报。

### 测试结果
- Muse Video 2.0 多素材参考样例（2 图 + 1 视频 + 1 音频 = 4 / 30，30s，720P）：**0 错误**；
- Muse Video 2.0 文生视频样例（0 素材，60s，720P）：**0 错误**；
- Muse Video 2.0 首帧图生视频样例（@Image1 + First-Frame Lock，10s，720P）：**0 错误**；
- Duration 61s → **拦截** `[Muse2 时长错误]`；
- Output resolution 1080P → **拦截** `[Muse2 分辨率错误]`；
- Reference total 31 / 30 → **拦截** `[Muse2 参考素材超限]`；
- 首帧缺 First-Frame Lock → **拦截**；
- 多素材缺 Reference Manifest → **拦截**；
- `--model muse1` 强制校验 Muse2 提示词 → **拦截 [模型冲突]**；
- 旧 v18 提示词（无 Muse2 声明）仍可正常通过，保持向后兼容。

---

## v18.0.0-form-factor-guard · 2026-12-22

**商品形态因子锁 + 防超大构型 + 比例换算一致性校验**

**真实违规证据复盘（2026-12-19 ~ 2026-12-21，4 张 TikTok 违规截图）**
- 2026-12-19 12:29:57：Listing 为 `40.5" x 27.5" DIY felt Christmas tree kit`，视频被判定为 `oversized wall-mounted felt Christmas tree`。
- 2026-12-20 08:40:56：Listing 为 `51 inch flat Christmas tree balloon kit`，视频被判定为 `Oversized full standing assembled inflatable Christmas tree balloon`。
- 2026-12-21 09:02:49：Listing 为 `51 inch Christmas tree balloon kit`，视频被判定为 `Oversized inflatable Christmas tree balloon`。
- 2026-12-21 10:05:18：Listing 为 `51 inch Christmas Tree Balloon Kit`，视频被判定为 `Oversized assembled inflatable Christmas balloon tree`。
- 处罚均为 **-8 points**，视频 visibility reduction、removal of all video products、commission withdrawal suspended（约 60 天）。

**根因**
1. v17 只锁了比例锚点，没有锁商品形态：`flat ... kit` 被模型升级成 `full standing assembled 3D inflatable tree`。
2. 视频模型先验把“圣诞树”画成大型落地立体树，且参考词 `full standing / assembled / oversized` 会直接放大产品。
3. `Derived scale anchor` 仍可能被 LLM 照抄示例，而不是按实际 Listing 尺寸重新计算。
4. `Listed dimensions` 写 unknown 时只警告不拦截，仍有把未经核对的提示词拿去投放的风险。

**v18 修复**
- 新增 **协议 11G 形态因子锁**：`Product form factor` 必填：`2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit`；Listing 含 `flat/2D/sticker/poster/wall art/print/decal/felt` 必须归为 2D；flat listing 禁止 `full standing / standing assembled / freestanding / 3D standing / 3D volumetric tree`。
- 新增 **协议 11H 防超大构型锁**：必须写 `Scale Guard`；`Derived scale anchor` 必须与 `Listing 高度 ÷ Presenter height` 一致（误差 >15% 拦截）；Listing 尺寸缺失改为硬错误（禁止投放）。
- `Listing Spec Lock` 增加 `Product form factor`、`Presenter height`、`Scale Guard` 字段；美区、母婴模板与合规模板同步更新。
- `SKILL.md` 升级 **v18.0.0-form-factor-guard**，28 条铁律 / 七组；新增第 27/28 条。
- `bin/validate_ecommerce_prompt.py` 升级 v18：
  - 新增 `[形态因子缺失]`、`[Presenter height 缺失]`、`[Scale Guard 缺失]`、`[Listing 尺寸未提供 / 禁止投放]`、`[形态分类错误]`、`[2D/3D 形态不符]`、`[比例换算不一致]`、`[Listing 尺寸无法解析]` 检查；
  - 解析 `Listed dimensions`（51 inch / 40.5" x 27.5" / 39 x 27.5 inches / cm 等）与 `Derived scale anchor` 的比例，按 `Listing 高度 ÷ Presenter height` 复算，误差 >15% 拦截；
  - 对 flat/2D Listing 自动扫描正向段的 `full standing / standing assembled / assembled inflatable / freestanding / standing tree / 3D standing / three-dimensional tree` 等 3D 化表述。
- 自检项 20 → 22；交付闸门 45 → 47。

---

## v17.0.0-community-ad-policy · 2026-12-21

**TikTok 美区社区准则 + 广告误导性内容政策内置版**

- 新增 `references/tiktok-us-community-ad-2026-12.md`：
  - TikTok Community Guidelines（2026-08-25 发布 / 2026-09-24 生效）：诚信与真实性（禁止欺骗、虚假互动、冒充、操纵推荐、虚假背书、AI 伪造身份）、安全与文明（暴力/血腥/仇恨/骚扰/性暗示/危险行为/自伤/非法商品）、管制商品与商业活动、青少年安全、心理健康与敏感内容、隐私与安全。
  - TikTok Advertising Policies：禁止误导性信息/夸大功效/虚假折扣/假倒计时/假倒计时/假证言；广告与落地页/Listing 一致；禁止 before/after 造假、夸大对比、保证结果、永久效果、无副作用、瞬间见效、works for everyone；禁止受管制品类规避；禁止夸张缩放/假透视/假 3D/滤镜特效误导；保护隐私/知识产权/未成年人。
  - 新增 `[Community & Ad Integrity Lock — December 2026]` 强制块。
- `SKILL.md` 升级为 **v17.0.0-community-ad-policy**，26 条铁律 / 六组；新增第五组「社区准则与广告政策」第 23/24 条；交付闸门 45 项。
- `references/tiktok-us-compliance-2026-12.md` 新增防火墙 6 与第 19/20 项自检；头部模板加入 `[Community & Ad Integrity Lock]`。
- `references/prompt-template.md` 美区与母婴模板均加入 `[Community & Ad Integrity Lock]` 与广告误导性词限制清单。
- `bin/validate_ecommerce_prompt.py` 升级 v17：新增 `[Community & Ad Integrity Lock]` 缺失检查、广告误导性词（before/after、guaranteed results、permanent results、no side effects、instant results、works for everyone、fake reviews/endorsements/scarcity/countdown 等）与社区违规风险词扫描；仅在正向段扫描，支持否定式例外。
- `README.md` / `douyin-vs-tiktok-rules.md` / `tiktok-us-size-fidelity-2026-12.md` 同步更新。

---

## v16.0.0-size-fidelity · 2026-12-20

**美区尺寸真实性专项升级（根治「尺寸与 Listing 不符」扣分）**

- 核对 TikTok Shop 官方最新口径（2026-12-20）：
  - 《AIGC 商品图片要求（美国）》：禁止改变商品真实尺寸/比例；禁止用构图、透视、标签或参照物让商品看起来明显大于、高于、厚于或小于标注尺寸；禁止将 2D 商品做成虚假 3D；SKU/数量/材质/颜色/配件必须准确。
  - 《Misleading Content》：商品属性、尺寸、数量、价格必须与商品详情页一致；背景/布景不得制造错误数量或价值印象。
  - 《Promote Products Accurately》：尺寸、重量、图案、数量、Logo 等不同通常不视为匹配商品。
- 新增 `references/tiktok-us-size-fidelity-2026-12.md`（尺寸与比例真实性专项，含官方链接、换算公式、透视锁、SKU/数量锁、2D 平面锁、画后像素比例复测）。
- **作废旧写法**：`Objective sizing only: describe scale through human or household anchors` 不再允许；不得随手用肩线/膝盖/桌面/门框作锚点。
- 新增 **协议 11：Listing Spec & Proportion Truth**（Listing 规格硬锁、比例真值换算、参照物真实性锁、透视机位锁、SKU/数量锁、2D 平面锁、画后复测）。
- `SKILL.md` 升级为 24 条铁律 / 五组结构，v16.0.0-size-fidelity；美区交付新增「Listing 规格核对表」。
- `references/prompt-template.md` 重写美区模板：头部新增 `[Listing Spec Lock — Size & Proportion Fidelity]` 块；新增 Listing Spec Intake 换算表；交付闸门 37 → 43 项（新增 H 组尺寸真实性 6 项）；母婴模板同步升级。
- `references/tiktok-us-compliance-2026-12.md` 新增红线 2A 尺寸真实性专项、18 项自检、更新防火墙 2 与首尾模板。
- `references/ecommerce-universal-engine.md` 更新协议 1 运镜（取消低角度仰拍、改为平视慢摇/平行滑移）、协议 4 比例项、协议 7.2 防夸张清洗、协议 9D/9G，并追加协议 11。
- `bin/validate_ecommerce_prompt.py` 升级 v16：新增 Listing Spec Lock、比例锚点绑定、数值换算依据、透视夸大词、Quantity & Variant Lock、Perspective Lock、2D Flatness Lock 等自动扫描；`[Listing Spec Lock]` 元数据块内的 Listing 原始尺寸允许出现（块外数字仍拦截）；品牌商标扫描限定正向段，避免限制清单误报。
- `README.md` 更新版本与文件地图。

---

## v15.0.0-gravity-anchor · 2026-12-12

**重力锚定与深度层序双底线版（根治产品灵异悬空）**

- 深度逐帧复盘 `task_KRxqGf`（墙面毛毡树飘在半空、复制出两三份、半透明切过人物身体、尺寸忽大忽小）。
- **查明根因**：v13 重写引擎时，把此前存在的「接触面物理锁」整体替换掉了，导致「产品必须被某个真实表面支撑」这条基础物理约束彻底缺失。同时从未声明过深度层序与尺度基准，模型按扩散先验把墙贴当成自由漂浮的 2D 图层。
- 新增 **协议 9A 重力支撑声明（Gravity Support Declaration）**：每一帧必须写明产品被什么托住，6 种合法支撑之一。
- 新增 **协议 9B 接触面证据锁（Contact Evidence Lock）**：接触阴影 + 环境面连续 + 贴合边缘遮挡交界。
- 新增 **协议 9C 深度层序锁（Depth Order Lock）**：人物与产品前后关系明确，产品绝不切过人体。
- 新增 **协议 9D 尺度守恒锁（Scale Constancy Lock）**：产品相对人物固定高度基准，全片不缩放。
- 新增 **协议 9E 支撑方式白名单**：五指稳握 / 台面静置 / 墙面平贴 / 钩钉悬挂 / 金属磁吸 / 地面直立，其余视为悬空。
- 新增 **协议 9F 墙面贴饰专用锁（Wall-Flush Decor Lock）**：扁平墙贴必须紧贴墙面、四周墙面连续、边缘接触阴影、人物在树前方。
- 新增 **协议 10 交付前五问验收（Five-Question Gravity Check）**：托住？接触处？谁在前？多大？只有它一个吗？
- `bin/validate_ecommerce_prompt.py` 升级：新增重力检查组（支撑缺失、深度层序缺失、悬空词命中、接触证据/尺度/单实例提醒），并做否定式例外处理（`never drawn as floating` 不误报）。
- `references/prompt-template.md`：中英双模板均内置重力四锁段；闸门新增 F 组重力 6 项，总数至 37 项；现象表新增 5 条悬空相关病理。
- `SKILL.md` 重写为 18 条铁律四组结构，重力与物理真实性升为第一组第一优先。

---
## v14.0.0-us-compliance-built-in · 2026-12-10

**TikTok Shop 美区 2026-12 合规架构内置版（替换旧美区规则）**

- 全新引入 `references/tiktok-us-compliance-2026-12.md`，作为美区提示词的**唯一法定合规基准**，完整覆盖 CHR/PPS 双轨风控、四条一票否决红线、正向白名单、五大防火墙、12 项 Pre-Flight 自检。
- **红线 1 · 未成年人商业行为（-30 分 + 封提现 60 天）**：新增成人主导硬锁，主角强制 25–42 岁成年人；儿童仅可软焦背景被动出现，不直视镜头、不出声、不推销、占比<20%；配音 100% 成人。彻底根治儿童独角戏扣 30 分。
- **红线 2 · 商品推广不一致（-8 分）**：新增客观度量清洗，禁用 oversized / extra-large / giant / huge / massive / jumbo，改 comfortable lap scale 等人体家居锚点。
- **红线 3 · 欺诈性 AI 合成内容**：新增强制 Clean Footage 声明，全片无字幕无假价签无倒计时，右下角强制留白给 orange basket。
- **红线 4 · 绝对化功效（-8~24 分）**：绝对化词库扩充至 theft-proof / indestructible / lasts forever / instant cold / factory bankrupt / TikTok pays 95% 等 2026 新增判罚词。
- **附加 · 品牌商标中性化**：车标与数码 Logo 一律替换为 an American pickup truck / a standard smartphone，防 -8~16 分侵权。
- **正向白名单新增**：母婴/玩具/童装合法结构（成人主导 + 儿童被动试用）、主观体验口播句式库、AIGC 标签披露准则。
- `bin/validate_ecommerce_prompt.py` 升级为 v14：新增 7 项美区专有检查（未成年主导、儿童配音、夸大尺寸词、品牌商标、小黄车安全区、纯净原片、解剖学完整性、成人人设）。
- `references/prompt-template.md` 重写：美区模板内置头部 Compliance Lock 三行 + 尾部三段声明，另增母婴/玩具专用白名单模板。
- `references/douyin-vs-tiktok-rules.md` 精简：美区细则迁移至专用文件，保留双轨矩阵与抖音侧规则。
- `SKILL.md` 铁律扩至 15 条，闸门扩至 31 项。

---
## v13.0.0-universal-master · 2026-12-07

**全类目视图锁定与多模态消歧大师版（解决零件图被模型误当主体 + 电影级运镜剧情）**

- 深度逐帧复盘 `task_5MOjTw`（充气气球树因传入散装 8 环零件图，被模型平均化画成两个巨大轮胎游泳圈，且画面缺乏剧情和运镜感）。
- 确立 **协议 0：多图（2–4张）主从消歧与防缝合规则（2–4 Multi-Image Disambiguation Protocol）**，首行强制声明 `@Image1` 拥有 100% 完整成品 3D 几何与外廓统治权，模型必须显式忽略 `@Image2-@Image4` 中的散装零件、中空圆环与工具说明图，严禁渲染未装配散件！
- 确立 **协议 1：视图锁定与影视级动态运镜体系（View Lock & Dynamic Cinematic Grammar）**，锁定 45° 黄金侧景（V-Hero）与低仰平滑推轨（V-Push），严禁极端轴向透视导致形态缩水变异，单段保持单向平滑位移。
- 确立 **协议 2：剧情节奏与张力架构（Narrative Pacing & Tension Flow）**，0-3s 黄金钩子开场 + 3-7s 物理实证交互（轻弹铝箔反光） + 7-10s 生活化收束，全片剧情连贯富有感染力。
- 确立 **协议 3：多段拼接全状态遗传链与对剪流**，20s（2×10s）与 30s（3×10s）分段拼接前后产品、人物、服装、场景 100% 物理继承，彻底终结二次三次突变！

---

## v12.0.0-universal-master · 2026-12-07

**全类目成品态唯一性与视图锁定大师版（彻底终结游泳圈/甜甜圈变异）**

- 深度逐帧复盘 `task_5MOjTw`（气球圣诞树底部被画成两个巨大绿色汽车内胎/充气游泳圈，整体变成叠放的飞碟铜锣烧）。
- 揪出导致变异的**致命元凶**：用户上传了未装配的零件拆解白底图（`主图-02.jpg` 带 8 个中空的圆环花环）与打气筒说明图（`主图-05.jpg`），多模态模型把未组装的甜甜圈零件当成了视觉主体！
- 确立 **协议 V1：全类目参考图【成品态唯一准则】（Finished State Exclusivity）**，输入参考图（2–4 张）必须 100% 为完全组装/充气完毕的成品实拍图，严禁传入零件拆分白底图或工具图。
- 确立 **协议 V2：连续鱼鳞向下咬合锁（Conical Shingle Overlap Lock）**，彻底封杀 rings/layers 等词汇，统一定义为向下倾斜、鱼鳞状严密重叠咬合的饱满实心圆锥体，垂直零缝隙、零圆环凸起、零中空。
- 确立 **协议 V3：全片平滑推轨运镜与互动剧情锁（Cinematic Motion & Narrative Flow）**，从客厅壁炉全景平滑推轨至 45° 侧前角，小男孩轻拍金属铝箔叶片产生物理微动回弹，全片保持饱满实心树形态。
- 新增 `cases-2026-12-07-5moj-balloon-disassembly.md` 实测复盘卡。

---

## v11.0.0-universal-master · 2026-12-07

**大数据多模态图钉与跨段单实例排他大师版（终结产品自我复制与特征平均化打架）**

- 深度逐帧复盘 `task_rfGYtM`（哑铃虽然成功消除，但黄色发光条被切两半、后备箱凭空刷出超长横梁灯且地面掉落第二根手电）。
- 确立 **协议 E1：多模态多图（2–4张）法定职责层级**，必须由 Image 1 独占全局 3D 轮廓与色彩基准，辅助图绝不传入破坏长宽比的局部大特写。
- 确立 **协议 E2：单实例绝对排他锁（Single-Instance Exclusivity）**，全片声明世界上仅此一根物理实体，彻底封杀场景切换时后备箱天花板凭空长出横梁灯、地面掉落复制品的变异。
- 确立 **协议 E3：高内聚宏观三块面法则（Macro-Block Cohesion）**，向毛毡圣诞树与香水 100% 成功经验看齐，用「10:1细长比 + 一整条连续黄色发光面 + 两端红把手分界」三块面统治模型注意力，不写琐碎微观螺栓，彻底根除结构被切断。
- 新增 `cases-2026-12-07-rfgy-cohesion.md` 实测复盘卡。

---

## v10.0.0-universal-master · 2026-12-07

**宏观轮廓绝对统治与单一定态大师版（向毛毡树与香水成功逻辑全面看齐）**

- 深度逐帧复盘 `task_PHEqEu`（工作灯由于微观部件词注意力溢出，细长杆退化为哑铃/千斤顶/杠铃）。
- 确立核心破局点：**毛毡树和香水之所以 100% 成功，是因为产品在 10 秒内处于“唯一的已就绪物理定态”，自身零物理形变！** 试图让模型在空中推演 90 度折叠铰链动力学是导致模型把小圆盘脑补成大底盘的根本诱因。
- 确立 **协议 U1：宏观轮廓绝对统治（Macro-Silhouette Dominance）**，10:1 纤细长棒比例死磕外形，两端收敛为紧凑端帽，严禁微观小零件词注意力溢出。
- 确立 **协议 U2：单一定态法则（Ready-Stance - Zero Articulation）**，产品全片保持唯一固定工况（展示手持或固定吸附），产品零形变、零位移，人物与光照进行物理交互。
- 确立 **协议 U3：正交展示视角锁（Canonical View Angle Lock）**，机位保持 45° 侧前方或正侧面中景，严禁极端轴向透视导致长棒缩水。
- 新增 `cases-2026-12-07-pheq-macro-silhouette.md` 实测复盘卡。

---

## v9.0.0-universal-master · 2026-12-07

**多模态主从分层与跨段防变异大师版（终结多图缝合与二次三次突变）**

- 深度逐帧复盘 `task_E6RZze`（多图多模态输入时，模型将图 4 局部特写底脚错当主产品发光头，缝合成雷神锤怪胎手电；换分镜时再次发生二次三次形变）。
- 新增 **协议 M1：主参考图绝对统治法则（Master Reference Absolute Dominance）**，首行明确 `@Image1` 为唯一法定 3D 几何、形态、颜色与比例主基准，`@Image2-@Image4` 仅为辅助局部细节视角，严禁篡夺或重构主产品形态。
- 新增 **协议 M2：首帧第一毫秒物理图钉锁（0.0s First-Frame Anchor Lock）**，开场 0 秒第一毫秒即死磕主参考图 1 几何外观，严禁模型从文本扩散中随机采样新工具。
- 新增 **协议 M3：多段拼接全状态遗传链（Multi-Segment Invariant Inheritance Chain）**，20 秒（2×10s）或 30 秒（3×10s）分段拼接时，后段开头强制嵌入继承声明，L2 主体锁段落**逐字原样复用**，彻底杜绝交界处重新采样导致二次或三次改变！
- 新增 `cases-2026-12-07-e6rz-multimodal-hierarchy.md` 实测复盘卡。

---

## v8.2.0-universal-master · 2026-12-07

**全类目工业级一致性突破（治愈强光致盲与折叠件抹除）**

- 深度逐帧复盘 `task_mPDLKX`（工作灯点亮后外壳被白光吞噬退化为荧光灯管、折叠磁吸脚退化为红塑料套）。
- 确认重大成功：**跨场景人物绝对身份证完全奏效**，男主角脸型、胡茬、灰色亨利衫在 20 秒全部机位切换中 100% 保持一致！
- 新增 **协议 1D：发光凹槽与机械外壳硬边界锁（Emissive Inset & Housing Boundary Lock）**，强光只在凹槽条带内部发射，黑色磨砂塑料边界与红色握柄轮廓 100% 保持锐利不透明边缘，绝不被强光洗白吞噬。
- 新增 **协议 1E：机械折叠与活动关节定态锁（Mechanical Joint Stance Lock）**，写死两端双圆磁铁底脚向同侧折成 90° 直角支架的工作定态，彻底杜绝模型抹除旋转关节。
- 新增 **协议 1F：三段式几何与色彩比例冻结锁（Tri-Zone Proportion Freeze）**，固定中段 60% 哑光黑嵌黄色 COB 与两端各 20% 鲜红圆柱手柄比例。
- 新增 `cases-2026-12-07-worklight-emissive-joint.md` 实测复盘卡。

---

## v8.0.0-universal-master · 2026-12-05

**全类目通用大师版**

- 深入复盘汽车磁吸检修灯（`pkYrya` 变横梁吊灯）与充气立体气球树（`ZoAKV` 变游泳圈晾衣架）跨品类翻车病理。
- 引入 **协议 0：反通用先验排除锁（Anti-Category-Prior Hijack）**，正向段严禁仅用品类大词，必须拆解为独特 3D 几何，L5 显式封杀模型最爱脑补的通用替代物，解决换品类外观必突变的底层顽疾。
- 引入 **协议 1B：3D 几何装配密度与轮廓锁（Assembly Density & Silhouette Lock）**，组装与层叠件（气球树、积木、展示架）锁死咬合无缝隙、完全包覆隐藏立柱、实心饱满轮廓，杜绝中空断层。
- 引入 **协议 1C：跨分镜单实例守恒锁（Cross-Cut Object Permanence Lock）**，切镜头、推拉机位、POV 与第三人称切换时锁死同一台物理实体，绝不更换型号。
- 引入 **协议 2B：跨场景人物绝对身份证（Immutable Persona Passport）**，在客厅、小院、车库、商场等多场景推进中，人物面部与穿戴衣物材质颜色跨场景 100% 冻结复用。
- 交付闸门扩充至 **26 项**，现象改法速查扩充至 **15 条**。
- 新增 `cases-2026-12-05-worklight-balloon.md` 实测复盘卡。

---

## v7.0.0-independent · 2026-11-14

**独立重写版**

- 提示词装配结构由旧框架改为 **5L 五层结构**：帧基 / 主体锁 / 场域 / 演进 / 闸门
- 自检清单由 22 项重构为 **24 项交付闸门**，分 A–F 六组
- `consistency.md`、`dialogue.md`、`model-notes.md`、`prompt-template.md` 全部重写
- 现象改法速查由 10 条扩充到 **13 条**，新增「配饰中途消失」「色彩发灰发假」「画面过度锐利」
- 版权归属更新为项目作者
- 修复校验脚本：支持 `【L5 闸门】` 与 `限制清单：` 两种标记格式（此前会误把限制清单当正向段，导致「单反虚化」被误判违规）
- README 重写为完整项目页，新增「使用与署名要求」章节

---

## v6.2.0-ecommerce-consistency · 2026-11-13

**一致性与实拍质感版**

- 新增 **双锁一致性契约**：产品 5 项物理不变量 + 人物契约
- 新增 **三层动作安全分级**，Tier 3 高危连续动作默认封杀
- 新增 **真实视频蒸馏光学模型**：iPhone 17 Pro Max / bt709 / 自然过曝 / 动态微糊
- 新增 **双平台物理级硬隔离**矩阵
- 新增 **零违规防火墙** + `bin/validate_ecommerce_prompt.py` 确定性校验脚本
- 新增美妆香水逐帧病理复盘案例卡

---

## v6.0.0-ecommerce-master · 2026-11-12

**外观冻结版**

- 引入像素级外观冻结概念
- 建立物理比例参照体系，彻底移除提示词中的尺寸数字
- 增加防穿模解剖锁

---

## v4.0.0-ecommerce-ultra · 2026-11-11

**严选版**

- 首次引入 1:1 外观冻结锁
- 固定注入 iPhone 17 Pro Max 光学参数
- 建立双平台合规路由与 22 项硬检清单

---

## v3.0.0-ecommerce-pro · 2026-11-10

**全类目电商化**

- 建立 T1–T5 品类形态档位
- 从真实生成视频中提取五大病理与根治锁（配件白名单、刚体形变、只手任务守恒、去蜡人化、全貌留白）
- 新增抖音 vs TikTok 美区双轨规则

---

## v2.1.0-prompt-only · 2026-11-07

**职责收窄**

- 删除生成、拼接、抽帧作为必需流程
- 交付物收窄为「提示词包」
- 新增提示词自检清单

---

## v2.0.0-personal · 2026-11-07

**个人化定制**

- 品牌与话术重写
- 默认项个人化：9:16 竖屏、标准普通话、提示词中文优先
- 对白四档：标准普通话 / 美式英语 / 美式西班牙语 / 中国地方方言

---

## v1.x · 项目起点

最初是一份通用的 Muse 视频提示词流程，覆盖「写提示词 → 生成 → 拼接 → 抽帧验证」的完整闭环。

当时确立的三个基本判断，一直贯穿到现在的所有版本：

- 单条约 10 秒是硬上限，要长片必须分段
- 内置视频锁脸弱，不该向用户过度承诺
- 诚实线：动手前先把边界说清楚，不拿话术包装能力

从 v2 开始向电商带货方向演进，v3 起建立全类目体系，v7.0.0 完成独立重写。
## v7.0.1 · 2026-11-14

**文档与署名**

- README 新增「交流与支持」章节：作者微信二维码、赞赏码与使用说明
- README 新增「使用与署名要求」章节，明确 MIT 下的署名义务与禁止行为
- LICENSE 增加 ATTRIBUTION REQUIREMENT 条款
- SKILL.md frontmatter 增加 author / source / license 字段
- 移除 README 与 CHANGELOG 中的外部致谢引用
- 新增 assets/ 目录存放作者联系方式图片
