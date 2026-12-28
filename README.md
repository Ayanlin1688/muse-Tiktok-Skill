<h1 align="center">Muse Video Prompt Skill</h1>

<h2 align="center">做电商带货视频，先把最容易亏钱的坑堵掉。</h2>

<p align="center">
  <b>电商带货提示词开源 Skill｜产品图 + Listing → 抖音电商 / TikTok Shop 带货视频提示词</b><br/>
  <sub>TikTok Shop 美区 · 抖音电商 · 跨境电商 · 短视频运营 · AI 视频提示词 · 普通话/方言真人化口播 · 确定性校验脚本</sub><br/>
  <sub>把「产品图 + Listing + 一句话需求」变成可直接粘贴的提示词；只产提示词，不生成视频。</sub>
</p>

<p align="center">
  <img alt="version" src="https://img.shields.io/badge/version-21.0.0--douyin--commerce--dialect-blue">
  <img alt="Muse Video 2.0" src="https://img.shields.io/badge/Muse-Video%202.0-orange">
  <img alt="market" src="https://img.shields.io/badge/TikTok%20US%20%2B%20Douyin-green">
  <img alt="Douyin rules" src="https://img.shields.io/badge/Douyin-Platform%20%2B%20Law-red">
  <img alt="prompt only" src="https://img.shields.io/badge/Prompt--Only-8A2BE2">
  <img alt="open source" src="https://img.shields.io/badge/Open%20Source-Yes-brightgreen">
  <img alt="license" src="https://img.shields.io/badge/license-MIT-lightgrey">
  <img alt="GitHub stars" src="https://img.shields.io/github/stars/Ayanlin1688/muse-Tiktok-Skill?style=social">
</p>

---

## 一句话

把「产品图 + Listing 信息 + 一句话需求」变成**可直接粘贴给 Muse 的电商视频提示词**，并在提示词阶段拦掉最常见的翻车：

- 产品缩小/放大、2D 毛毡树被画成 3D 立体树
- 产品悬空、穿模、第三只手、人物换脸
- 美区 `Product Mismatch` 扣分、儿童出镜红线、广告误导性宣称
- Muse Video 2.0 参数填错、提示词超 10000 字符、参考素材超限

> **本 Skill 只产提示词。** 生成、剪辑、拼接、配音由你自己的工具完成。

---

## 30 秒自测：你是不是它的目标用户

- 你在做 **TikTok Shop 美区**，怕尺寸/形态不符被判 `Product Mismatch`、被扣分限流？
- 你在做 **国内抖音电商**，怕极限词、功效、价格/优惠、虚假销量踩平台或广告法红线？
- 你想要 **普通话或地方方言**口播，但不想写成“播音腔 + 广告稿”？
- 你想要一个 **能装进本地 Agent、带校验脚本、可审计** 的开源 Skill，而不是再收藏一堆零散提示词模板？
- 你希望先出 **美区英文版 + 抖音中文版** 两套独立提示词，再由你选平台发布？

如果中 1 条以上，往下看；如果全中，直接点右上角 Star。

---

## 为什么值得 Star

| 普通提示词写法 | 本 Skill 的写法 |
|---|---|
| “保持产品一致”一句空话 | **双锁一致性契约**：产品物理不变量 + 人物身份证 |
| 随手写“齐肩/桌面大小” | **Listing Spec Lock**：按 Listing 尺寸 ÷ Presenter height 算比例 |
| 只禁 oversized 几个词 | **形态因子锁**：flat balloon / 2D flat sheet / 3D assembled 分开锁 |
| 换品类就换一套模板 | **T1–T5 形态档位**：美妆、家居、3C、服饰、母婴、工具全类目通用 |
| 写完凭感觉发 | **确定性校验脚本**：硬错误直接拦截，不交半成品 |
| 只适配旧版 10 秒模型 | **v21：Muse Video 2.0 实际参数**，含 10000 字符上限 |
| 国内规则只有几条极限词 | **抖音平台规则 + 中国法律双层约束**：价格/促销、虚假宣传、功效、受管制类目门禁、AI 内容标识 |
| 口播只有普通话播音稿 | **真人化普通话 + 常用方言**：短句/停顿/换气/轻微自我修正，方言口语写法 + 普通话对照 |

---

## v21.0.0 最新能力：国内抖音电商全链路

