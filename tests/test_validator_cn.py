"""抖音电商规则 / 普通话 / 方言 / 口播真人化 校验回归测试。"""

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "bin" / "validate_ecommerce_prompt.py"

spec = importlib.util.spec_from_file_location("validate_ecommerce_prompt", VALIDATOR)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(mod)


GOOD = """【商品规格锁】
商品标题：加厚沙发抱枕 | SKU：奶茶色 / 45×45cm | Product form factor：3D dimensional | Presenter height：165 cm | Listing 尺寸：45 x 45 cm | 件数/套装：1个 | 材质：聚酯纤维 | 颜色：奶茶色 | 配件：无。
比例锚点：约 0.27 个成人身高（45cm ÷ 165cm），产品与人物同一深度平面，产品高度不放大。
Scale Guard：不把产品显大或显小，镜头平视自然距离，产品高度不超过 Listing 尺寸。
Form Factor Lock：保持挂车抱枕真实立体形态，不放大、不变形、不改变厚度。
【抖音电商合规锁】
商品与Listing/商详一致：品牌、规格、数量、材质、颜色、配件、产地、保质期均以真实商品和详情页为准，不货不对板。
宣称边界：只表达真实商品功能和第一人称使用感受；价格、优惠、销量、评价、资质、认证均以真实信息为准；特殊类目按实际资质、批准文件及平台准入呈现；AI生成内容按平台要求标识；不侵权、不误导。
【口播真人化锁】
口播语言：标准普通话
说话人：中国本土成年人，自然生活口吻，像对朋友边做边讲
口播风格：短句、口语、自然停顿与换气，允许轻微重复或自我修正，像日常说话一样自然随性。
语速句长：按 2.5–3 字/秒估算；单句建议 ≤18 字，硬上限 25 字。
【L1 帧基】9:16 竖屏，10 秒。Apple iPhone 17 Pro Max 主摄原生直出，bt709 手机色彩，深景深全画面清晰，自然自动曝光，轻微手持呼吸晃动与手腕移动动态微糊。
【L2 主体锁 · 产品】全片仅同一件挂车抱枕。
物理不变量：磨砂绒面聚酯纤维、方形饱满轮廓、奶茶色连续面料、拉链与内胆白名单、约0.27个成人身高。
反通用先验：它是方形沙发抱枕，不是靠垫套或毛绒玩具。跨切镜保持同一型号、同一数量、同一形态。
【重力锚定与接触锁】支撑方式：平稳放在客厅沙发上。接触处有柔和接触阴影，周围布面连续，边缘有遮挡交界；产品不被画成半透明叠加。
深度层序：人物明确站在产品前方，产品不切过身体、手臂、手掌。
尺度恒定：产品相对人物视觉高度保持约0.27个成人身高固定，不缩放、不突变。
【L2 人物】中国本土成年女性，32岁，低马尾，细金耳钉，米色针织上衣，深色休闲裤，全程保持。自然微表情，真实毛孔、细发；成人主导讲解，儿童仅作生活背景自然活动，不单独推销。
【L3 场域】真实中国家庭客厅，窗边自然光为主光，室内暖光为辅，四件静止日常杂物，全程不动。
【L4 演进】
开头（黄金钩子）：她手已托着抱枕按压表面，自然开口：“这个抱枕摸着挺厚实。”
中段（单一实证）：她用右手轻压抱枕边角再松开，抱枕慢慢回弹，自然接一句：“靠着追剧，脖子舒服多了。”
结尾（生活化收束）：她把抱枕放回沙发扶手，动作中间自然结束，不做摆拍或推销手势。
口播台词：“这个抱枕摸着挺厚实。”（停一下）“靠着追剧，脖子舒服多了。”
【L5 闸门】
一致性声明：产品比例、颜色、结构、材质、数量与商品详情页一致。
AI生成内容标识：按平台要求由发布端或工具添加显式或隐式标识，不伪造、不删除。
限制清单：不要第三只手、不要多余手指、不要手指遮挡或穿过产品、不要改变产品颜色或结构、不要产品文字乱码、不要夸张表情或磨皮脸、不要单反虚化、不要自动生成假字幕或价签、不要出现具体价格、数字折扣、虚构库存、不要播音腔、不要朗诵腔、不要字正腔圆、不要念稿、不要广告腔、不要机械重复、不要逐字念稿、不要一字一顿、不要绝对化、医疗功效、虚假宣传、不要虚构销量、评价、资质、认证、不要英文口播、不要虚构原价、不要限时秒杀。
"""


