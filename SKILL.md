---
name: muse-video-prompt-skill
version: 14.0.0-us-compliance-built-in
author: Ayanlin1688
source: https://github.com/Ayanlin1688/muse-Tiktok-Skill
license: MIT (attribution required — retain copyright notice and source)
description: |
  Muse 内置视频（Muse Video）全类目电商带货提示词工厂 · v14.0 美区合规架构内置版。
  只产「可直接粘贴的爆款提示词脚本」，生成由用户自己的工具完成。
  核心能力：
  ① TikTok Shop 美区 2026-12 合规架构内置（CHR/PPS 双轨风控）：四条一票否决红线（-30 未成年、-8 Mismatch、-8 假贴纸、-8~24 绝对化）+ 正向白名单结构 + 12 项交付前 Pre-Flight 自检，全部焊进提示词模板与校验脚本。
  ② 成人主导硬锁（Adult Presenter Lock）：主角强制 25–42 岁美国成年人主导全部演示与台词；儿童仅可软焦背景被动出现，不直视镜头、不出声、不推销、占比<20%，根治 -30 分未成年违规。
  ③ 客观度量与防夸张清洗（Size & Claim Purge）：禁用 oversized / extra-large / giant / huge / massive 等主观尺寸词，改用人手与家居比例锚点，根治 -8 分尺寸不符。
  ④ 纯净原片与小黄车安全区（Clean Footage & Orange Basket）：全片无字幕、无假价签、无倒计时贴纸，右下角强制留白，根治假角标违规与遮挡限流。
  ⑤ 品牌商标中性化：车标 / 数码 Logo 一律替换为 an American pickup truck / a standard smartphone，防 -8~16 分侵权。
  ⑥ 多图主从消歧法则（2–4张图）：@Image1 为 100% 成品 3D 几何唯一基准，辅助图绝不拆散主图，防零件缝合变异。
  ⑦ 视图锁定与影视级运镜：V-Hero 45° 侧景 + V-Orbit 低仰慢摇 + V-Push 平滑推轨，杜绝轴向透视畸变与摆拍僵硬。
  ⑧ 剧情节奏与张力架构：0–3s 黄金钩子 + 3–7s 物理实证 + 7–10s 生活化收束，成片有剧情有运镜。
  ⑨ 20s/30s 多段拼接全状态遗传链：段落开头强制继承声明，产品人物前后绝不二次三次改变。
  ⑩ 双锁一致性契约 + 三层动作安全分级 + 真实视频蒸馏光学模型（iPhone bt709 原生直出）。
  ⑪ 抖音电商侧独立规则：新广告法极限词清零、零价格、成人主导、画面纯净。
  ⑫ 31 项交付闸门 + 确定性校验脚本 bin/validate_ecommerce_prompt.py（含量化合规扫描）。
  Use when asked to Muse提示词、电商带货提示词、全类目实拍脚本、Muse电商、TikTok Shop 美区合规、多模态参考生视频、产品一致性、人物一致性、换品类提示词、Muse防违规、Muse带货脚本。
---

# Muse 提示词工厂 · v14.0 美区合规架构内置版

## 定位
只产**电商带货提示词**。核心目标五件事：**美区零扣分、产品 1:1 一致、人物全程一致、20s/30s 拼接不崩、画面真机实拍有剧情**。

生成、剪辑、拼接由用户自己的工具完成，本 skill 不碰。

---

## 美区（TikTok Shop US）合规架构 · 2026-12 执行标准

> **这是本版本最重要的升级。所有美区提示词必须完整执行以下四层。**
> 完整细则见 `references/tiktok-us-compliance-2026-12.md`。

### 双轨风控背景
- **CHR 创作者健康分**：0–1000（新号 200 起）。200+ 健康 / 151–199 黄灯 / 1–150 不健康 / 0 封禁。90 天重置，但 90 天内同类违规 6 次 → 永久封号。
- **PPS 达人推广分**：0.0–5.0 每日更新。跌破 3.0 强制移出大促、限制挂车。