| 能力 | 说明 |
|---|---|
| **双层规则** | 抖音电商平台规则 + 《广告法》《电子商务法》《消费者权益保护法》《反不正当竞争法》《价格法》《人工智能生成合成内容标识办法》 |
| **全类目商品锁** | 抖音模板新增 `【商品规格锁】`、`【抖音电商合规锁】`、`【口播真人化锁】`；同步 Listing/形态/比例/数量/2D/重力约束 |
| **平台红线** | 虚假价格/优惠/库存、虚构销量/评价/资质、绝对化用语、疾病/医疗功效、虚假公益、二次消费诱骗、私域诱导 |
| **受管制类目** | 医疗/药品/器械、保健食品/特医食品、特殊化妆品、食品/酒类、金融/保险、教育培训、母婴/儿童等写 `【特殊类目门禁】` |
| **普通话 + 方言** | 默认标准普通话；川渝、东北、粤语、河南、上海吴语、闽南、客家、湘语、赣语等按用户点名启用；方言口语写法 + 普通话对照 |
| **口播真人化** | 单句建议 ≤18 字、硬上限 25 字；禁播音腔/朗诵腔/字正腔圆/念稿/广告腔/机械重复；成片音频由人试听终验 |
| **双平台自选** | 美区规则保留，抖音规则独立；未指定平台默认双版本输出：美区英文版 + 抖音中文版 |

> 抖音合规来源、日期与类目门禁见 [references/douyin-ecommerce-compliance-2026-12.md](references/douyin-ecommerce-compliance-2026-12.md)；口播写法见 [references/dialogue.md](references/dialogue.md)。

### Muse Video 2.0 最新能力

| 模型编码 | 用途 | 时长 / 默认 | 参考素材 | Prompt 上限 |
|---|---|---|---|---|
| `muse-video-2.0` | 文生视频 / 首帧图生视频 / 多素材参考 | 1–60 秒整数，默认 5 秒，步长 1 | 图片 ≤20、视频 ≤5、音频 ≤5，合计 ≤30；单个 ≤40 MiB | 最多 10000 字符 |
| `muse-video-2.0-edit` | 保留动作/运镜，编辑风格、服装或背景 | 4–30 秒，默认 4 秒（成片秒数） | 原视频放 `videos[0]`；其余同标准版 | 最多 10000 字符 |
| `muse-video-2.0-extend` | 从原视频最后一帧继续生成 | 4–30 秒，默认 4 秒（新增片段秒数） | 原视频放 `videos[0]`；其余同标准版 | 最多 10000 字符 |

- 固定输出：**720p**
- 支持比例：16:9、9:16、1:1、4:3、3:4、21:9
- 官方提示词引用：`@图片1`、`@视频1`、`@音频1`
- 首帧图生视频：首帧放 `images`，并在 prompt 写 `@图片1 作为首帧`
- 多素材参考：每个 `@` 素材必须声明角色；`@视频` 只参考运镜/动作/节奏，`@音频` 只参考音色/配乐/环境声

### 旧版 Muse 兼容

| 模型编码 | 时长 | 参考素材 | 比例 |
|---|---|---|---|
| `muse（按秒计费）` | 仅 10/20/30/40 秒 | 最多 4 张图片；0 视频/0 音频 | 1:1 / 16:9 / 9:16 / 4:3 / 3:4 |
| `muse（按条计费）` | 固定 10 秒 | 图片/视频/音频各 ≤10，但**合计 ≤10** | 1:1 / 16:9 / 9:16 / 4:3 / 3:4 |

> 参数以公开模型文档为准；完整参数说明见 [references/muse-video-2.md](references/muse-video-2.md)。

### 全类目 + 合规能力

- **Listing Spec Lock**：标题、SKU、Product form factor、Presenter height、尺寸、件数、材质、颜色、配件
- **Product Form Factor Lock**：`2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit`
- **Proportion Truth Lock**：`Derived scale anchor` 必须等于 `Listing 高度 ÷ Presenter height`（误差 >15% 拦截）
- **Perspective Lock**：平视自然距离，禁止广角畸变/鱼眼/强迫透视/前景放大
- **Quantity & Variant Lock**：精确件数、颜色、型号、配件，不多不少
- **2D Flatness Lock**：毛毡树/墙贴/海报/平面气球保持扁平薄片，禁止假 3D
- **TikTok 美区合规**：成人主导、儿童被动、防夸张清洗、Clean Footage、小黄车留白、品牌中性化
- **社区准则 + 广告政策锁**：误导性宣称、假前后对比、保证/永久/无副作用/瞬间见效、假评论/假背书/假稀缺等
- **重力锚定**：Support Lock / Contact Evidence / Depth Order / Scale Constancy
- **双平台隔离**：美区纯英文 / 抖音纯中文，避免语种串台

