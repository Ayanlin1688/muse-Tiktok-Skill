---
name: muse-video-prompt-skill
version: 9.0.0-universal-master
author: Ayanlin1688
source: https://github.com/Ayanlin1688/muse-Tiktok-Skill
license: MIT (attribution required — retain copyright notice and source)
description: |
  Muse 内置视频（Muse Video）全类目电商带货提示词工厂 · v9.0 多模态主从分层与跨段防变异大师版。
  只产「可直接粘贴的爆款提示词脚本」，生成由用户自己的工具完成。
  核心能力：
  ① 主参考图绝对统治法则（Master Reference Dominance）：彻底解决多图输入时模型将局部特写（如底座）与全貌混淆缝合成怪异变异产品的致命缺陷。
  ② 多段拼接全状态遗传链（Multi-Segment Invariant Inheritance Chain）：20秒/30秒多段（2×10s/3×10s）无论怎么拼接，强制继承同一物理实例，杜绝二次/三次改变。
  ③ 首帧像素级图钉锁（0.0s First-Frame Anchor Lock）：开场 0 秒第一毫秒即死磕主参考图 1 几何外观，严禁模型扩散随机脑补。
  ④ 发光凹槽与机械外壳硬边界锁（Emissive Inset & Housing Boundary）：强光凹嵌在黑机身长槽内发射，外壳轮廓与把手100%保持锐利不透明边缘，绝不被强光洗白吞噬。
  ⑤ 机械折叠与活动关节定态锁（Mechanical Joint Stance）：写死两端 90° 直角磁吸折叠脚工况，防止模型抹除铰链关节。
  ⑥ 三段式几何比例冻结锁（Tri-Zone Proportion Freeze）：写死各色彩与结构区段的比例（中段60%黑、两端各20%红把手），防止模型颠倒配色。
  ⑦ 反通用先验排除锁（Anti-Category-Prior Hijack）：彻底解决换品类时模型调用预训练泛化错误（如工作灯变横梁吊灯、气球树变游泳圈挂架）的核心顽疾。
  ⑧ 3D 装配密度与几何轮廓锁（Assembly Density Lock）：针对拼装/多层产品，锁死层叠无垂直缝隙、完全包覆内部支撑、饱满实心轮廓。
  ⑨ 跨分镜单实例守恒锁与跨场景人物绝对身份证：多镜头切换产品绝不变异，多场景剧情人物脸型与衣服100%冻结复用。
  ⑩ 双平台物理级硬隔离：TikTok 美区纯英文 + 地道美式口播 + Listing 防 Mismatch 声明（零尺寸数字防扣8分）；抖音纯中文 + 普通话/方言口播 + 广告法极限词过滤。
  ⑪ 26 项交付闸门 + 确定性校验脚本 bin/validate_ecommerce_prompt.py 自动拦截。
  Use when asked to Muse提示词、电商带货提示词、全类目实拍脚本、Muse电商、多模态参考生视频、产品一致性、人物一致性、换品类提示词、Muse防违规、Muse带货脚本。
---

# Muse 提示词工厂 · v9.0 全类目通用大师版

## 定位
只产**电商带货提示词**。核心目标三件事：**多图输入绝不缝合变异、20s/30s多段拼接绝不发生二次三次改变、人物全程一致、画面像真机实拍**。

生成、剪辑、拼接由用户自己的工具完成，本 skill 不碰。

## 十一条写死铁律（任何品类 100% 强制）

1. **主参考图绝对统治法则（Master Reference Dominance）★★★ 多图核心**
   - 必须显式声明 `@Image1` 是产品 3D 全貌、轮廓和配色的**唯一主法定基准**；其余 `@Image2-@Image4` 仅为辅助细节视角，绝对禁止篡夺或重组 `@Image1` 的主体外观！
2. **多段拼接全状态遗传链（Multi-Segment Invariant Inheritance Chain）★★★ 跨段核心**
   - 20s（2×10s）或 30s（3×10s）拼接时，后续每段开头强制嵌入继承声明，L2 主体锁段落**逐字原样复用**，严禁在段落交界处重新采样导致二次或三次改变！
3. **首帧像素级图钉锁（0.0s First-Frame Anchor Lock）**
   - 0.0 秒开场第一帧，产品 3D 几何、黑红三段式与正面凹槽黄色发光面必须 100% 锚定主参考图 1。
