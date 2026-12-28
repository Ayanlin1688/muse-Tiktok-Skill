#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Muse v19 电商提示词硬检脚本（Muse Video 2.0 模型锁 + TikTok Shop 美区 2026-12 合规 + 形态因子 + 尺寸真实性 + 社区准则/广告政策）

用途：在交付前对提示词文本做确定性扫描。

检查项：
  A. 通用违规（两个市场共用）
     1. 价格与货币符号
     2. 尺寸数字与单位
     3. 夸大/医疗/广告法极限词
     4. 抽象 AI 摄影词
     5. 正向段误用否定词
  B. 美区 TikTok Shop 2026-12 专有（--market us 时生效）
     6. 未成年人主导风险（solo minor / 儿童配音）
     7. 主观夸大尺寸词（oversized / extra-large / giant / huge / massive）
     8. 第三方品牌商标（Tesla / Ford / Apple / Samsung ...）
     9. 小黄车右下角安全区声明缺失
    10. 纯净原片声明缺失（无字幕/无价签）
    11. 解剖学约束缺失（左右各一只手）
    12. 成人主导者声明缺失
    12A. 尺寸真实性（2026-12-20）：
         - Listing Spec Lock 缺失
         - 比例锚点未绑定 Listing 尺寸换算
         - 透视夸大/广角畸变/鱼眼/低角度仰拍/前景放大
         - Quantity & Variant Lock 缺失
         - Perspective Lock 缺失
         - 2D 商品缺少 2D Flatness Lock
  C. 抖音专有（--market cn）
    13. 光学底座缺失
    14. 限制清单缺失

用法:
  python validate_ecommerce_prompt.py --market us --file prompt.txt
  python validate_ecommerce_prompt.py --market us --model muse2 --file muse2-prompt.txt
  python validate_ecommerce_prompt.py --market cn --text "..."