---

## 快速开始

### 1. 安装（DSH）

```powershell
# 从仓库目录安装到本机技能目录
powershell -ExecutionPolicy Bypass -File scripts/install.ps1
```

安装后新对话直接调用：

```text
使用 muse-video-prompt-skill
```

### 平台选择（美区 / 抖音）

```text
# 默认：未指定平台，双版本同时输出（美区英文 + 抖音中文）
使用 muse-video-prompt-skill 写这个产品的电商带货提示词

# 只要国内抖音
使用 muse-video-prompt-skill 写国内抖音带货提示词，产品信息：...

# 只要美区
使用 muse-video-prompt-skill 写 TikTok Shop 美区带货提示词，产品信息：...
```

**抖音 · 标准普通话**

```text
使用 muse-video-prompt-skill 写抖音带货提示词
模型：muse-video-2.0
口播语言：标准普通话
产品与 Listing 规格：...
要求：走抖音平台规则 + 广告法双层合规，口播真人化、自然停顿、不要播音腔，prompt 控制在10000字符内
```

**抖音 · 地方方言**

```text
使用 muse-video-prompt-skill 写抖音带货提示词
模型：muse-video-2.0
口播语言：四川话
产品与 Listing 规格：...
要求：方言口语写法 + 普通话对照，冷门表达先标注；口播自然、单句不超过25字
```

### 2. 复制一个调用模板

**Muse Video 2.0 · 多素材参考（推荐）**

```text
使用 muse-video-prompt-skill 写 Muse Video 2.0 美区带货提示词

模型：muse-video-2.0
模式：多素材参考
参考素材：
@图片1 = 产品主图
@图片2 = 产品细节图
@视频1 = 运镜/动作参考
@音频1 = 成人女声音色参考
共 4 个素材

Listing 标题：...
SKU：...
Product form factor：3D dimensional
Presenter height：165 cm
Listing 尺寸：...
件数/套装：...
材质/颜色/配件：...

输出：720p
时长：30 秒
画幅：9:16
人设：35 岁美国妈妈，客厅
要求：走美区 2026-12 合规 + 尺寸真实性 + 形态因子 + 社区准则/广告政策 + 重力锚定，prompt 控制在10000字符内
```

**Muse Video 2.0 · 首帧图生视频**

```text
使用 muse-video-prompt-skill 写 Muse Video 2.0 首帧图生视频提示词

模型：muse-video-2.0
模式：首帧图生视频
首帧：@图片1（上传到 images，作为第一帧）

Listing 规格：（标题、SKU、Product form factor、Presenter height、尺寸、件数、材质、颜色、配件）
输出：720p
时长：10 秒
画幅：9:16
要求：从首帧自然延续，保持产品 1:1 一致
```

**Muse Video 2.0 · 文生视频**

```text
使用 muse-video-prompt-skill 写 Muse Video 2.0 文生视频提示词

模型：muse-video-2.0
模式：文生视频
产品描述：（写清产品外观、材质、颜色、形状、用途）
Listing 规格：（Listing 信息）
输出：720p
时长：15 秒
画幅：9:16
```

**Muse Video 2.0 · 编辑 / 续写**

```text
模型：muse-video-2.0-edit
原视频：@视频1（放在 videos[0]）
编辑要求：保留动作和运镜，改成水彩动画风格，服装改为红色外套
输出：720p
时长：10 秒
```

> 续写改用 `muse-video-2.0-extend`，`duration` 写“新增片段秒数”。

**旧版 Muse**

```text
使用 muse-video-prompt-skill 写旧版 Muse 美区带货提示词
模型：muse（按秒计费）   # 或 muse（按条计费）
产品：（附图）
Listing 规格：（Listing 信息）
时长：20 秒
画幅：9:16
```

### 3. 交付前校验（可选）

```powershell
python bin/validate_ecommerce_prompt.py --market us --model auto --file prompt.txt
python bin/validate_ecommerce_prompt.py --market us --model muse2 --file muse2.txt
python bin/validate_ecommerce_prompt.py --market us --model muse1 --file muse1.txt
python bin/validate_ecommerce_prompt.py --market cn --file douyin.txt
python -m unittest discover -s tests -v
```