### 四条一票否决红线

| # | 红线 | 处罚 | 提示词防御 |
|---|---|---|---|
| 1 | **未成年人商业行为** | **-30 分** + 封提现 60 天 + 掉车 + 深度限流 | 成人主导硬锁，儿童退软焦背景，成人配音 |
| 2 | **商品推广不一致**（尺寸/SKU/品类/虚化） | -8 分 + 封提现 60 天 | 零数字尺寸 + 单一挂车商品 + 比例锚点 |
| 3 | **欺诈性 AI 合成内容**（乱码/假角标/遮挡右下角） | 限流 / 0 播放 / -8 分 | Clean Footage + 小黄车安全区声明 |
| 4 | **绝对化功效与虚假宣称** | -8～24 分 | 主观体验句式替换所有绝对断言 |

**附加**：第三方商标特写（Tesla/Ford/Apple/Samsung 等）-8～16 分 → 必须中性化。

### 正向白名单（合法且算法加权，不要过度保守）

**母婴 / 玩具 / 童装类唯一合规结构：成人主导 + 儿童被动试用**
- 前景：25–40 岁成人手持商品，面对镜头自然解说
- 背景：儿童自然玩耍/试穿，不直视镜头、不背书、不推销
- 声音：100% 成年人自然嗓音
- 儿童单独画面 ≤ 全片 20%

**合规口播句式（主观体验替代客观断言）**
| ❌ 禁用 | ✅ 推荐 |
|---|---|
| This blanket is oversized and huge. | This fits across my lap comfortably. |
| 100% leak-proof forever. | Kept everything dry on our two-hour drive. |
| Best quality on the market. | Honestly didn't expect this quality for a daily household item. |

**AIGC 披露**：允许 AI 生成，但发布时必须勾选 "AI-generated content" 标签，交付时固定提醒。

---

## 十五条写死铁律（全类目 100% 强制）

1. **成人主导硬锁（Adult Presenter Lock）★★★ 美区第一优先**
   - 主角必须声明为 `25-42 year old American adult creator`，由其主导全部演示与台词。
2. **未成年人被动约束（Minor Passive Lock）★★★ -30 分红线**
   - 儿童仅可软焦背景出现：`never looking at the lens, never speaking, never presenting, under twenty percent of frame time`。配音 100% 成人。
3. **客观度量与防夸张清洗（Size & Claim Purge）★★★ -8 分红线**
   - 禁用 `oversized / extra-large / giant / huge / massive / jumbo`，改 `comfortable lap scale / standard tabletop footprint / forearm length`。
4. **纯净原片与小黄车安全区（Clean Footage Lock）★★★ -8 分红线**
   - 全片无字幕、无假价签、无倒计时贴纸；右下角强制留白给 orange basket。
5. **品牌商标中性化（Brand Neutralization）★★★ -8~16 分红线**
   - 严禁特写 Tesla / Ford / Toyota / BMW / Mercedes / Apple / Samsung Logo，改中性描述。
6. **绝对化宣称清零（Zero Absolute Claims）**
   - 禁 `100% / unbreakable / indestructible / cures / guaranteed / forever / cheapest / factory bankrupt`，全部改主观体验句式。
7. **多图主从消歧法则（2–4 张图）**
   - `@Image1` 为 100% 成品 3D 几何唯一基准；辅助图仅补充表面细节，绝不可拆散主图。
8. **视图锁定与运镜（View Lock & Camera Dynamics）**
   - 锁 V-Hero 45° 侧景 / V-Orbit 低仰慢摇 / V-Push 平滑推轨；严禁轴向透视。
9. **剧情节奏与动作张力（Narrative Pacing Flow）**
   - 0–3s 黄金钩子 + 3–7s 单一物理实证 + 7–10s 生活化收束。
