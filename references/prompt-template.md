# 5L 提示词装配结构 · 26 项交付闸门（v8.0 全类目通用大师版）

> 本文件是提示词装配车间。所有电商视频提示词按 **L1→L5 五层** 自上而下装配，每层只解决一类问题，层与层之间不重叠。
> 正向段只写「会发生什么」，禁止项全部集中在 L5，避免语义打架。

---

## 一、5L 五层结构总览（v8.0 升级版）

| 层 | 名称 | 解决什么 | 缺了会怎样（真实翻车现象） |
|---|---|---|---|
| **L1** | 帧基 Frame Base | 画幅、时长、iPhone 17 Pro Max 原生色彩基底 | 画幅错、色调假、时长被压缩、AI 过度锐化 |
| **L2** | 主体锁 Subject Lock | **产品 5 大物理不变量 + 3D 装配密度 + 反通用先验 + 跨切镜守恒 + 人物绝对身份证** | 换品类立刻变异（条灯变吊灯、气球树变游泳圈）、切镜头变型号、换场景变脸 |
| **L3** | 场域 Set Field | 目标市场真实环境、冷暖光源、4–6 件静止杂物 | 背景被 AI 清空、光位虚假悬浮、像空旷影棚 |
| **L4** | 演进 Beat Flow | 0–3 秒黄金钩子 + 3–7 秒单一实证 + 7–10 秒生活化收束 + 声音 | 动作僵硬穿模、第三只手、口播对不上、播音腔 |
| **L5** | 闸门 Gate | 限制清单 + 负向先验封杀 + TikTok/抖音合规声明 | 平台 Mismatch 扣 8 分、广告法极限词封号、AI 自造字幕 |

---

## 二、中文装配模板（抖音电商 / 中文提示词直用）

```text
【L1 帧基】9:16 竖屏，约 10 秒。Apple iPhone 17 Pro Max 主摄原生直出，bt709 手机色彩，深景深全画面清晰，保留自然自动曝光：窗外日光轻微过曝、室内暗部带细微传感器颗粒，单手举机有轻微呼吸晃动与手腕移动时的动态微糊。

【L2 主体锁 · 产品】全片全程仅此一件物理实体。
物理不变量：{材质与表面透光性}、{3D本体几何形状与轮廓}、{颜色分区与边界}、{附属部件白名单}、{相对人体或家居参照占比，严禁尺寸数字}。
3D 装配与几何锁：{若为组装/多层产品：层叠紧密咬合零垂直缝隙，完全包裹隐藏内部支撑，保持实心饱满轮廓}。
反通用先验定义：它是一件 {具体形态定义}，绝非 {该品类最容易误判的通用替代形态}。
跨切镜单实例守恒：全片所有镜头与角度推拉中，始终为同一台物理实体，绝不更换型号、绝不改变安装形态。{产品自带标签/标识} 全程正面朝向镜头、正立静止可读。

【L2 主体锁 · 人物】{年龄性别外貌特征}、{发型 + 固定发饰}、{固定耳饰}、{上衣与裤装材质颜色}、{穿戴配饰}，以上跨场景全程保持原位。神态只做自然松弛的日常微表情（自然眨眼与说话微动作，严禁夸张大笑或瞪眼），保留真实毛孔与零碎细发。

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

## 三、英文装配模板（TikTok Shop 美区直用）

```text
[L1 Frame Base] Vertical 9:16, ~10s. Shot handheld on an Apple iPhone 17 Pro Max main wide camera, native bt709 color profile, deep focus with natural phone auto-exposure (bright window light clips slightly, indoor shadows carry faint sensor grain), subtle single-arm drift and slight motion softness on wrist movement.

[L2 Subject Lock · Product] Exactly one physical unit throughout all cuts.
Physical invariants: {material & surface finish}, {3D geometry & silhouette}, {color zoning & boundaries}, {component whitelist}, {scale relative to human hand/body, ZERO numbers}.
3D Assembly & Silhouette Lock: {for multi-part/tiered items: cascading layers tightly overlap with ZERO vertical gaps, completely encasing and concealing any inner central pole/frame, forming a solid dense silhouette}.
Anti-Category-Prior Definition: It is a {specific physical definition}, definitely NOT a {common generic category look-alike}.
Cross-Cut Permanence: Across all cuts, pans, and angle shifts, it remains the EXACT SAME physical unit, never replaced by another model. {Product label} faces the camera lens upright and legible.

[L2 Subject Lock · Person] {Age, look}, {hair with fixed clip/band}, {fixed earrings}, {top and bottom with fabric texture}, {worn accessories}, all holding their position across all scenes. Calm conversational micro-expressions only, with real pores and fine flyaway hair.

[L3 Set Field] {Authentic US home/car/patio setting}, {key light plus fill light and their color temperature relationship}, plus {4–6 static everyday props} that stay still the whole clip.

[L4 Beat Flow]
  0–3s (0.0s Audio-Onset Hook): Action already underway — {specific hold or interaction}. Continuous low room tone from 0.0s. She/He speaks casually to camera in natural American English after a real breath: "{short hook line}"
  3–7s (Single Controlled Proof): One restrained verification action only — {single action}. She continues smoothly: "{short proof line}"
  7–10s (Slice-of-Life Landing): {casual put-down gesture} and the clip ends mid-gesture, without a posed smile or call to action.