零错误再投产。脚本会检查：
- Muse2 Generation Lock / API model / 720p / 时长 / 参考素材
- 提示词总长度 ≤10000 字符
- Listing Spec Lock / 比例换算 / 形态因子 / 2D 平面锁
- 美区成人主导 / 社区准则 / 广告误导性内容
- 抖音双层合规 / 商品规格锁 / 口播真人化锁 / 普通话与方言声明 / 受管制类目门禁
- 重力支撑 / 接触 / 深度层序 / 尺度守恒

---

## 你会收到什么

固定六块结构：

1. **一句话说明**：模型编码 / 模式 / 平台 / T1–T5 档位 / 画幅 / 时长 / 语言
2. **Muse Video 2.0 Generation Lock + Reference Manifest**：API model / 720p / duration / 参考素材计数 / 每个 @ 素材的角色
3. **Listing 规格核对表**：标题、SKU、Product form factor、Presenter height、尺寸、件数、材质、颜色、配件
4. **重力 + 合规 + 一致性锁表**：支撑方式、接触证据、深度层序、尺度基准、数量、成人主导、透视方案、产品不变量、人物身份证、运镜方案
5. **可直接复制的提示词正文**（代码块；美区含 Compliance/Community/Listing locks；抖音含 `【商品规格锁】`、`【抖音电商合规锁】`、`【口播真人化锁】`）
6. **风险与合规提示**：AIGC 标签 / 参考素材裁剪 / 锁脸边界 / 画后比例复测提醒 / 抖音 `待终验：音频（台词/口音/环境音）`

---

## 适用 / 不适用

| ✅ 适合 | ❌ 不适合 |
|---|---|
| 电商带货短视频提示词（全类目） | 需要直接生成、剪辑、配音、拼接视频 |
| TikTok Shop 美区 / 中国抖音双平台 | 需要 100% 锁脸（模型能力边界，建议强参考通道） |
| 产品图与成片一致性要求高 | 需要替代平台官方广告审核或法务合规审核 |
| 需要规避尺寸/形态/社区准则/广告误导扣分 | 需要生成非带货类影视短片（请用对应导演 Skill） |
| 想复用一套可审计的提示词质量体系 | 需要保证任何模型输出 100% 无违规（最终以成片与平台审核为准） |

---

## 适用类目

- 家居日用、节庆装饰、毛毡树/墙贴/平面气球
- 美妆个护、香水、精华、面霜、美容仪
- 3C 数码、充电线、支架、小家电
- 服饰鞋包、母婴玩具、食品饮料
- 工具汽配、露营装备、办公用品

**换类目不需要换 Skill**：换产品图、Listing 字段和 `Product form factor` 即可；合规与校验规则全局生效。

---

## 仓库结构

```text
muse-video-prompt-skill/
├── SKILL.md                              # 入口：34 条铁律 / 9 组 / 工作流
├── README.md
├── CHANGELOG.md                          # 版本演进
├── LICENSE                               # MIT
├── references/
│   ├── douyin-ecommerce-compliance-2026-12.md # ★ 抖音平台规则 + 中国法律双层规则
│   ├── muse-video-2.md                   # ★ Muse2 三模式 + edit/extend + 10000字符
│   ├── tiktok-us-compliance-2026-12.md   # ★ 美区合规（22 项自检）
│   ├── tiktok-us-size-fidelity-2026-12.md# ★ 尺寸比例真实性
│   ├── tiktok-us-community-ad-2026-12.md # ★ 社区准则 + 广告政策
│   ├── ecommerce-universal-engine.md     # ★ 一致性 + 重力 + 协议 12
│   ├── prompt-template.md                # ★ 5L 模板 + 47 项闸门
│   ├── model-notes.md                    # 模型能力边界
│   ├── personal-defaults.md / consistency.md
│   ├── dialogue.md                       # ★ 普通话/方言真人化口播
│   └── cases/                            # 实测翻车复盘
├── bin/
│   ├── validate_ecommerce_prompt.py      # ★ 确定性硬检
│   ├── extract_frames.py
│   └── stitch.py
├── scripts/
│   ├── install.ps1
│   └── sync_to_github.ps1
├── tests/
│   └── test_validator_cn.py              # ★ 抖音规则/口播回归测试
└── assets/                               # 联系 / 赞赏二维码
```