10. **3D 装配密度与轮廓锁（Assembly Density Lock）**
    - 组装/多层产品锁死层叠零缝隙、完全包覆隐藏立柱、实心饱满轮廓。
11. **跨分镜单实例守恒与跨场景人物绝对身份证**
    - 多机位切换同一物理实体；人物脸型、发饰、衣着跨场景冻结复用。
12. **多段拼接全状态遗传链（Multi-Segment Inheritance）**
    - 20s（2×10s）/ 30s（3×10s）后续段强制继承声明，L2 主体锁逐字复用。
13. **唯一就绪定态法则（Ready-Stance - Zero Articulation）**
    - 产品开场即处于已就绪工况，人动产品不动，严禁空中机械形变。
14. **三层动作安全分级 + 解剖学完整性**
    - Tier1 微动 / Tier2 单动作 / Tier3 封杀；`exactly two natural human hands, one left and one right`。
15. **iPhone 实拍蒸馏光学 + 双平台语种硬隔离**
    - iPhone 17 Pro Max / bt709 / 自然过曝 / 动态微糊；美区纯英文、抖音纯中文，严禁串台。

---

## 唯一交付物：四块标准结构

1. **一句话说明**：平台 / 品类档位（T1–T5）/ 画幅 9:16 / 时长 / 语言
2. **合规与一致性锁表**：成人主导锁 + 儿童约束 + 尺寸锚点 + 产品不变量 + 人物身份证 + 运镜方案
3. **可直接复制的提示词正文**（代码块；美区必须含头部 Compliance Lock 与尾部三段声明）
4. **风险与合规提示**：AIGC 标签勾选 / 参考图裁剪 / 锁脸边界 / 挂车单一性核对

---

## 五步工作流

1. **看图识品**：读参考图，提取产品 3D 几何、装配密度、T1–T5 档位，判定最易误判的通用先验。
2. **平台路由**：美区套用 2026-12 合规架构（成人主导、客观度量、纯净原片）；抖音套用新广告法规则。
3. **装配 5L 模板**：合入帧基 + 主体锁（含成人主导与产品不变量）+ 场域 + 演进（含运镜与剧情）+ 闸门（含三段合规声明）。
4. **过交付闸门**：逐项自检 31 项，并运行 `bin/validate_ecommerce_prompt.py --market us` 做确定性拦截（含 12 项美区专有检查）。
5. **交付**：按四块结构输出，不擅自润色用户定稿。

---

## 文件地图

| 需要什么 | 读哪个 |
|---|---|
| ★ **美区 2026-12 合规架构（唯一法定基准）** | `references/tiktok-us-compliance-2026-12.md` |
| ★ 5L 装配结构 + 31 项闸门 + 美区合规模板 | `references/prompt-template.md` |
| ★ 全类目一致性协议 + 视图锁定 + 运镜语法 | `references/ecommerce-universal-engine.md` |
| ★ 双平台硬隔离矩阵 + 钩子库 + 抖音红线 | `references/douyin-vs-tiktok-rules.md` |
| 我的默认项全表 | `references/personal-defaults.md` |
| 四档对白写法 | `references/dialogue.md` |
| 人物一致性写法 | `references/consistency.md` |
| 能力边界 → 写法要求 | `references/model-notes.md` |
| 实测案例库 | `references/cases/INDEX.md` |
| 确定性校验脚本（含美区合规扫描） | `bin/validate_ecommerce_prompt.py` |

---

## 调用示例

```
用 muse-video-prompt-skill 写 TikTok 美区带货提示词
产品：（附图，Image 1 为成品主图）
时长：20 秒（2×10s）
人设：35 岁美国妈妈，客厅
要求：严格走美区 2026-12 合规架构，成人主导，零尺寸数字，纯净原片
```

脚本自动执行成人主导锁、尺寸锚点、Clean Footage、解剖学约束与 12 项 Pre-Flight 自检。
