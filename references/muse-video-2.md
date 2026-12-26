# Muse Video 2.0 模型能力与提示词装配（2026-12-26）

> 本文件是 `muse-video-prompt-skill` 的**模型能力层**。
> Muse Video 2.0 在 Muse Video 1.0 基础上新增：文生视频、首帧图生视频、多素材参考；输出固定 720P；单条时长 1–60 秒可选。
> 本 skill 仍然只产提示词，不调用生成接口、不生成视频。

---

## 一、模型路由

| 用户说法 | 路由 | 关键限制 |
|---|---|---|
| 未指定 / 说 `Muse Video 2.0` / `Muse 2.0` / `Muse视频2.0` | **Muse Video 2.0（默认）** | 固定 720P；时长 1–60s；支持文生视频 / 首帧图生视频 / 多素材参考（图片+视频+音频合计 ≤30） |
| 明确说 `Muse Video 1.0` / `旧版 Muse` | **Muse Video 1.0 兼容模式** | 沿用旧版规则：单条约 10 秒；仅图片参考；不支持音频输入（历史实测口径） |

**交付前必须写清当前路由。** 不明确写模型版本时，默认按 Muse Video 2.0 出提示词。

---

## 二、Muse Video 2.0 能力表

| 能力 | 支持情况 | 对提示词的要求 |
|---|---|---|
| **文生视频（Text-to-Video）** | 支持 | 无参考素材；需用文字完整定义产品、人物、场景、动作、镜头和光线；产品一致性风险高于参考图模式 |
| **首帧图生视频（First-Frame Image-to-Video）** | 支持 | `@Image1` 固定为第一帧；后续运动从第一帧自然延续，禁止重设第一帧产品/人物/背景 |
| **多素材参考（Multi-Reference）** | 支持 | 图片、视频、音频可混合参考，**合计最多 30 个**；每个素材必须声明参考角色 |
| **输出分辨率** | **固定 720P** | 提示词锁定 `720P`；不要请求 1080P / 4K / 8K 输出 |
| **时长** | **单条 1–60 秒可选** | L4 时间轴必须覆盖用户指定时长；超过 60 秒拆成多条或分段续接 |
| **画幅** | 9:16 / 16:9 / 1:1 等按平台支持填写 | 画幅写在 L1 首行 + Generation Lock |
| **音频参考** | 作为多素材参考输入的一部分 | 只声明参考角色（音色/节奏/配乐/环境声）；不得冒充真人代言或使用儿童推销音色 |
| **视频参考** | 作为多素材参考输入的一部分 | 只声明参考运镜/动作/节奏/场景气质；不得把视频里的其他商品身份混入目标产品 |

> 以上能力来自用户本轮提供的 Muse Video 2.0 模型说明；未提供的接口字段、价格、可用地区、并发上限不在本 skill 内编造。

---

## 三、强制块：Muse Video 2.0 Generation Lock

Muse Video 2.0 提示词开头必须有（放在市场合规锁之后、Listing Spec Lock 之前）：

```text
[Muse Video 2.0 Generation Lock]
Model: Muse Video 2.0
Mode: {Text-to-Video | First-Frame Image-to-Video | Multi-Reference}
Output resolution: 720P (fixed)
Duration: {N} seconds (1–60 seconds)
Aspect ratio: {9:16 | 16:9 | 1:1}
Reference manifest: Images {i} / Videos {v} / Audio {a} = total {t} / 30
```

要求：
- `Model` 必须是 `Muse Video 2.0`；
- `Mode` 只能是三种之一；
- `Output resolution` 必须是 `720P (fixed)`；
- `Duration` 必须在 1–60 之间；
- `Reference manifest` 的 `t` 必须等于 `i + v + a` 且 `t ≤ 30`；
- 文生视频 `i=0, v=0, a=0`；
- 首帧图生视频至少有 `@Image1`（`i ≥ 1`）；
- 多素材参考至少 1 个参考素材（`t ≥ 1`），最多 30 个。

---

## 四、三种模式的提示词骨架

### 4.1 模式 A：文生视频（Text-to-Video）

```text
[TikTok Shop US Compliance Lock — December 2026 · Size Fidelity Edition]
[Community & Ad Integrity Lock — December 2026]
[Muse Video 2.0 Generation Lock]
Model: Muse Video 2.0
Mode: Text-to-Video
Output resolution: 720P (fixed)
Duration: {N} seconds (1–60 seconds)
Aspect ratio: 9:16
Reference manifest: Images 0 / Videos 0 / Audio 0 = total 0 / 30

[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]
...
[L1 Frame Base] Vertical 9:16, 720P, {N} seconds. ...
[L2 Subject Lock] ...
[L3 Set Field] ...
[L4 Beat Flow] 0–{N}s ...
[L5 Gate] ...
```

文生视频缺少产品参考图，必须：
- 用文字把产品几何、材质、颜色、配件、支撑方式写全；
- 不编造 Listing 未提供的细节；
- 交付时明确提示：文生视频产品一致性弱于首帧/多素材参考模式，重要商品优先用首帧图生视频或多素材参考。

### 4.2 模式 B：首帧图生视频（First-Frame Image-to-Video）