DIALECT = (
    GOOD.replace("口播语言：标准普通话", "口播语言：四川话\n方言写法：四川话常用口语词和语气词（如“巴适”“要得”）\n普通话对照：逐句附普通话含义")
    .replace(
        "口播台词：“这个抱枕摸着挺厚实。”（停一下）“靠着追剧，脖子舒服多了。”",
        "口播台词：“这个抱枕摸着硬是巴适。”（普通话对照：这个抱枕摸着真的很舒服。）（停一下）“靠着追剧，脖子舒服多了。”（普通话对照：靠着追剧，脖子舒服多了。）",
    )
)

MUSE2_LOCK = """[Muse Video 2.0 Generation Lock]
Model: Muse Video 2.0
API model: muse-video-2.0
Mode: Text-to-Video
Output resolution: 720p (fixed)
Duration: 10 seconds (standard 1-60, default 5)
Aspect ratio: 9:16
Prompt limit: 10000 characters max
Reference manifest: Images 0 / Videos 0 / Audio 0 = total 0 / 30

"""


class TestDouyinValidator(unittest.TestCase):
    def scan_errors(self, text):
        errors, _ = mod.scan(text, "cn", "auto")
        return errors

    def assert_has(self, text, needle):
        errors = self.scan_errors(text)
        self.assertTrue(any(needle in e for e in errors), f"missing {needle!r}; errors={errors}")

    def test_mandarin_good(self):
        self.assertEqual(self.scan_errors(GOOD), [])

    def test_sichuan_dialect_good_with_mandarin_gloss(self):
        self.assertEqual(self.scan_errors(DIALECT), [])

    def test_muse2_cn_with_generation_lock_good(self):
        self.assertEqual(self.scan_errors(MUSE2_LOCK + GOOD), [])

    def test_absolute_claim_blocked(self):
        text = GOOD.replace("全片仅同一件挂车抱枕。", "全片仅同一件挂车抱枕。这是全网销量第一的抱枕。")
        self.assert_has(text, "[抖音绝对化/保证承诺]")

    def test_medical_claim_blocked(self):
        text = GOOD.replace("全片仅同一件挂车抱枕。", "全片仅同一件挂车抱枕。这个抱枕能治疗颈椎病。")
        self.assert_has(text, "[抖音医疗/功效宣称]")

    def test_price_fraud_blocked(self):
        text = GOOD.replace("全片仅同一件挂车抱枕。", "全片仅同一件挂车抱枕。原价199元，限时秒杀。")
        self.assert_has(text, "[抖音价格/促销违规]")

    def test_mechanical_voice_blocked(self):
        text = GOOD.replace("全片仅同一件挂车抱枕。", "全片仅同一件挂车抱枕。口播采用播音腔，字正腔圆。")
        self.assert_has(text, "[抖音口播机械感风险]")

    def test_overlong_sentence_blocked(self):
        text = GOOD.replace(
            "口播台词：“这个抱枕摸着挺厚实。”（停一下）“靠着追剧，脖子舒服多了。”",
            "口播台词：“我觉得这个抱枕摸上去真的特别特别厚实而且靠着追剧的时候脖子也会觉得很舒服很放松。”",
        )
        self.assert_has(text, "[抖音口播单句超长]")

    def test_english_dialogue_blocked(self):
        text = GOOD.replace(
            "口播台词：“这个抱枕摸着挺厚实。”（停一下）“靠着追剧，脖子舒服多了。”",
            "口播台词：“This cushion is really soft and comfortable.”",
        )
        self.assert_has(text, "[抖音口播混入英文]")

    def test_dialect_without_gloss_blocked(self):
        text = DIALECT.replace("普通话对照", "对照说明")
        self.assert_has(text, "[抖音方言缺普通话对照]")

    def test_special_category_gate_required(self):
        text = GOOD.replace("全片仅同一件挂车抱枕。", "全片仅同一件挂车抱枕。这个保健食品每天用一次。")
        self.assert_has(text, "[抖音特殊类目门禁缺失]")

    def test_missing_compliance_lock_blocked(self):
        text = GOOD.replace("【抖音电商合规锁】", "【商品说明】")
        self.assert_has(text, "[抖音电商合规锁缺失]")

    def test_missing_speech_lock_blocked(self):
        text = GOOD.replace("【口播真人化锁】", "【口播说明】")
        self.assert_has(text, "[口播真人化锁缺失]")


if __name__ == "__main__":
    unittest.main()