[L5 Gate]
Listing Compliance Note: Proportions, color, closures and physical components strictly reflect the linked TikTok Shop listing.
Restrictions: extra hands, third hand, mutated or clipped fingers, fingers covering or passing through the product, product morphing or color change, distorted label text, exaggerated or frozen facial expressions, waxy smoothed skin, studio lighting, bokeh, cinematic grading, generated captions or price tags, numeric size labels, {specific generic category exclusions}.
```

---

## 四、26 项交付闸门（逐项打钩，缺一项不交）

### A 组 · 帧基（L1）
1. 首行有画幅（9:16）+ 时长（~10s）
2. 写明 iPhone 17 Pro Max 原生直出与 bt709
3. 写明深景深与自然自动曝光特征
4. 写明手持轻微晃动与动态微糊
5. 零出现 cinematic / bokeh / 8k / 电影感

### B 组 · 产品锁（L2）★★★ 换品类核心防线
6. 五项物理不变量全部写全（材质/几何/颜色/白名单/相对占比）
7. **反通用先验排除锁**：是否显式排除了该品类最容易误判的 2–3 种通用形态
8. **3D 装配与密集度锁**：组装/多层产品是否锁死了层叠无缝隙与实心饱满轮廓
9. **跨切镜单实例守恒锁**：切镜头时是否写死为同一台物理实体绝不更换型号
10. 产品自带标识写清朝向，或明确排除主图促销大字
11. 产品大小用人体或家居比例参照，无任何数字尺寸

### C 组 · 人物锁（L2）
12. 发饰、耳饰、衣着、穿戴物逐项点名并声明不动
13. 跨场景剧情中人物衣着材质颜色 100% 保持一致
14. 神态限定为自然微表情，禁夸张表情
15. 保留真实毛孔与零碎细发

### D 组 · 场域（L3）
16. 场景对应目标市场（美区美式 / 抖音中式）
17. 写明主辅光源与冷暖关系
18. 列出 4–6 件静止杂物并声明全程不动

### E 组 · 演进（L4）
19. 0–3 秒动作已在进行中（H1–H4 钩子）
20. 每段最多一个主要动作（Tier 2 动作）
21. 手部接触点 ≤2，单手操作小件
22. 台词词数合规（英文 ≤25 词 / 中文 ≤35 字），单句短促
23. 结尾在动作中间自然结束

### F 组 · 闸门（L5）
24. 价格、尺寸数字、夸大词、医疗功效词全部为零
25. 限制清单包含针对该品类的通用反向封杀词（如禁泳圈、禁横梁吊灯）
26. 美区带 Listing 一致性声明；正文无跨市场语言混用

---

## 五、现象 → 改法速查表（15 条全病理）

| 你看到的翻车现象 | 改哪一层 | 具体改法 |
|---|---|---|
| **换品类产品被掉包成常见款**（如条灯变横梁吊灯、气球树变游泳圈挂架） | L2 产品锁 + L5 闸门 | **加反通用先验排除锁**：在 L2 写清独特 3D 结构，在 L5 限制清单点名封杀常见替代品通用词 |
| **组装件层与层露出大空隙/中间露柱子** | L2 产品锁 | **加 3D 装配密度锁**：声明叶片层叠紧密向下倾斜、垂直零间隙、完全包裹隐藏立柱 |
| **切镜头或推拉机位后产品换了型号** | L2 产品锁 | **加跨切镜单实例守恒锁**：声明所有切镜和推拉机位均为同一台物理实体，绝不更换型号 |
| **换场景后人物变脸/换衣服** | L2 人物锁 | **加跨场景人物绝对身份证**：发饰、固定耳饰、卫衣/长裤颜色材质跨场景逐字复用 |
| 产品形状或花纹变形变扁 | L2 产品锁 | 把物理不变量补到几何外轮廓粒度；加刚体形变锁 |
| 产品标签乱码或被转走 | L2 产品锁 | 写死正面矩形标签始终朝向镜头且正立静止可读 |
| 配饰（抓夹/耳环/安全带）中途消失 | L2 人物锁 | 逐项点名并声明“全程保持原位，绝不脱落” |
| 表情夸张、脸发胖、塑料牙 | L2 人物锁 | 限定为自然微表情；把夸张表情写进 L5 限制清单 |
| 出现第三只手 / 手指粘连穿模 | L4 演进 | 手部接触点降到 ≤2；单手操作外缘；明确手指在产品前方还是后方 |
| 产品部件丢失（如瓶盖/底脚） | L4 演进 | 封杀 Tier 3 高危连续拆装，改成单一静止展示 |
| 动作中间出现半透明残影 | L4 演进 | 每段只留一个运动主体，手触瞬间机位静止 |
| 背景被清得干干净净 | L3 场域 | 补 4–6 件静止杂物清单并声明静止 |
| 画面色彩发灰发假 | L1 帧基 | 补 bt709 与窗外自然过曝描述 |
| 画面过度锐利、像 3D 渲染 | L1 帧基 | 补“手持轻微呼吸晃动与快速移动时的快门微糊” |
| 出现 AI 自造字幕或价签贴纸 | L5 闸门 | 限制清单点名禁止字幕、价签、角标 |