```text
[Muse Video 2.0 Generation Lock]
Model: Muse Video 2.0
Mode: First-Frame Image-to-Video
Output resolution: 720P (fixed)
Duration: {N} seconds (1–60 seconds)
Aspect ratio: 9:16
Reference manifest: Images 1 / Videos 0 / Audio 0 = total 1 / 30
```

在 L2 开头加：

```text
First-Frame Lock: @Image1 is the exact first frame. The opening frame must match @Image1 in product shape, proportions, colors, material, lighting, background and camera position. Motion begins from @Image1; do not redesign, replace or zoom-reinterpret the first frame.
```

要求：
- `@Image1` 只能是首帧，不要同时把它声明成“随便参考”；
- 运动从首帧自然延续；产品颜色、形状、数量、位置不在后续帧突变；
- 首帧里已有的产品尺寸比例不能通过后拉/推近改变；
- 如果用户还要上传更多参考素材，明确放到多素材参考模式，不要混用未声明的首帧角色。

### 4.3 模式 C：多素材参考（Multi-Reference，图片 + 视频 + 音频合计 ≤30）

```text
[Muse Video 2.0 Generation Lock]
Model: Muse Video 2.0
Mode: Multi-Reference
Output resolution: 720P (fixed)
Duration: {N} seconds (1–60 seconds)
Aspect ratio: 9:16
Reference manifest: Images {i} / Videos {v} / Audio {a} = total {t} / 30

[Reference Manifest — MUSE2]
@Image1 = {product hero / exact product identity: shape, material, color, quantity}
@Image2 = {product detail: texture, seams, label, accessories}
@Video1 = {motion / camera / blocking / pacing reference ONLY — do not copy its product identity unless it is the same listing product}
@Audio1 = {voice tone / pacing / music mood reference ONLY — adult voice only, no misleading claims}
...
Total materials: {t} / 30. No undeclared references.
```

**参考角色铁律：**
1. `@Image1` 永远是产品身份第一基准；其他图片只补细节。
2. `@Video` 只参考运镜、动作节奏、构图或场景气质；若参考视频里出现别的商品，必须写明“只参考运镜/节奏，不参考商品身份”。
3. `@Audio` 只参考音色、节奏、配乐或环境声；不得用音频参考生成儿童推销/虚假代言/未经授权的名人声音；口播内容必须符合市场合规。
4. 每个 `@` 素材必须登记到 Reference Manifest；未声明角色的素材不得使用。
5. 总数 `i + v + a ≤ 30`；超过 30 时先删减/合并参考素材，不得假装超限提交。
6. 音视频参考与 Listing 冲突时，以 Listing 真实商品和本次提示词的产品锁为准。

---

## 五、时长节拍（1–60 秒）

> Muse Video 2.0 单条最长 60 秒；Muse Video 1.0 沿用旧版约 10 秒。时长变长时，增加的是“受控节拍”，不是高危连续拆装。

| 时长 | 结构建议 |
|---|---|
| 1–5s | 0–20% 钩子 / 20–75% 单一受控实证 / 75–100% 自然收束 |
| 6–15s | 0–20% 钩子 / 20–70% 单一受控实证 / 70–100% 生活化收束（原有 10s 模板归此档） |
| 16–30s | 0–3s 钩子 / 3–20s 2–3 个受控微动作 / 20–30s 生活化收束 |
| 31–60s | 0–3s 钩子 / 3–15s 建立场景与产品 / 15–45s 多个受控实证节拍 / 45–60s 收束与记忆点；每个 5–8s 只做一个主要动作 |

**硬限制：**
- 单条提示词 `Duration` 必须 1–60 秒；
- >60 秒：拆成多条（每条 ≤60s）或走多段接续；
- 时长再长，Tier 3 高危连续拆装仍禁止；不要写“60 秒里连续拆装 20 次”。

---

## 六、与 v18 合规架构叠加

Muse Video 2.0 **不会绕过**原有约束，全部继续生效：

- 美区：`[TikTok Shop US Compliance Lock]` + `[Community & Ad Integrity Lock]` + `[Listing Spec Lock — Size, Form Factor & Proportion Fidelity]` + 重力四锁 + Perspective/Quantity/2D Flatness/Scale Guard/Form Factor Lock；
- Listing 尺寸未知 → 硬错误，禁止投放；
- 51 inch flat balloon 等平面商品 → 必须 `flat balloon`，禁止 full standing 3D assembled；
- 儿童 / 健康 / 广告误导性内容限制继续执行；
- 多素材参考里的图片、视频、音频也受同样的合规限制。

---

## 七、校验脚本行为

`bin/validate_ecommerce_prompt.py` 检测到提示词含 `Muse Video 2.0` 或 `[Muse Video 2.0 Generation Lock]` 时自动启用 Muse2 检查：

- 缺少 `[Muse Video 2.0 Generation Lock]` → 错误；
- `Output resolution` 不是 720P → 错误；
- `Duration` 不在 1–60 秒 → 错误；
- `Reference manifest` 总数超过 30 → 错误；
- `Mode` 不在三种支持模式内 → 错误；
- 首帧图生视频缺少 `@Image1` / `First-Frame Lock` → 错误；
- 多素材参考缺少 `[Reference Manifest — MUSE2]` 或总数量不符 → 错误；
- 文生视频却声明了参考素材 → 错误；
- 旧版 Muse Video 1.0 提示词不走 Muse2 检查（保留旧规则）。