4. **发光凹槽与机械外壳硬边界锁（Emissive Inset & Housing Boundary Lock）**
   - 强光必须凹嵌在黑色机身凹槽内发光；黑色外壳与红色把手轮廓始终保持 100% 不透明物理边缘，光芒绝不吞噬外壳，绝不退化成光管。
5. **机械折叠与活动关节定态锁（Mechanical Joint Stance Lock）**
   - 铰链、折叠脚、旋转支架必须显式写死当前工作姿态（如两端黑色底座向同侧折成 90° 直角平贴钢板），严禁模型抹除关节。
6. **三段式几何与色彩比例冻结锁（Tri-Zone Proportion Freeze）**
   - 写死黑红黑分区占比（中段 60% 哑光黑嵌黄色发光条 + 两端各 20% 鲜红圆柱套管 + 两端外侧黑色折叠座），禁颠倒变形。
7. **反通用先验排除锁（Anti-Category-Prior Hijack）**
   - 正向段禁用通用大词，必须拆解出独特的 3D 物理结构定义；限制清单显式负向封杀常见误判形态。
8. **3D 几何装配密度与轮廓锁（Assembly Density Lock）**
   - 组装与多层产品（气球树、积木、挂件树）必须锁死「层叠紧密咬合零垂直缝隙、完全包覆隐藏中心支架、实心饱满圆锥轮廓」，绝不中空露柱。
9. **跨分镜单实例守恒锁与跨场景人物绝对身份证**
   - 无论切镜、推拉或转场（机舱/后备箱/车库），同一物理实体绝不更换型号；人物脸型、发饰与穿戴衣物纹理 100% 逐字冻结复用。
10. **三层动作安全分级（Tier 1 微动 / Tier 2 单动作 / Tier 3 高危连续拆装封杀）**
11. **iPhone 17 Pro Max 实拍蒸馏光学 + 零违规防火墙**
    - 原生直出 bt709、自然过曝、手持微糊；零尺寸数字防 Mismatch 扣 8 分。

## 唯一交付物：四块标准结构

1. **一句话说明**：平台 / 品类档位（T1–T5）/ 画幅 9:16 / 时长 / 语言。
2. **一致性与反先验锁表**：产品 3D 几何与装配密度 + 反先验排除项 + 人物身份证 + 跨镜头守恒声明 + 动作分级。
3. **可直接复制的提示词正文**（代码块；超 10 秒则给分段接续版）。
4. **风险与合规提示**：2–4 条（AIGC 标注、参考图裁剪、锁脸边界）。

## 五步工作流

1. **看图识品与反先验定义**：读参考图，提取产品 3D 几何特征与装配密度，判定通用误判先验并建立排除项，判定 T1–T5 档位。
2. **平台路由**：按用户指定平台套入对应语言、人设、场景与合规红线。
3. **装配 5L 模板**：合入 L1 帧基 + L2 主体锁（含反先验与跨镜头守恒）+ L3 场域 + L4 演进（三层动作与 0.0s 钩子）+ L5 闸门（见 `references/prompt-template.md`）。
4. **过 26 项交付闸门**：逐项自检，并运行 `bin/validate_ecommerce_prompt.py` 做确定性拦截。
5. **交付**：按四块结构输出，不擅自润色用户定稿。

## 文件地图

| 需要什么 | 读哪个 |
|---|---|
| ★ 全类目一致性协议 + 反通用先验 + 3D装配锁 + T1–T5 槽位 | `references/ecommerce-universal-engine.md` |
| ★ 5L 装配结构 + 26 项交付闸门 + 15 条现象改法 | `references/prompt-template.md` |
| ★ 双平台硬隔离矩阵 + 爆款 0–3s 钩子库 + 违规红线 | `references/douyin-vs-tiktok-rules.md` |
| 我的默认项全表 | `references/personal-defaults.md` |
| 四档对白写法 | `references/dialogue.md` |
| 人物一致性写法 | `references/consistency.md` |
| 能力边界 → 写法要求 | `references/model-notes.md` |
| 实测案例库（含工作灯与气球树复盘） | `references/cases/INDEX.md` |
| 确定性校验脚本 | `bin/validate_ecommerce_prompt.py` |