---

## 实测与质量

- 美区 51 inch flat balloon 违规复盘 → 新增 **Product Form Factor Lock + Scale Guard**
- 40.5"x27.5" DIY 毛毡树尺寸违规复盘 → 新增 **比例换算一致性校验**
- TikTok 社区准则/广告误导性内容 → 新增 **Community & Ad Integrity Lock**
- Muse Video 2.0 参数核对 → 新增 **edit / extend / 默认 5 秒 / 10000 字符上限 / 20 图 + 5 视频 + 5 音频**
- 美区紧凑模板约 7555 字符；Muse2 多素材样例 7687 字符通过校验
- 11688 字符、61 秒、1080p、31 个素材、缺 First-Frame Lock、缺 Reference Manifest 均能被校验脚本拦截
- 抖音规则：平台规则 + 法律双层（含 2026-12-23 严重违规营销细则、2026-12-28 核对）
- 抖音口播：普通话正例 + 四川话/普通话对照正例通过；绝对化、医疗功效、价格违规、机械播音腔、超长句、英文口播、方言缺对照、受管制类目门禁缺失均被拦截
- 回归测试：`python -m unittest discover -s tests -v`（13 项通过）

> 详细演进见 [CHANGELOG.md](CHANGELOG.md)；Muse Video 2.0 参数说明见 [references/muse-video-2.md](references/muse-video-2.md)。

---

## 常见问题

**Q：它是什么模型都能用吗？**  
A：当前专门适配 Muse Video 2.0 家族（`muse-video-2.0` / `-edit` / `-extend`）与旧版 `muse（按秒计费）` / `muse（按条计费）`；提示词质量规则可迁移，但模型参数需以对应平台文档为准。

**Q：为什么美区必须填 Listing 尺寸和 Product form factor？**  
A：这不是“写不写数字”的问题。平台看的是成片视觉是否与 Listing 一致；Listing 尺寸未知或形态分类错误是真实扣分原因。当前版本对缺失尺寸/形态直接硬拦截。

**Q：为什么提示词限制 10000 字符？**  
A：Muse Video 2.0 的 `muse-video-2.0` / `-edit` / `-extend` 的 `prompt` 最多 10000 字符。模板已压缩，脚本会检查整个 prompt 字符串。

**Q：能保证生成的视频不违规吗？**  
A：提示词层已把可机检的 Listing、形态、比例、社区准则、广告政策、Muse2 参数全部前置锁死；平台最终判定看生成模型输出的实际画面，因此投放前仍要过画后复测与人工审核。

---

## 支持作者

如果这个项目让你少改一遍提示词、少一次返工、少一个合规隐患，欢迎点一个 ⭐ Star，让更多做电商视频的人看到。Star 不收费，但对开源作者是继续更新的最大反馈。

<p align="center">
  <img src="assets/wechat-contact.jpg" width="260" alt="作者微信二维码">
</p>

扫码添加微信，交流 Muse 提示词写法与电商带货视频落地经验；添加时建议备注「Muse」。

<p align="center">
  <img src="assets/reward-qr-2026.jpg" width="260" alt="赞赏码：点赞支持的人都发财">
</p>

<p align="center"><i>「点赞支持的人都发财！！」</i></p>

- 本项目完全免费开源，所有功能、文档、脚本均可自由使用
- 赞赏完全自愿，不构成付费服务或购买关系
- 扫码添加微信仅为技术交流，不承诺一对一答疑或定制开发
- 不通过任何渠道售卖本项目代码、教程或「内部版」

---

## 使用与署名要求

本项目以 **MIT License** 发布，允许自由使用、修改、商用与再分发。

任何复制、分发、衍生或二次发布的版本，**必须保留版权声明与来源**：

```text
Copyright (c) 2026 Ayanlin1688
https://github.com/Ayanlin1688/muse-Tiktok-Skill
```

- 自己用/团队内部用：保留 `LICENSE` 即可
- 发布到自己的仓库 / 打包分发 / 商用交付 / 对外教学：README 或说明页明确标注来源链接
- 请勿删除或替换 LICENSE 中的版权声明、抹去作者署名或声称原创

---

## License

[MIT](LICENSE) © 2026 Ayanlin1688

<p align="center">
  <sub>只产提示词，把生成交给你自己的工具。</sub>
</p>