"""
import argparse
import re
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------- 通用词库

PRICE_PATTERNS = [
    r"\$\s*\d+",
    r"￥\s*\d+",
    r"\d+\s*元",
    r"\d+(?:\.\d+)?\s*折",
    r"\b(?:cheapest|lowest price|limited time|flash sale|discount price|only \$)\b",
    r"(?:最低价|全网最低|亏本|原价|秒杀价|限时抢购)",
    r"\b\d+\s*%\s*off\b",
]

SIZE_UNIT_PATTERNS = [
    r"\b\d+(?:\.\d+)?\s*(?:inch|inches|in|cm|mm|ft|feet|m|ml|oz|fl\.?\s*oz|pcs|pc|pack|packs|g|kg|lb|lbs)\b",
    r"\b\d+(?:\.\d+)?\"",
    r"\d+(?:\.\d+)?\s*(?:厘米|毫米|英寸|英尺|毫升|克|千克|斤|件套|只装|片装)",
]

BANNED_CLAIMS = [
    r"\b(?:best|top\s*1|#1|number\s*one|perfect|guaranteed|forever|miracle|magic|cures?|prevents|indestructible|unbreakable|100%)\b",
    r"(?:最好|绝对|全网销冠|国家级|顶级|永久|100%|零甲醛|彻底解决|修复细胞|治疗|防脱发|根治)",
    r"(?:第一名|第一品牌|全网第一|销量第一|行业第一|排行第一)",
    # 美区 2026-12 新增绝对化功效
    r"\b(?:theft-proof|impossible to steal|guarantees zero break-ins|military-grade armor|lasts forever|instant cold|eliminates inflammation|medical-grade therapy)\b",
    # 虚假紧迫感
    r"\b(?:factory bankrupt|warehouse bankrupt|selling for \$1|tiktok pays 95%|only \d+ left)\b",
]

ABSTRACT_AI_WORDS = [
    r"\b(?:cinematic|bokeh|rim light|studio lighting|8k|4k ultra|masterpiece|stunning|photorealistic|hyperrealistic|unreal engine)\b",
    r"(?:电影感|大片感|完美无瑕|惊艳|单反虚化|商业棚拍)",
]

POSITIVE_NEGATION_WORDS = [
    r"\b(?:no|not|never|without|avoid)\b",
]

# 允许的相机光学参数（非产品尺寸，不视为违规）
CAMERA_PARAM_WHITELIST = [
    r"\b16\s*mm\b", r"\b24\s*mm\b", r"\b26\s*mm\b", r"\b28\s*mm\b",
    r"\b35\s*mm\b", r"\b50\s*mm\b", r"\bf\s*/\s*1\.\d+\b", r"\b1\.78\b",
    r"\b90-degree\b", r"\b45-degree\b", r"\b30-degree\b", r"\b15-degree\b",
]

# ------------------------------------------------- 美区 2026-12 专有词库

# 主观夸大尺寸词（触发 -8 Mismatch）
US_SIZE_CLAIM_WORDS = [
    r"\boversized\b", r"\bextra[\s-]?large\b", r"\bgiant\b", r"\bhuge\b",
    r"\bmassive\b", r"\bjumbo\b", r"\benormous\b", r"\bgigantic\b",
    r"\bvery big\b", r"\bsuper[\s-]?large\b", r"\bsuper[\s-]?size\b",
    r"\blife[\s-]?size\b", r"\bfull[\s-]?size\b", r"\bking[\s-]?size\b",
    r"\bxxl\b", r"\bxl\b", r"\blarge\s+size\b", r"\bbig\s+size\b",
    r"\bextra[\s-]?big\b", r"\bultra[\s-]?large\b",
]

# ------------------------------------------------- 美区尺寸真实性（2026-12-20）

PERSPECTIVE_TRICKS = [
    r"\bforced\s+perspective\b",
    r"\bwide[\s-]?angle\s+(?:distortion|enlargement|exaggeration|stretch)\b",
    r"\bclose[\s-]?up\s+wide[\s-]?angle\b",
    r"\blow[\s-]?angle\s+(?:hero\s+)?shot\b",
    r"\bfisheye\b",
    r"\bforeground\s+enlargement\b",
    r"\bproduct\s+appears?\s+(?:larger|bigger|smaller|taller|thicker|shorter|wider|narrower)\b",
    r"\blooks?\s+(?:larger|bigger|smaller|taller|thicker)\b",
    r"\bexaggerated\s+(?:scale|proportions?|size)\b",
    r"\bperspective\s+(?:trick|distortion|exaggeration)\b",
    r"\bsize\s+(?:exaggeration|trick)\b",
    r"(?:广角畸变|透视夸大|强迫透视|前景放大|鱼眼|仰拍放大|产品显大|产品显小|夸大比例)",
]

LISTING_SPEC_MARKERS = [
    r"\[listing\s+spec\s+lock\b",
    r"\blisting\s+spec\s+lock\b",
    r"\blisted\s+dimensions?\b",
    r"\btrue[\s-]?to[\s-]?listing\b",
    r"\bspec[\s-]?derived\b",
]

SPEC_DERIVED_MARKERS = [
    r"\bderived\s+scale\s+anchor\b",
    r"\bspec[\s-]?derived\b",
    r"\bderived\s+from\s+the\s+(?:linked\s+)?listing\b",
    r"\bproportion\s+truth\b",
]

PROPORTION_ANCHOR_MARKERS = [
    r"\bshoulder\s+line\b", r"\bshoulder\b", r"\bknee\b", r"\bwaist\b",
    r"\bchest\b", r"\blap\s+scale\b", r"\bforearm\b", r"\btabletop\s+footprint\b",
    r"\bdoor\s+height\b", r"\bbaseboard\b", r"\bsofa\b", r"\bchair\b",
    r"\bshelf\s+height\b", r"\bpalm[\s-]?sized\b", r"\bone[\s-]?hand\s+hold\b",
    r"\breaches\s+(?:her|his|the)\b", r"\bup\s+to\s+(?:her|his)\b",
    r"(?:齐肩|齐膝|齐腰|齐胸|手掌|前臂|桌面|沙发|门高|踢脚线)",
]

QUANTITY_VARIANT_MARKERS = [
    r"\bquantity\s*&\s*variant\s+lock\b",
    r"\blisted\s+pack\s+count\b",
    r"\bexact(?:ly)?\s+(?:the\s+)?listed\s+(?:count|quantity)\b",
    r"\bexactly\s+the\s+listed\s+quantity\b",
    r"\bexact\s+quantity\b",
]

PERSPECTIVE_LOCK_MARKERS = [
    r"\bperspective\s+lock\b",
    r"\bno\s+forced\s+perspective\b",
    r"\bsame\s+depth\s+plane\b",
    r"\beye[\s-]?level\b",
    r"\bnatural\s+perspective\b",
]

TWO_D_PRODUCT_MARKERS = [
    r"\b2d\b", r"\bflat\b", r"\bsticker\b", r"\bposter\b", r"\bwall\s+art\b",
    r"\bprinted\b", r"\bfelt\b", r"\bdecal\b", r"\bmural\b",
    r"\bacrylic\s+(?:sign|plaque|print)\b",
    r"(?:平面|毛毡|墙贴|贴纸|海报|印刷)",
]

FLATNESS_MARKERS = [
    r"\b2d\s+flatness\s+lock\b",
    r"\bstays?\s+flat\b",
    r"\bflat,\s*thin\s+and\s+planar\b",
    r"\bflat\s+and\s+planar\b",
    r"\bno\s+fake\s+3d\s+relief\b",
]

# ------------------------------------------------- 形态因子 & 防超大构型（2026-12-22）

FORM_FACTOR_MARKERS = [
    r"\bproduct\s+form\s+factor\s*:",
    r"\bform\s+factor\s*:",
]

SCALE_GUARD_MARKERS = [
    r"\bscale\s+guard\s*:",
]

FORM_FACTOR_LOCK_MARKERS = [
    r"\bform\s+factor\s+lock\s*:",
]

THREE_D_FORM_MARKERS = [
    r"\bfull[\s-]?standing\b",
    r"\bstanding\s+assembled\b",
    r"\bassembled\s+inflatable\b",
    r"\binflatable\s+standing\b",
    r"\bfreestanding\b",
    r"\bstanding\s+tree\b",
    r"\b3d\s+standing\b",
    r"\bstanding\s+3d\b",
    r"\bthree[\s-]?dimensional\s+(?:tree|balloon|volume)\b",
    r"\b3d\s+volumetric\s+(?:tree|balloon)\b",
    r"\bvolume\s+tree\b",
]

FLAT_TITLE_MARKERS = [
    r"\bflat\b", r"\b2d\b", r"\bsticker\b", r"\bposter\b", r"\bwall\s+art\b",
    r"\bprinted\b", r"\bdecal\b", r"\bfelt\b",
]

# ------------------------------------------------- Muse Video 2.0 模型能力（2026-12-26）

MUSE2_MODEL_MARKERS = [
    r"\bMuse\s*Video\s*2(?:\.0)?\b",
    r"\bMuse\s*视频\s*2(?:\.0)?\b",
    r"\bmuse-video-2\.0(?:-edit|-extend)?\b",
]

MUSE2_GEN_LOCK_MARKERS = [
    r"\[Muse\s*Video\s*2(?:\.0)?\s+Generation\s+Lock[^\]]*\]",
]

MUSE2_FIRST_FRAME_LOCK_MARKERS = [
    r"\bFirst[\s-]?Frame\s+Lock\b",
]

MUSE2_REFERENCE_MANIFEST_MARKERS = [
    r"\[Reference\s+Manifest\s*[—-]\s*MUSE2[^\]]*\]",
]

# ------------------------------------------------- 抖音电商合规 & 口播真人化（2026-12-28）

CN_COMPLIANCE_MARKERS = [r"【抖音电商合规锁】", r"\[抖音电商合规锁\]"]
CN_SPEECH_LOCK_MARKERS = [r"【口播真人化锁】", r"\[口播真人化锁\]"]
CN_PRODUCT_SPEC_MARKERS = [r"【商品规格锁】", r"\[商品规格锁\]"]

CN_DIALECT_KEYWORDS = [
    "川渝", "四川话", "四川", "东北话", "东北", "粤语", "广东话", "河南话", "河南",
    "上海吴语", "上海话", "吴语", "闽南语", "闽南", "客家话", "客家", "湘语", "湖南话",
    "赣语", "江西话",
]

CN_MECHANICAL_SPEECH = [
    r"播音腔", r"朗诵腔", r"字正腔圆", r"念稿", r"广告腔", r"机械重复",
    r"逐字念稿", r"一字一顿", r"新闻联播腔", r"电台腔", r"机器人腔", r"AI腔",
]

CN_ABSOLUTE_PATTERNS = [
    r"国家级", r"最高级", r"最佳", r"最好", r"最先进", r"最便宜", r"最低价",
    r"最优秀", r"最赚", r"最高档", r"最奢侈", r"顶级", r"绝对", r"100\s*%",
    r"永久", r"万能", r"全网(?:最低|销冠|第一)", r"销量(?:第一|冠军)", r"行业(?:第一|领先|冠军)",
    r"(?:排名|排行|全国|全球|全网)第一", r"第一(?!人称|步|次|个|部分|时间|层|句)",
    r"零风险", r"保本", r"稳赚", r"保收益", r"高额收益", r"保值增值", r"无副作用",
    r"根治", r"包治", r"药到病除", r"保证(?:效果|有效|成功)",
]

CN_MEDICAL_EFFICACY_PATTERNS = [
    r"治疗", r"治愈", r"根治", r"痊愈", r"转阴", r"药到病除", r"疗效", r"治愈率",
    r"有效率", r"抗癌", r"防癌", r"降血压", r"降血糖", r"降血脂", r"替代药物",
    r"药用", r"医学级", r"医用级", r"处方药", r"消除炎症", r"修复细胞", r"增强免疫",
    r"排毒", r"燃脂", r"减肥", r"瘦身", r"美白", r"祛斑", r"祛痘", r"生发", r"防脱发",
    r"去皱", r"抗衰", r"抗菌", r"杀菌", r"除螨", r"消炎",
]

CN_PRICE_PROMO_PATTERNS = [
    r"原价", r"划线价", r"限时秒杀", r"限时特惠", r"仅剩\s*\d+", r"最后一[批天]",
    r"只卖\s*\d+\s*天", r"亏本价", r"清仓价", r"跳楼价", r"白菜价", r"甩卖价",
    r"免费送", r"零元购", r"下单返现", r"全网最低", r"史上最低", r"仅此一天",
    r"明天恢复原价", r"错过不再", r"内部价", r"低价引流", r"亏本清仓",
]

CN_FAKE_SOCIAL_PATTERNS = [
    r"刷单", r"刷好评", r"刷销量", r"假销量", r"假评价", r"好评如潮", r"万人好评",
    r"你的好友", r"好友已购买", r"已抢购一空", r"抢购一空", r"爆单",
    r"闭店清仓", r"虚构销量", r"虚构评价", r"虚构资质", r"虚构认证",
]

CN_SPECIAL_CATEGORY_PATTERNS = [
    r"医疗", r"药品", r"医疗器械", r"保健食品", r"特医食品", r"特殊化妆品",
    r"酒类", r"金融", r"保险", r"投资", r"教育培训",
]

# ------------------------------------------------- 社区准则 & 广告政策（2026-12-21）

COMMUNITY_AD_LOCK_MARKERS = [
    r"\[community\s*&\s*ad\s+integrity\s+lock",
    r"\bcommunity\s*&\s*ad\s+integrity\s+lock\b",
]

AD_MISLEADING_PATTERNS = [
    r"\bbefore[\s-]?and[\s-]?after\b",
    r"\bbefore\s*/\s*after\b",
    r"\bguaranteed\s+results?\b",
    r"\bpermanent\s+(?:results?|effects?)\b",
    r"\bno\s+side\s+effects?\b",
    r"\binstant\s+results?\b",
    r"\binstant\s+effects?\b",
    r"\bworks?\s+for\s+everyone\b",
    r"\bfake\s+(?:reviews?|endorsements?|scarcity|countdown|discounts?)\b",
    r"\bmisleading\s+claims?\b",
    r"\bmiracle\s+cure\b",
    r"\bscientifically\s+impossible\b",
    r"\breverse\s+aging\b",
    r"\bdetox\b",
    r"\bboost\s+immunity\b",
    r"\blose\s+weight\s+fast\b",
]

COMMUNITY_HARM_PATTERNS = [
    r"\bgore\b",
    r"\bgraphic\s+violence\b",
    r"\bhate\s+speech\b",
    r"\bhateful\s+content\b",
    r"\bsexually\s+explicit\b",
    r"\bnude\b",
    r"\bnudity\b",
    r"\bself[\s-]?harm\b",
    r"\bsuicide\b",
    r"\billegal\s+drugs?\b",
    r"\bcounterfeit\b",
    r"\bexploitation\s+of\s+minors\b",
    r"\bdoxx?ing\b",
    r"\bprivate\s+information\b",
]

# 未成年人主导风险词
MINOR_WORDS = [
    r"\bchild\b", r"\bchildren\b", r"\bkids?\b", r"\btoddler\b", r"\bbaby\b",
    r"\binfant\b", r"\bboy\b", r"\bgirl\b", r"\bminor\b", r"\bteen(?:ager)?\b",
    r"(?:儿童|小孩|孩子|幼儿|宝宝|婴儿|男童|女童|青少年|小朋友)",
]

# 成人主导者合法表述（命中任一即视为已声明成人主导）
ADULT_LEAD_MARKERS = [
    r"\badult\b", r"\bpresents?\b", r"\bpresenter\b", r"\bforeground\b",
    r"\bmother\b", r"\bmom\b", r"\bfather\b", r"\bdad\b", r"\bparent\b",
    r"\b25\s*-\s*4[0-9]\b", r"\btwenties\b", r"\bthirties\b", r"\bforties\b",
    r"\bcreator\b", r"\bvoiceover\b", r"\bwoman\b", r"\bman\b",
]

# 儿童配音风险（儿童 + 声音类词同现）
CHILD_VOICE_WORDS = [
    r"\bchild(?:'s)?\s+voice\b", r"\bkid(?:'s)?\s+voice\b",
    r"\bhigh[\s-]?pitched\s+child\b", r"\blittle\s+girl\s+voice\b",
    r"\blittle\s+boy\s+voice\b", r"\btoddler\s+voice\b",
    r"(?:儿童配音|童声|萝莉音|正太音|小孩声音)",
]

# 第三方品牌商标
BRAND_LOGOS = [
    r"\btesla\b", r"\bford\b", r"\btoyota\b", r"\bbmw\b", r"\bmercedes\b",
    r"\baudi\b", r"\bhonda\b", r"\bchevrolet\b", r"\bnissan\b", r"\bjeep\b",
    r"\bapple\s+logo\b", r"\bsamsung\b", r"\bnike\b", r"\badidas\b",
    r"\bgucci\b", r"\blouis\s+vuitton\b", r"\bchanel\b", r"\brolex\b",
    r"\bdisney\b", r"\bmarvel\b", r"\bpokemon\b",
]

# 品牌中性化白名单（出现这些即视为已脱敏，不判违规）
BRAND_NEUTRAL_MARKERS = [
    r"\bgeneric\b", r"\bunbranded\b", r"\bneutrali[sz]ed\b",
    r"\blogo[\s-]?free\b", r"\bno\s+visible\s+brand\b",
    r"\bamerican\s+pickup\s+truck\b", r"\bcompact\s+modern\s+suv\b",
]

# ------------------------------------------------- 重力锚定（全类目通用）

# 正向段出现这些词 = 产品悬空
FLOATING_WORDS = [
    r"\bfloating\b", r"\bhovering\b", r"\bsuspended\s+in\s+(?:mid[\s-]?air|the\s+air)\b",
    r"\bmid[\s-]?air\b", r"\blevitating\b", r"\bghosted\b", r"\btranslucent\s+overlay\b",
    r"(?:悬空|漂浮|悬浮|飘在|半透明叠加)",
]

# 合法支撑声明标记（命中任一即视为已声明支撑）
SUPPORT_MARKERS = [
    r"\bsupport\s+lock\b",
    r"\brests?\s+(?:on|against)\b",
    r"\bflush\s+against\b", r"\bwall[\s-]?flush\b",
    r"\bmounted\s+(?:on|to|flat)\b",
    r"\bhung\s+from\b", r"\bhung\s+on\b",
    r"\bmagnetically\s+(?:clamped|attached|mounted)\b",
    r"\bstanding\s+upright\s+on\b",
    r"\bheld\s+(?:firmly\s+)?in\s+(?:his|her|the)\b",
    r"\b(?:sits?|rests?)\s+on\s+the\b",
    r"(?:贴在墙上|挂在墙|平贴墙面|稳握|放在台面|立在|吸附在)",
    r"(?:支撑方式|平稳放在|紧贴墙面|稳握在|挂在可见|吸附在裸露钢板|直立在)",
]

# 接触证据标记
CONTACT_EVIDENCE_MARKERS = [
    r"\bcontact\s+shadow\b",
    r"\bcontact\s+evidence\b",
    r"\bocclusion\s+seam\b",
    r"\bsurface\s+(?:stays?\s+)?continuous\b",
    r"\bsurrounding\s+surface\b",
    r"(?:接触阴影|接触面|遮挡交界)",
]

# 深度层序标记
DEPTH_ORDER_MARKERS = [
    r"\bdepth\s+(?:order|layer)\b",
    r"\bstands?\s+(?:clearly\s+)?in\s+front\s+of\b",
    r"\bnever\s+intersect\w*\b",
    r"\bocclud\w+\s+the\s+wall\b",
    r"\bin\s+front\s+of\s+the\b",
    r"(?:站在.{0,6}前方|深度层序|不切过|不穿过身体)",
]

# 尺度守恒标记
SCALE_CONSTANCY_MARKERS = [
    r"\bscale\s+constancy\b",
    r"\bapparent\s+(?:height|size)\s+(?:stays?\s+)?fixed\b",
    r"\brelative\s+to\s+the\s+presenter\b",
    r"\bzero\s+(?:zoom\s+drift|size\s+jump)\b",
    r"(?:尺度守恒|相对人物|不缩放|尺寸不变)",
]

# 单实例排他标记（墙面装饰场景加强）
SINGLE_INSTANCE_MARKERS = [
    r"\bexactly\s+one\s+(?:single\s+)?(?:physical\s+)?unit\b",
    r"\bexactly\s+the\s+listed\s+(?:quantity|count)\b",
    r"\bquantity\s*&\s*variant\s+lock\b",
    r"\blisted\s+pack\s+count\b",
    r"\bno\s+second\s+(?:unit|tree|copy)\b",
    r"\bsingle[\s-]?instance\b",
    r"\bnever\s+(?:render|render\s+a\s+second|appear)\s+a\s+second\b",
    r"(?:仅此一件|全片唯一|不得复制|仅同一件|全片仅同一|同一件挂车|仅一件)",
]


def split_positive_and_negative(text: str):
    markers = [
        "【L5",
        "[L5",
        "[Restrictions",
        "Restrictions:",
        "限制清单：",
        "限制清单:",
        "[硬性限制清单",
        "硬性限制清单",
        "Negative Lock",
        "[Listing Compliance Note",
        "[Clean Footage",
    ]
    cut = len(text)
    for m in markers:
        idx = text.find(m)
        if idx != -1 and idx < cut:
            cut = idx
    return text[:cut], text[cut:]


def mask_camera(s: str) -> str:
    out = s
    for wp in CAMERA_PARAM_WHITELIST:
        out = re.sub(wp, "<CAM>", out, flags=re.IGNORECASE)
    return out


def any_match(patterns, text: str) -> bool:
    for p in patterns:
        if re.search(p, text, re.IGNORECASE):
            return True
    return False


def mask_listing_spec_block(text: str) -> str:
    """屏蔽 [Listing Spec Lock ...] 元数据块，允许块内出现 Listing 原始尺寸数字。"""
    pattern = re.compile(
        r"\[Listing Spec Lock[^\]]*\].*?(?=\n\[|\Z)",
        re.IGNORECASE | re.DOTALL,
    )
    return pattern.sub("<LISTING_SPEC_BLOCK>", text)


def get_listing_spec_block(text: str) -> str:
    m = re.search(
        r"\[Listing Spec Lock[^\]]*\](.*?)(?=\n\[|\Z)",
        text,
        re.IGNORECASE | re.DOTALL,
    )
    return m.group(1) if m else ""


def mask_community_lock_block(text: str) -> str:
    pattern = re.compile(
        r"\[Community\s*&\s*Ad\s+Integrity\s+Lock[^\]]*\].*?(?=\n\[|\Z)",
        re.IGNORECASE | re.DOTALL,
    )
    return pattern.sub("<COMMUNITY_AD_LOCK>", text)


def mask_cn_spec_block(text: str) -> str:
    """屏蔽抖音【商品规格锁】元数据块，允许块内出现 Listing 尺寸/身高数字。"""
    pattern = re.compile(
        r"【商品规格锁】.*?(?=\n\s*【|\Z)",
        re.DOTALL,
    )
    return pattern.sub("<CN_PRODUCT_SPEC_BLOCK>", text)


_DIM_UNIT_RE = r'(?:inches?|inch|in|"|”|cm|mm|ft|feet|foot|厘米|公分|英寸|英尺|毫米)(?![a-z])'


def _to_cm(value: float, unit: str) -> float:
    u = unit.lower().strip()
    if u in ("cm", "centimeter", "centimeters", "厘米", "公分"):
        return value
    if u in ("mm", "毫米"):
        return value / 10.0
    if u in ("ft", "feet", "foot", "英尺"):
        return value * 30.48
    return value * 2.54  # inches, inch, in, ", ”


def parse_height_cm(dims: str):
    """从 Listing dimensions 文本解析产品高度（cm）；取第一个数值作为高度。"""
    if not dims:
        return None
    m = re.search(
        r"(\d+(?:\.\d+)?)\s*(" + _DIM_UNIT_RE + r")?\s*(?:x|×|\*)\s*(\d+(?:\.\d+)?)\s*(" + _DIM_UNIT_RE + r")?",
        dims,
        re.IGNORECASE,
    )
    if m:
        unit = m.group(2) or m.group(4)
        if unit:
            return _to_cm(float(m.group(1)), unit)
    m = re.search(r"(\d+(?:\.\d+)?)\s*(" + _DIM_UNIT_RE + r")", dims, re.IGNORECASE)
    if m:
        return _to_cm(float(m.group(1)), m.group(2))
    return None


def parse_presenter_height_cm(spec_block: str):
    m = re.search(
        r"Presenter\s+height\s*[:：]\s*(\d+(?:\.\d+)?)\s*(" + _DIM_UNIT_RE + r")",
        spec_block,
        re.IGNORECASE,
    )
    if m:
        return _to_cm(float(m.group(1)), m.group(2))
    return None


def parse_anchor_ratio(anchor: str):
    if not anchor:
        return None
    m = re.search(
        r"(\d*\.?\d+)\s*(?:of\s+(?:the\s+)?(?:presenter|adult|her|his|woman|man)[’']?s?\s+standing\s+height|of\s+(?:her|his|the)\s+standing\s+height|standing\s+height|ratio|个?\s*(?:成人身高|成人高度|身高))",
        anchor,
        re.IGNORECASE,
    )
    if m:
        return float(m.group(1))
    m = re.search(r"(\d*\.?\d+)\s*:\s*1\b", anchor)
    if m:
        return float(m.group(1))
    return None


def is_negated_sentence(text: str, idx: int) -> bool:
    """判断命中词所在句子是否为禁止性表述（如 never use ... / no low-angle hero shot）。"""
    start = max(
        text.rfind(".", 0, idx),
        text.rfind("\n", 0, idx),
        text.rfind(";", 0, idx),
        text.rfind("。", 0, idx),
    ) + 1
    ends = [
        p for p in (
            text.find(".", idx),
            text.find("\n", idx),
            text.find(";", idx),
            text.find("。", idx),
        ) if p != -1
    ]
    end = min(ends) if ends else len(text)
    sentence = text[start:end]
    return bool(
        re.search(
            r"\b(?:no|not|never|without|zero|avoid\w*|prohibit\w*|forbid\w*|"
            r"forbidden|don't|does\s+not)\b|禁止|不要|不得|严禁|无",
            sentence,
            re.IGNORECASE,
        )
    )


def scan_us_compliance(text: str, pos_part: str):
    """美区 TikTok Shop 2026-12 专有四层合规检查。"""
    errors = []
    warnings = []
    whole = text
    pos_no_spec = mask_listing_spec_block(pos_part)

    # ---- 6. 未成年人主导风险
    has_minor = any_match(MINOR_WORDS, whole)
    has_child_voice = any_match(CHILD_VOICE_WORDS, whole)
    has_adult_lead = any_match(ADULT_LEAD_MARKERS, pos_part)

    if has_child_voice:
        errors.append(
            "[未成年配音 -30分风险] 命中儿童配音表述，任何旁白/口播必须由成年人完成"
        )

    if has_minor and not has_adult_lead:
        errors.append(
            "[未成年主导 -30分风险] 出现未成年人且未声明成人主导，"
            "必须写明 25-42 year old adult presenter 主导，儿童仅软焦背景"
        )
    elif has_minor and has_adult_lead:
        # 已声明成人主导，检查是否写明儿童被动约束
        passive_ok = re.search(
            r"(soft[\s-]?focus|background|never\s+looking|never\s+speaking|not\s+(?:addressing|presenting))",
            whole,
            re.IGNORECASE,
        )
        if not passive_ok:
            warnings.append(
                "[未成年被动约束缺失] 已声明成人主导，但建议补写："
                "child stays in soft-focus background, never looking at lens, never speaking"
            )

    # ---- 7. 主观夸大尺寸词
    for p in US_SIZE_CLAIM_WORDS:
        for m in re.finditer(p, mask_camera(pos_part), re.IGNORECASE):
            errors.append(
                f"[夸大尺寸词 -8分风险] 正向段命中 `{m.group(0)}`，"
                f"删除主观尺寸词；改用 Listing 实际尺寸换算出的 Derived scale anchor"
            )

    # ---- 7b. Listing 规格锁（2026-12-20 尺寸真实性）
    if not any_match(LISTING_SPEC_MARKERS, whole):
        errors.append(
            "[Listing 规格锁缺失 / 尺寸真实性] 必须写 [Listing Spec Lock — Size & Proportion Fidelity]，"
            "列出 Listing 标题/SKU/真实尺寸/件数/材质/颜色/配件"
        )
    else:
        spec_block = get_listing_spec_block(whole)
        pos_no_blocks = mask_community_lock_block(pos_no_spec)
        ff_m = re.search(r"Product\s+form\s+factor\s*:\s*([^\n|]+)", spec_block, re.IGNORECASE)
        ff_val = ff_m.group(1).strip() if ff_m else ""
        if not ff_val or "{" in ff_val:
            errors.append(
                "[形态因子缺失] 必须写 Product form factor：2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit"
            )
        presenter_cm = parse_presenter_height_cm(spec_block)
        if presenter_cm is None:
            errors.append(
                "[Presenter height 缺失] Listing Spec Lock 必须写 Presenter height: {cm}，用于比例真值校验"
            )
        dims_m = re.search(r"Listed\s+dimensions?\s*:\s*([^\n|]+)", spec_block, re.IGNORECASE)
        dims_val = dims_m.group(1).strip() if dims_m else ""
        dims_missing = (
            not dims_val
            or bool(re.search(r"\{|unknown|not\s+provided|pending|待核对|未提供", dims_val, re.IGNORECASE))
        )
        anchor_m = re.search(
            r"Derived\s+scale\s+anchor\s*:\s*([^\n]+)",
            spec_block,
            re.IGNORECASE,
        )
        anchor_val = anchor_m.group(1).strip() if anchor_m else ""

        if dims_missing:
            errors.append(
                "[Listing 尺寸未提供 / 禁止投放] 未读取到真实 Listing 尺寸；美区提示词不得交付投放，必须补齐 Listing 原始尺寸"
            )
            if any_match(PROPORTION_ANCHOR_MARKERS, pos_no_spec) or any_match(PROPORTION_ANCHOR_MARKERS, spec_block):
                errors.append(
                    "[Listing 尺寸未知仍写比例锚点] Listing 尺寸缺失/待核对时，"
                    "禁止使用肩线/膝盖/桌面/手掌等人物或家具比例锚点；改用 neutral framing with no size reference object"
                )
        elif anchor_val and not re.search(r"neutral\s+framing", anchor_val, re.IGNORECASE):
            ratio = parse_anchor_ratio(anchor_val)
            if ratio is None:
                errors.append(
                    "[比例锚点缺少数值换算依据] Derived scale anchor 必须写明换算比例"
                    "（如 about 0.78 of her standing height）或 Listing 高度 ÷ 成人身高"
                )
            else:
                height_cm = parse_height_cm(dims_val)
                if height_cm is None:
                    errors.append(
                        "[Listing 尺寸无法解析] 无法从 Listed dimensions 读取高度；请用清晰的 `高 x 宽 单位` 格式"
                    )
                elif presenter_cm:
                    expected = height_cm / presenter_cm
                    if abs(ratio - expected) / expected > 0.15:
                        errors.append(
                            f"[比例换算不一致] Derived scale anchor 写 {ratio:.2f}，"
                            f"按 Listing {height_cm:.1f}cm ÷ Presenter {presenter_cm:.1f}cm 应为 {expected:.2f}；"
                            f"误差超过 15%，疑似复制示例或未按 Listing 换算"
                        )

        # 形态因子与 3D/2D 形态一致性
        title_m = re.search(r"Linked\s+listing\s*:\s*([^\n|]+)", spec_block, re.IGNORECASE)
        title_val = title_m.group(1).strip() if title_m else ""
        flat_ff = bool(re.search(r"\b(?:2d|flat)\b", ff_val, re.IGNORECASE))
        if title_val and any_match(FLAT_TITLE_MARKERS, title_val) and not flat_ff:
            errors.append(
                "[形态分类错误] Listing 标题含 flat/2D/sticker/poster/print/decal/felt，"
                "Product form factor 必须归为 2D flat sheet 或 flat balloon"
            )
        if flat_ff:
            if not any_match(FLATNESS_MARKERS, whole):
                errors.append(
                    "[2D 平面真实锁缺失 / 形态因子] 2D/flat 商品必须写 2D Flatness Lock"
                )
            for p in THREE_D_FORM_MARKERS:
                for m in re.finditer(p, pos_no_blocks, re.IGNORECASE):
                    if is_negated_sentence(pos_no_blocks, m.start()):
                        continue
                    errors.append(
                        f"[2D/3D 形态不符 / 形态因子] 正向段出现 `{m.group(0)}`；"
                        f"flat/2D Listing 禁止呈现 full standing / standing assembled / freestanding / 3D volumetric 形态"
                    )
        if not any_match(SCALE_GUARD_MARKERS, whole):
            errors.append(
                "[Scale Guard 缺失 / 防超大构型] Listing Spec Lock 必须写 Scale Guard: never present the product larger than listed dimensions; ..."
            )
        if not any_match(FORM_FACTOR_LOCK_MARKERS, whole):
            errors.append(
                "[Form Factor Lock 缺失 / 形态因子] Listing Spec Lock 必须写 Form Factor Lock: ...（flat balloon 必须明确 one flat single-layer foil balloon with thin inflated film）"
            )

    # ---- 7c. 比例锚点必须由 Listing 尺寸换算
    if any_match(PROPORTION_ANCHOR_MARKERS, pos_part) and not any_match(SPEC_DERIVED_MARKERS, whole):
        errors.append(
            "[比例锚点未绑定 Listing / 尺寸真实性] 出现肩线/膝盖/桌面/手掌等比例锚点，"
            "但没有由 Listing 实际尺寸换算；必须写 Derived scale anchor 并说明换算来源"
        )

    # ---- 7d. 透视夸大 / 广角畸变 / 低角度仰拍 / 前景放大
    for p in PERSPECTIVE_TRICKS:
        for m in re.finditer(p, pos_no_spec, re.IGNORECASE):
            if is_negated_sentence(pos_no_spec, m.start()):
                continue
            errors.append(
                f"[透视/比例夸大 / 尺寸真实性] 正向段命中 `{m.group(0)}`，"
                f"禁止低角度仰拍/广角畸变/鱼眼/强迫透视/前景放大/产品显大显小"
            )

    # ---- 7e. Quantity & Variant Lock
    if not any_match(QUANTITY_VARIANT_MARKERS, whole):
        errors.append(
            "[SKU/数量锁缺失 / 尺寸真实性] 必须写 Quantity & Variant Lock："
            "精确等于 Listing 件数/变体，不得多件/少件/未列明配件"
        )

    # ---- 7f. Perspective Lock
    if not any_match(PERSPECTIVE_LOCK_MARKERS, whole):
        errors.append(
            "[透视真实性锁缺失 / 尺寸真实性] 必须写 Perspective Lock："
            "平视自然距离、同深度平面、无低角度仰拍/广角畸变/强迫透视/前景放大"
        )

    # ---- 7g. 2D 平面真实锁
    if any_match(TWO_D_PRODUCT_MARKERS, whole) and not any_match(FLATNESS_MARKERS, whole):
        errors.append(
            "[2D 平面真实锁缺失 / 尺寸真实性] 平面/2D 商品必须写 2D Flatness Lock："
            "保持扁平薄片，无假 3D 浮雕/压纹/层叠/旋转出厚度"
        )

    # ---- 7h. 模板占位符提醒
    if re.search(r"\{[^}]+\}", whole):
        warnings.append(
            "[占位符未填] 提示词仍含 {…} 占位符，交付前必须替换为真实 Listing 规格/场景内容"
        )

    # ---- 7i. TikTok 社区准则 & 广告误导性内容政策（2026-12-21）
    if not any_match(COMMUNITY_AD_LOCK_MARKERS, whole):
        errors.append(
            "[社区/广告锁缺失] 美区提示词必须包含 [Community & Ad Integrity Lock — December 2026]"
        )
    pos_no_blocks = mask_community_lock_block(pos_no_spec)
    for p in AD_MISLEADING_PATTERNS:
        for m in re.finditer(p, pos_no_blocks, re.IGNORECASE):
            if is_negated_sentence(pos_no_blocks, m.start()):
                continue
            errors.append(
                f"[广告误导性内容 / 广告政策] 正向段命中 `{m.group(0)}`，"
                f"禁止误导性宣称、假前后对比、保证结果、永久/无副作用/瞬间见效或假背书"
            )
    for p in COMMUNITY_HARM_PATTERNS:
        for m in re.finditer(p, pos_no_blocks, re.IGNORECASE):
            if is_negated_sentence(pos_no_blocks, m.start()):
                continue
            errors.append(
                f"[社区准则违规风险] 正向段命中 `{m.group(0)}`，"
                f"禁止暴力/仇恨/性暗示/危险行为/未成年人剥削/隐私泄露/假冒商品等内容"
            )

    # ---- 8. 第三方品牌商标（只扫正向段，排除 [Listing Spec Lock] 元数据与末尾限制清单）
    brand_hit = False
    for p in BRAND_LOGOS:
        for m in re.finditer(p, pos_no_spec, re.IGNORECASE):
            brand_hit = True
            errors.append(
                f"[品牌商标 -8~16分风险] 命中 `{m.group(0)}`，"
                f"改为中性化描述（an American pickup truck / a standard smartphone）"
            )
            break
    if brand_hit and any_match(BRAND_NEUTRAL_MARKERS, pos_no_spec):
        warnings.append("[品牌脱敏] 已出现中性化表述，请确认商标字样已完全移除")

    # ---- 9. 小黄车右下角安全区
    if not re.search(
        r"(lower[\s-]?right|bottom[\s-]?right|orange\s+basket|safe\s+area)",
        whole,
        re.IGNORECASE,
    ):
        errors.append(
            "[小黄车安全区缺失] 必须声明右下角留白："
            "keep the lower-right corner completely clear for the TikTok Shop orange basket"
        )

    # ---- 10. 纯净原片声明
    pure_kw = re.search(
        r"(no\s+on[\s-]?screen\s+text"
        r"|free\s+of\s+on[\s-]?screen\s+text"
        r"|no\s+subtitles"
        r"|no\s+discount\s+stickers"
        r"|clean\s+raw\s+camera\s+footage"
        r"|entirely\s+free\s+of)",
        whole,
        re.IGNORECASE,
    )
    if not pure_kw:
        errors.append(
            "[纯净原片缺失] 必须声明：no on-screen text, no subtitles, "
            "no discount stickers, no floating price badges"
        )

    # ---- 11. 解剖学约束
    if not re.search(
        r"(exactly\s+two\s+(?:natural\s+)?human\s+hands|one\s+left\s+(?:hand\s+)?and\s+one\s+right)",
        whole,
        re.IGNORECASE,
    ):
        warnings.append(
            "[解剖学约束缺失] 建议补写：exactly two natural human hands, "
            "one left and one right, zero extra limbs"
        )

    # ---- 12. 成人主导者声明
    if not has_adult_lead:
        errors.append(
            "[成人人设缺失] 必须声明主角为 25-42 year old American adult creator"
        )

    # ---- 光学底座
    if "iPhone 17 Pro Max" not in whole and "iPhone 16 Pro" not in whole:
        warnings.append("[光学底座缺失] 未检测到 iPhone 实拍引擎锚点")

    # ---- Listing 一致性声明
    if not re.search(r"listing", whole, re.IGNORECASE):
        warnings.append("[合规声明缺失] 建议补充 TikTok Shop Listing 一致性声明")

    # ---- 语种隔离
    body_no_bracket = re.sub(r"\[[^\]]+\]", "", whole)
    # 官方素材引用标签（@图片N/@视频N/@音频N）属于接口占位符，不算正文中文
    body_for_lang = re.sub(r"@(?:图片|视频|音频)\d+", "", body_no_bracket)
    cn_hits = re.findall(r"[\u4e00-\u9fff]+", body_for_lang)
    if cn_hits:
        errors.append(
            f"[美区语种隔离违规] 英文提示词正文含中文: {' / '.join(cn_hits[:5])}"
        )

    # ---- 正向段否定词（提醒性质）
    pos_clean = re.sub(
        r"\b(?:zero beauty filter|zero studio rim light|zero artificial sharpening|"
        r"zero color grading|zero exaggerated|zero numeric|zero extra limbs|"
        r"zero anatomical distortion)\b",
        "",
        pos_part,
        flags=re.IGNORECASE,
    )
    for pat in POSITIVE_NEGATION_WORDS:
        hits = [m.group(0) for m in re.finditer(pat, pos_clean, flags=re.IGNORECASE)]
        if hits:
            warnings.append(
                f"[正向段否定词提醒] 正向段出现 `{', '.join(hits[:5])}`，"
                f"建议尽量转入末尾 Restrictions 区"
            )
            break

    return errors, warnings


def scan_gravity_anchor(text: str, pos_part: str):
    """协议 9：重力锚定与深度层序（全类目通用，两个市场都查）。"""
    errors = []
    warnings = []
    whole = text

    # 9A/9E 支撑声明
    if not any_match(SUPPORT_MARKERS, whole):
        errors.append(
            "[重力支撑缺失 / 协议9A] 未声明产品被什么托住，"
            "必须写 Support Lock: rests {on the tabletop|flush against the wall|firmly in the right hand|...}"
        )

    # 9B 接触证据
    if not any_match(CONTACT_EVIDENCE_MARKERS, whole):
        warnings.append(
            "[接触证据缺失 / 协议9B] 建议补写：a soft contact shadow pools where the product "
            "meets the surface, the surrounding surface stays continuous"
        )

    # 9C 深度层序
    if not any_match(DEPTH_ORDER_MARKERS, whole):
        errors.append(
            "[深度层序缺失 / 协议9C] 未声明产品与人物前后关系，"
            "必须写 Depth Order Lock: the presenter stands clearly in front of the product, "
            "the product plane never intersects the presenter's body"
        )

    # 9D 尺度守恒
    if not any_match(SCALE_CONSTANCY_MARKERS, whole):
        warnings.append(
            "[尺度守恒缺失 / 协议9D] 建议补写：the product's apparent height stays fixed "
            "relative to the presenter, zero size jump between cuts"
        )

    # 9G 单实例排他
    if not any_match(SINGLE_INSTANCE_MARKERS, whole):
        warnings.append(
            "[单实例排他缺失 / 协议9G] 建议补写：exactly one single physical unit, "
            "no second unit anywhere in the room"
        )

    # 正向段出现悬空词 = 硬错（但排除 "never drawn as floating" 这类否定式约束）
    neg_prefix = re.compile(
        r"(?:\bnever|\bnot|\bno\b|\bwithout|\bzero|\bavoid|\bnone)\s+"
        r"(?:[\w,'\-\s]{0,45}?)$|(?:不|不要|禁止|不得|无|没有)[^，。；\n]{0,20}$",
        re.IGNORECASE,
    )
    for p in FLOATING_WORDS:
        for m in re.finditer(p, pos_part, re.IGNORECASE):
            before = pos_part[max(0, m.start() - 60):m.start()]
            if neg_prefix.search(before):
                continue  # 这是禁止性表述，属于合规写法
            errors.append(
                f"[悬空违规 / 协议9] 正向段命中 `{m.group(0)}`，"
                f"产品必须有可见支撑，禁止飘浮/半透明叠加/悬在半空"
            )

    return errors, warnings


def get_muse2_block(text: str) -> str:
    m = re.search(
        r"\[Muse\s*Video\s*2(?:\.0)?\s+Generation\s+Lock[^\]]*\](.*?)(?=\n\[|\Z)",
        text,
        re.IGNORECASE | re.DOTALL,
    )
    return m.group(1) if m else ""


def scan_muse_video(text: str, model_mode: str = "auto"):
    """Muse Video 2.0：模式 / 720p / 时长 / 参考素材 / 10000 字符校验。"""
    errors = []
    warnings = []
    has_model = any_match(MUSE2_MODEL_MARKERS, text)

    if model_mode == "muse1":
        if has_model:
            errors.append(
                "[模型冲突] 指定 Muse Video 1.0，但文本出现 Muse Video 2.0；请改为 1.0 兼容提示词或去掉旧模型声明"
            )
        return errors, warnings

    if not (model_mode == "muse2" or (model_mode == "auto" and has_model)):
        return errors, warnings

    if not any_match(MUSE2_GEN_LOCK_MARKERS, text):
        errors.append(
            "[Muse Video 2.0 Generation Lock 缺失] Muse2 提示词必须包含 [Muse Video 2.0 Generation Lock]：Model / API model / Mode / 720p / Duration / Reference manifest"
        )
        return errors, warnings

    block = get_muse2_block(text)

    # 提示词字符上限（Muse2 三款均适用）
    if len(text) > 10000:
        errors.append(
            f"[提示词超长] Muse Video 2.0 prompt 最多 10000 字符，当前 {len(text)} 字符；请压缩冗余描述并保留合规锁"
        )

    # Model
    model_m = re.search(r"^\s*Model\s*:\s*(.+)$", block, re.MULTILINE)
    if not model_m or not re.search(r"Muse\s*Video\s*2(?:\.0)?", model_m.group(1), re.IGNORECASE):
        errors.append("[Muse2 模型字段错误] Generation Lock 必须写 Model: Muse Video 2.0")

    # API model
    api_m = re.search(r"^\s*API\s+model\s*:\s*(.+)$", block, re.MULTILINE | re.IGNORECASE)
    api_model = api_m.group(1).strip().split()[0] if api_m else ""
    allowed_api = {"muse-video-2.0", "muse-video-2.0-edit", "muse-video-2.0-extend"}
    if not api_model:
        warnings.append(
            "[Muse2 API model 缺失] 建议在 Generation Lock 写 API model: muse-video-2.0（编辑 -edit / 续写 -extend）"
        )
        api_model = "muse-video-2.0"
    elif api_model not in allowed_api:
        errors.append(
            f"[Muse2 API model 错误] 需为 muse-video-2.0 / muse-video-2.0-edit / muse-video-2.0-extend，当前 `{api_model}`"
        )

    # Mode
    mode_m = re.search(r"^\s*Mode\s*:\s*(.+)$", block, re.MULTILINE)
    mode_raw = mode_m.group(1).strip().lower() if mode_m else ""
    mode_key = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", mode_raw).strip()
    mode = None
    if mode_key:
        if "text to video" in mode_key or "文生视频" in mode_key:
            mode = "text"
        elif "first frame" in mode_key or "首帧" in mode_key:
            mode = "first"
        elif "multi reference" in mode_key or "多素材" in mode_key:
            mode = "multi"
        elif "video edit" in mode_key or "视频编辑" in mode_key:
            mode = "edit"
        elif "video extend" in mode_key or "视频续写" in mode_key:
            mode = "extend"
    if not mode:
        errors.append(
            "[Muse2 Mode 错误] Mode 只能是 Text-to-Video / First-Frame Image-to-Video / Multi-Reference / Video-Edit / Video-Extend"
        )

    # 720p fixed
    res_m = re.search(r"^\s*Output\s+resolution\s*:\s*(.+)$", block, re.MULTILINE)
    if not res_m:
        errors.append("[Muse2 分辨率缺失] Generation Lock 必须写 Output resolution: 720p (fixed)")
    else:
        res_val = res_m.group(1)
        if not re.search(r"\b720\s*P\b", res_val, re.IGNORECASE):
            errors.append(
                f"[Muse2 分辨率错误] Muse Video 2.0 固定 720p 输出，当前写 `{res_val.strip()}`"
            )
        elif re.search(r"\b(?:1080|1440|2160|4320)\s*P\b|\b(?:4K|8K)\b", res_val, re.IGNORECASE):
            errors.append(
                f"[Muse2 分辨率错误] 不得在 Muse2 输出锁中混写更高分辨率：`{res_val.strip()}`"
            )

    # Mode / API model 对应关系
    if api_model == "muse-video-2.0-edit" and mode != "edit":
        errors.append("[Muse2 模式冲突] API model muse-video-2.0-edit 对应 Mode: Video-Edit")
    if api_model == "muse-video-2.0-extend" and mode != "extend":
        errors.append("[Muse2 模式冲突] API model muse-video-2.0-extend 对应 Mode: Video-Extend")
    if api_model == "muse-video-2.0" and mode in ("edit", "extend"):
        errors.append("[Muse2 模式冲突] Video-Edit / Video-Extend 必须分别使用 muse-video-2.0-edit / muse-video-2.0-extend")

    # Duration
    dur_m = re.search(
        r"^\s*Duration\s*:\s*(\d+(?:\.\d+)?)\s*(?:s|sec|secs|seconds?|秒)(?![a-zA-Z])",
        block,
        re.MULTILINE | re.IGNORECASE,
    )
    if not dur_m:
        errors.append("[Muse2 时长缺失] Generation Lock 必须写 Duration: N seconds")
    else:
        duration = float(dur_m.group(1))
        is_edit_extend = api_model in ("muse-video-2.0-edit", "muse-video-2.0-extend") or mode in ("edit", "extend")
        min_d, max_d = (4, 30) if is_edit_extend else (1, 60)
        if duration < min_d or duration > max_d:
            errors.append(
                f"[Muse2 时长错误] {api_model} 允许 {min_d}–{max_d} 秒整数，当前写 {duration:g} 秒"
            )

    # Reference manifest
    ref_m = re.search(r"^\s*Reference\s+manifest\s*:\s*(.+)$", block, re.MULTILINE | re.IGNORECASE)
    i = v = a = total = limit = None
    if not ref_m:
        errors.append(
            "[Muse2 Reference manifest 缺失] 必须写 Images i / Videos v / Audio a = total t / 30"
        )
    else:
        ref_line = ref_m.group(1)
        mm = re.search(
            r"Images?\s*[:=]?\s*(\d+).*?Videos?\s*[:=]?\s*(\d+).*?Audios?\s*[:=]?\s*(\d+).*?total\s*[:=]?\s*(\d+)(?:\s*/\s*(\d+))?",
            ref_line,
            re.IGNORECASE,
        )
        if not mm:
            errors.append(
                f"[Muse2 Reference manifest 格式错误] 需写 `Images i / Videos v / Audio a = total t / 30`，当前为 `{ref_line.strip()}`"
            )
        else:
            i, v, a, total = (int(mm.group(k)) for k in range(1, 5))
            limit = int(mm.group(5)) if mm.group(5) else 30
            if i + v + a != total:
                errors.append(
                    f"[Muse2 参考素材数量不符] Images {i} + Videos {v} + Audio {a} = {i+v+a}，但 total 写 {total}"
                )
            if total > 30 or limit > 30:
                errors.append(
                    f"[Muse2 参考素材超限] 图片+视频+音频合计最多 30 个，当前 total {total} / 上限写 {limit}"
                )
            if i > 20:
                errors.append(f"[Muse2 参考图片超限] 最多 20 张，当前 {i}")
            if v > 5:
                errors.append(f"[Muse2 参考视频超限] 最多 5 段，当前 {v}")
            if a > 5:
                errors.append(f"[Muse2 参考音频超限] 最多 5 个，当前 {a}")

    # 实际 @ 引用与 manifest 对齐
    actual = {"image": set(), "video": set(), "audio": set()}
    for typ, num in re.findall(r"@(Image|Video|Audio|图片|视频|音频)(\d+)", text, re.IGNORECASE):
        key = {"image": "image", "video": "video", "audio": "audio",
               "图片": "image", "视频": "video", "音频": "audio"}.get(typ.lower() if typ.isascii() else typ)
        if key in actual:
            actual[key].add(int(num))
    actual_counts = (len(actual["image"]), len(actual["video"]), len(actual["audio"]))
    if ref_m and i is not None and actual_counts != (i, v, a):
        errors.append(
            f"[Muse2 参考素材引用不符] manifest 声明 Images {i} / Videos {v} / Audio {a}，"
            f"文本实际引用 @图片 {actual_counts[0]} / @视频 {actual_counts[1]} / @音频 {actual_counts[2]}"
        )

    if mode == "text":
        if (total or 0) != 0 or any(actual_counts):
            errors.append("[Muse2 模式错误] Text-to-Video 不应声明或引用任何 @图片/@视频/@音频 参考素材")
    elif mode == "first":
        if (i or 0) < 1 or not ("@图片1" in text or "@Image1" in text):
            errors.append("[Muse2 首帧模式错误] First-Frame Image-to-Video 必须有 @图片1 作为第一帧（首帧放 images）")
        if not any_match(MUSE2_FIRST_FRAME_LOCK_MARKERS, text):
            errors.append("[Muse2 首帧锁缺失] First-Frame 模式必须写 First-Frame Lock: @图片1 is the exact first frame ...")
    elif mode == "multi":
        if not any_match(MUSE2_REFERENCE_MANIFEST_MARKERS, text):
            errors.append("[Muse2 Reference Manifest 缺失] Multi-Reference 必须写 [Reference Manifest — MUSE2] 并逐项声明 @ 素材角色")
        if (total or 0) < 1:
            errors.append("[Muse2 多素材模式错误] Multi-Reference 至少需要 1 个参考素材")
    elif mode in ("edit", "extend"):
        if (v or 0) < 1 or not ("@视频1" in text or "@Video1" in text):
            errors.append("[Muse2 编辑/续写错误] 原视频必须放 videos[0]，提示词用 @视频1 指代")

    return errors, warnings


def _cn_block(text: str, header: str) -> str:
    m = re.search(
        r"【" + re.escape(header) + r"】\s*(.*?)(?=\n\s*(?:【|\[)|\Z)",
        text,
        re.DOTALL,
    )
    return m.group(1) if m else ""


def scan_douyin_compliance(text: str, pos_part: str):
    """抖音电商：平台/法律合规 + 商品规格 + 普通话/方言 + 口播真人化。"""
    errors = []
    warnings = []
    whole = text

    # 必需块
    for header, label in [
        ("抖音电商合规锁", "抖音电商合规锁缺失"),
        ("口播真人化锁", "口播真人化锁缺失"),
        ("商品规格锁", "抖音商品规格锁缺失"),
    ]:
        if f"【{header}】" not in whole and f"[{header}]" not in whole:
            errors.append(f"[{label}] 抖音提示词必须包含【{header}】")

    # 商品规格锁
    spec = _cn_block(whole, "商品规格锁")
    if spec:
        for field in ["商品标题", "SKU", "Product form factor", "Presenter height", "Listing 尺寸", "件数/套装", "材质", "颜色", "配件", "比例锚点", "Scale Guard", "Form Factor Lock"]:
            if not re.search(re.escape(field) + r"\s*[:：]", spec, re.IGNORECASE):
                errors.append(f"[抖音商品规格字段缺失] 【商品规格锁】缺少 `{field}`")
        if "{" in spec or "}" in spec:
            errors.append("[抖音商品规格未填] 【商品规格锁】仍有 {…} 占位符，交付前必须填真实规格")
        ff_m = re.search(r"Product\s+form\s+factor\s*[:：]\s*([^\n|]+)", spec, re.IGNORECASE)
        ff_val = ff_m.group(1).strip() if ff_m else ""
        if not re.search(r"(2D\s*flat|flat\s*balloon|3D\s*dimensional|3D\s*assembled|\bkit\b)", ff_val, re.IGNORECASE):
            errors.append("[抖音形态因子错误] Product form factor 需为 2D flat sheet / flat balloon / 3D dimensional / 3D assembled / kit")
        dims_m = re.search(r"Listing\s*尺寸\s*[:：]\s*([^\n|]+)", spec, re.IGNORECASE)
        dims_val = dims_m.group(1).strip() if dims_m else ""
        if not dims_val or re.search(r"\{|unknown|待核对|未提供|未注明", dims_val, re.IGNORECASE):
            errors.append("[抖音 Listing 尺寸未核对] 抖音商品规格锁必须填真实 Listing 尺寸，未知/待核对不得交付")
        else:
            height_cm = parse_height_cm(dims_val)
            presenter_cm = parse_presenter_height_cm(spec)
            anchor_m = re.search(r"(?:比例锚点|Derived\s+scale\s+anchor)\s*[:：]\s*([^\n]+)", spec, re.IGNORECASE)
            anchor_val = anchor_m.group(1).strip() if anchor_m else ""
            ratio = parse_anchor_ratio(anchor_val)
            if height_cm is None:
                errors.append("[抖音 Listing 尺寸无法解析] 请用清晰的高×宽/高度单位格式")
            elif ratio is None:
                errors.append("[抖音比例锚点缺失] 比例锚点必须写出与 Listing 尺寸换算后的比例（如约0.62个成人身高）")
            elif presenter_cm:
                expected = height_cm / presenter_cm
                if abs(ratio - expected) / expected > 0.15:
                    errors.append(
                        f"[抖音比例换算不一致] 比例锚点写 {ratio:.2f}，按 Listing {height_cm:.1f}cm ÷ Presenter {presenter_cm:.1f}cm 应为 {expected:.2f}"
                    )
        if not re.search(r"Scale\s*Guard\s*[:：]", spec, re.IGNORECASE):
            errors.append("[抖音 Scale Guard 缺失] 商品规格锁必须写 Scale Guard")
        if not re.search(r"Form\s*Factor\s*Lock\s*[:：]", spec, re.IGNORECASE):
            errors.append("[抖音 Form Factor Lock 缺失] 商品规格锁必须写 Form Factor Lock")

    # 合规红线（正向段；否定式句子跳过）
    all_claim_patterns = [
        ("[抖音绝对化/保证承诺]", CN_ABSOLUTE_PATTERNS),
        ("[抖音医疗/功效宣称]", CN_MEDICAL_EFFICACY_PATTERNS),
        ("[抖音价格/促销违规]", CN_PRICE_PROMO_PATTERNS),
        ("[抖音虚假销量/评价/营销]", CN_FAKE_SOCIAL_PATTERNS),
    ]
    for label, patterns in all_claim_patterns:
        seen = set()
        for p in patterns:
            for m in re.finditer(p, pos_part, re.IGNORECASE):
                if is_negated_sentence(pos_part, m.start()):
                    continue
                key = (label, m.group(0))
                if key in seen:
                    continue
                seen.add(key)
                errors.append(f"{label} 正向段命中 `{m.group(0)}`；请改为真实商品功能或第一人称使用感受")

    # 受管制类目门禁
    if any_match(CN_SPECIAL_CATEGORY_PATTERNS, pos_part) and not re.search(r"【特殊类目门禁】|\[特殊类目门禁\]", whole):
        errors.append("[抖音特殊类目门禁缺失] 命中医疗/药品/器械/保健/特医/特殊化妆品/酒类/金融/保险/投资/教育等类目，必须写【特殊类目门禁】并标注实际资质/批准文号待核验")

    # 口播语言与方言
    speech = _cn_block(whole, "口播真人化锁")
    if speech:
        lang_m = re.search(r"口播语言\s*[:：]\s*([^\n]+)", speech)
        lang_val = lang_m.group(1).strip() if lang_m else ""
        if not lang_val or "{" in lang_val:
            errors.append("[抖音口播语言缺失] 【口播真人化锁】必须写 `口播语言：标准普通话` 或指定方言名")
        else:
            is_mandarin = "普通话" in lang_val
            is_dialect = any(k in lang_val for k in CN_DIALECT_KEYWORDS)
            if not is_mandarin and not is_dialect:
                if "需真人后期配音" in whole or "先跑小样" in whole:
                    warnings.append(f"[抖音方言未列入常用表] `{lang_val}` 未列入常用方言表；已有人工配音/小样说明，建议保留")
                else:
                    errors.append(f"[抖音方言声明无法识别] 口播语言 `{lang_val}` 不在常用方言表；冷门方言需写 `需真人后期配音 + 先跑小样`")
            if is_dialect and not is_mandarin and "普通话对照" not in whole:
                errors.append("[抖音方言缺普通话对照] 方言口语必须附 `普通话对照：`")

    # 口播机械感
    seen = set()
    for p in CN_MECHANICAL_SPEECH:
        for m in re.finditer(p, pos_part, re.IGNORECASE):
            if is_negated_sentence(pos_part, m.start()):
                continue
            if m.group(0) in seen:
                continue
            seen.add(m.group(0))
            errors.append(f"[抖音口播机械感风险] 正向段命中 `{m.group(0)}`；请改成生活化口语描述，禁止播音/朗诵/广告稿/机械重复")

    # 口播台词句长与语种
    dialogue_m = re.search(r"口播台词\s*[:：]\s*(.*?)(?=\n\s*(?:【|\[|$)|\Z)", pos_part, re.DOTALL)
    if not dialogue_m:
        warnings.append("[抖音口播台词未列出] 建议用 `口播台词：` 明确列出逐句台词，便于校验句长与方言对照")
    else:
        dialogue_text = dialogue_m.group(1)
        quotes = re.findall(r'"([^"]+)"|“([^”]+)”|「([^」]+)」|『([^』]+)』', dialogue_text)
        quote_strs = [next(x for x in q if x) for q in quotes]
        if not quote_strs:
            warnings.append("[抖音口播台词未加引号] 建议用引号标出每句口播，便于检查单句长度")
        for qtext in quote_strs:
            cleaned = re.sub(r"[（(]\s*普通话对照\s*[:：].*?[）)]", "", qtext, flags=re.DOTALL)
            if re.search(r"[A-Za-z]{2,}(?:\s+[A-Za-z]{2,}){2,}", cleaned):
                errors.append(f"[抖音口播混入英文] 台词 `{cleaned[:24]}` 含英文句子；抖音口播使用中文普通话或方言")
            elif re.search(r"[A-Za-z]{2,}", cleaned) and not re.search(r"[\u4e00-\u9fff]", cleaned):
                errors.append(f"[抖音口播混入英文] 台词 `{cleaned[:24]}` 无中文；抖音口播使用中文普通话或方言")
            for part in re.split(r"[。！？!?；;，,、\n]", cleaned):
                part = part.strip()
                if not part:
                    continue
                n = len(re.sub(r"\s+", "", part))
                if n > 25:
                    errors.append(f"[抖音口播单句超长] `{part[:20]}` 共 {n} 字，硬上限 25 字")
                elif n > 18:
                    warnings.append(f"[抖音口播单句偏长] `{part[:20]}` 共 {n} 字，建议 ≤18 字")

    return errors, warnings


def scan(text: str, market: str, model: str = "auto"):
    errors = []
    warnings = []
    pos_part, neg_part = split_positive_and_negative(text)

    pos_no_spec = mask_listing_spec_block(pos_part)
    pos_no_spec = mask_cn_spec_block(pos_no_spec)
    pos_no_locks = mask_community_lock_block(pos_no_spec)
    masked_pos_all = mask_camera(pos_no_locks)
    masked_pos_no_spec = mask_camera(pos_no_locks)

    # ---- 通用 4 类（只作用于正向段）
    for label, patterns in [
        ("价格/促销违规", PRICE_PATTERNS),
        ("尺寸/数量数字违规", SIZE_UNIT_PATTERNS),
        ("夸大/医疗/极限词违规", BANNED_CLAIMS),
        ("抽象AI摄影词", ABSTRACT_AI_WORDS),
    ]:
        target = masked_pos_no_spec if label == "尺寸/数量数字违规" else masked_pos_all
        for pat in patterns:
            for m in re.finditer(pat, target, flags=re.IGNORECASE):
                errors.append(f"[{label}] 正向段命中 `{m.group(0)}`")

    # ---- 限制清单区只查带真实数字的硬违规
    hard_price = re.compile(r"(?:\$\s*\d|￥\s*\d|\d+\s*元|\d+(?:\.\d+)?\s*折)")
    hard_size = re.compile(
        r"\b\d+(?:\.\d+)?\s*(?:inch|inches|cm|mm|ft|feet|ml|oz|pcs)\b"
        r"|\b\d+(?:\.\d+)?\s*(?:厘米|英寸|毫米|毫升)"
    )
    masked_neg = mask_camera(neg_part)
    for pat, name in [(hard_price, "价格"), (hard_size, "尺寸")]:
        for m in pat.finditer(masked_neg):
            errors.append(f"[{name}硬违规] 限制清单区出现具体数字 `{m.group(0)}`")

    if market == "us":
        e2, w2 = scan_us_compliance(text, pos_part)
        errors.extend(e2)
        warnings.extend(w2)

    elif market == "cn":
        if "iPhone 17 Pro Max" not in text:
            warnings.append("[光学底座缺失] 未检测到 `iPhone 17 Pro Max` 实拍引擎锚点")
        if not neg_part.strip():
            warnings.append("[限制清单缺失] 未检测到 `[硬性限制清单]` 或 `【L5 闸门】` 区")
        # 抖音侧：儿童出镜提醒
        if any_match(MINOR_WORDS, text):
            warnings.append(
                "[儿童出镜提醒] 抖音侧建议成人主导，儿童仅作生活场景自然出现"
            )
        e_cn, w_cn = scan_douyin_compliance(text, pos_part)
        errors.extend(e_cn)
        warnings.extend(w_cn)

    # 协议 9：重力锚定（两个市场都必查）
    e3, w3 = scan_gravity_anchor(text, pos_part)
    errors.extend(e3)
    warnings.extend(w3)

    # Muse Video 2.0 模型能力锁（两个市场都校验；auto 检测到 Muse2 时启用）
    e4, w4 = scan_muse_video(text, model)
    errors.extend(e4)
    warnings.extend(w4)

    return errors, warnings


def main():
    p = argparse.ArgumentParser(
        description="Muse 电商提示词合规与一致性硬检（含 Muse Video 2.0 + TikTok Shop US 2026-12）"
    )
    p.add_argument("--market", choices=["us", "cn"], required=True,
                   help="us=TikTok美区(含12项合规闸门), cn=中国抖音")
    p.add_argument("--model", choices=["auto", "muse1", "muse2"], default="auto",
                   help="auto=按文本检测 Muse Video 2.0；muse2=强制校验 Muse2 模型锁；muse1=旧版兼容")
    p.add_argument("--file", help="UTF-8 提示词文件路径")
    p.add_argument("--text", help="直接传入提示词文本")
    args = p.parse_args()

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    elif args.text:
        text = args.text
    else:
        text = sys.stdin.read()

    errors, warnings = scan(text, args.market, args.model)
    print(f"=== Muse 电商提示词校验 ({args.market.upper()} · {args.model.upper()}) ===")
    if errors:
        print(f"拦截错误 ({len(errors)}):")
        for e in errors:
            print(f"  ✗ {e}")
    else:
        print("拦截错误: 0 ✓")

    if warnings:
        print(f"提醒 ({len(warnings)}):")
        for w in warnings:
            print(f"  ! {w}")
    else:
        print("提醒: 0 ✓")

    sys.exit(2 if errors else 0)


if __name__ == "__main__":
    main()
