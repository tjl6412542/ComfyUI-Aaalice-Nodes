from __future__ import annotations

import re
from typing import Callable

SUBCATEGORIES: dict[str, list[str]] = {
    "镜头与光影": [
        "景别与人物构图",
        "视角与镜头方向",
        "背景样式与虚化",
        "光影与色彩氛围",
        "画幅边框与多视图",
    ],
    "动作与姿势": [
        "站姿与整体体态",
        "坐姿与蹲跪",
        "躺卧与趴姿",
        "手臂与手势",
        "腿部与脚部动作",
        "头部与视线动作",
        "手持物品动作",
        "衣物拉扯与日常动作",
        "双人与群体互动",
        "运动休闲与杂项动作",
    ],
    "发型与眼睛": [
        "发色与染色渐变",
        "发长与发质",
        "马尾丸子与编发",
        "刘海与发丝细节",
        "瞳色与异色瞳",
        "眼型与瞳孔细节",
    ],
    "服装与穿搭": [
        "上装与衬衫针织",
        "外套大衣与披风",
        "连衣裙与礼服",
        "半身裙",
        "裤装与短裤",
        "制服与职业装",
        "和服汉服与传统服饰",
        "内衣泳装与紧身衣",
        "盔甲与主题装扮",
        "袜类与腿部穿搭",
        "鞋靴",
        "衣袖领口剪裁与服装状态",
        "其他服装",
    ],
    "配饰与细节": [
        "发饰与头饰",
        "帽子头冠与面纱",
        "眼镜眼罩与面具",
        "耳饰项链与首饰",
        "领带领结与围巾",
        "手套与腕臂饰",
        "腰带腿饰与包袋",
        "美甲纹身与其他配饰",
    ],
    "表情与五官": [
        "微笑与开心",
        "脸红与害羞",
        "哭泣与悲伤",
        "生气惊讶与特殊情绪",
        "嘴部牙齿与舌头",
        "眉眼状态与面部细节",
    ],
    "场景与自然": [
        "室内空间与房间",
        "室外街道与建筑",
        "自然地貌与水域",
        "天空天气与时间",
        "花草树木与植物",
        "季节节日与奇幻场景",
        "徽章纹章与作品场景",
    ],
    "画风与媒介": [
        "黑白单色与色调",
        "漫画四格与Q版",
        "手绘水彩与绘画媒介",
        "3D写实像素与特殊风格",
    ],
    "动物与生物": [
        "兽娘与兽耳兽尾",
        "猫狗与陆生动物",
        "鸟类与飞行生物",
        "水生生物与昆虫",
        "幻想生物与宝可梦",
    ],
    "物品与道具": [
        "冷兵器与热武器",
        "食物与饮品",
        "家具与寝具",
        "电子设备与书籍文具",
        "乐器玩具与文体用品",
        "交通工具与机械",
        "日用器物与其他道具",
    ],
    "文字与符号": [
        "颜文字与表情符号",
        "漫画气泡与拟声词",
        "心形星形与几何图案",
        "署名水印与来源文字",
        "梗图界面与杂项符号",
    ],
    "造型与特征": [
        "胸部与上身特征",
        "腰臀与腿足特征",
        "体型身高与年龄气质",
        "肤色皮肤与身体印记",
        "手部耳部与面部轮廓",
        "非人角翼尾与奇幻特征",
        "角色 Cosplay",
    ],
    "成人与亲密": [
        "裸露与衣着状态",
        "私密部位与体液",
        "亲密行为与体位",
        "打码与审查",
        "关系与成人题材",
    ],
    "其他通用": [
        "职业与身份角色",
        "颜色花纹与材质",
        "光效烟雾与元素特效",
        "作品角色形态与再临",
        "画师原创与同人角色",
        "作品专属设定（A–M）",
        "作品专属设定（N–Z与其他）",
        "氛围主题与通用概念",
        "通用词（A–K）",
        "通用词（L–Z与其他）",
    ],
}

def rx(pattern: str) -> re.Pattern[str]:
    return re.compile(pattern, re.IGNORECASE)


def match_pair(en_pat: str, zh_pat: str = "") -> Callable[[str, str], bool]:
    re_en = rx(en_pat) if en_pat else None
    re_zh = rx(zh_pat) if zh_pat else None

    def _fn(t: str, z: str) -> bool:
        if re_en and re_en.search(t):
            return True
        if re_zh and re_zh.search(z):
            return True
        return False

    return _fn


# =====================================================================
# Subcategory rule lists: first match wins within each parent category
# =====================================================================

RULES_CAMERA: list[tuple[str, Callable[[str, str], bool]]] = [
    ("画幅边框与多视图", match_pair(
        r"\b(border|letterbox(?:ed)?|pillarbox(?:ed)?|multiple views|reference sheet|character sheet|split screen|collage|frame|panel|panels|comic|widescreen|panorama|cropped|cut-in|inset|out-of-frame|aspect ratio|fisheye|vignette|polaroid|photo inset|grid|split|sequence|before and after|turnaround|lineup)\b",
        r"(边框|宽屏|多视图|参考图|分镜|画幅|裁切|画框|插图框|分屏|拼贴|出框|三视图|设定图)",
    )),
    ("背景样式与虚化", match_pair(
        r"\b(background|bg|backdrop|depth of field|bokeh|blurry|blurred|gradient|abstract|polka dot|plaid|checkered|striped|white bg|black bg|transparent|zoom layer|chromatic aberration|motion blur|speed lines|radial|halftone|focus lines|silhouette)\b",
        r"(背景|虚化|景深|纯色|渐变|色差|模糊|散景|集中线|网点|剪影)",
    )),
    ("光影与色彩氛围", match_pair(
        r"\b(light|lighting|lit|shadow|shadows|glow|glowing|sunbeam|sunlight|moonlight|backlight|backlit|rim light|spotlight|neon|daylight|warm|cool|dark|dim|bright|contrast|overexposed|underexposed|saturated|desaturated|palette|hue|color|colour|tint|tone|sepia|bloom|flare|lens flare|caustics|god rays|ray|rays|dappled|ambient|chiaroscuro|reflection|reflections|shiny|glossy|iridescent|shading|shaded)\b",
        r"(光|影|逆光|灯光|光照|发光|辉光|霓虹|日光|月光|阴影|明暗|高光|色彩|色调|色温|反光|光晕|眩光)",
    )),
    ("视角与镜头方向", match_pair(
        r"\b(angle|view|perspective|pov|from above|from below|from behind|from side|profile|dutch angle|bird|worm|overhead|low-angle|high-angle|looking|camera|tilt|foreshortening|vanishing point|isometric|top-down|bottom-up|upside-down|eye-level|three-quarter|front|back|sideways|rear|wide shot|telephoto|composition|rule of thirds|symmetrical|asymmetric|centered|diagonal)\b",
        r"(视角|俯拍|仰拍|侧面|背面|正面|第一人称|透视|镜头|倒置|构图|对称|俯视|仰视|低角度|高角度|平视|看向)",
    )),
    ("景别与人物构图", match_pair(
        r"\b(body|shot|portrait|headshot|bust|waist|knee|feet|close-up|closeup|medium|wide|long shot|extreme|full|upper|lower|cowboy|solo focus|focus|macro|face|eyes|hands|thigh|crotch|foot)\b",
        r"(全身|半身|特写|肖像|大头|景别|大腿|腰|胸像|聚焦|近景|远景|中景)",
    )),
]

RULES_POSE: list[tuple[str, Callable[[str, str], bool]]] = [
    ("双人与群体互动", match_pair(
        r"\b(hug|hugging|cuddle|embrace|kiss|kissing|hold hands|holding hands|carry|carrying|bridal|piggyback|shoulder ride|lap pillow|headpat|petting|patting|grooming|feeding|whisper|licking|biting|pinning|kabedon|grappling|fighting|punch|kick|slap|chok|strang|wrestl|pulling another|leaning on another|back-to-back|facing another|together|mutual|duo|group|crowd|pair|couple|handshake|high five|fist bump|chase|chasing|escort|dance with|dancing together|sharing|matching|helping|comforting|teasing|scolding|pointing at another|looking at another|staring at another|grabbing another|touching another|spank|carrying another)\b",
        r"(拥抱|牵手|亲吻|接吻|抱起|公主抱|背着|膝枕|摸头|喂食|壁咚|战斗|殴打|背靠背|互相|两人|双人|群体|互动|打闹|追逐|共舞)",
    )),
    ("躺卧与趴姿", match_pair(
        r"\b(lying|lie down|reclining|on back|on stomach|on side|prone|supine|fetal|sprawled|sleeping|asleep|nap|lounging|floating|suspended|hung|falling|toppling|collapsing|crawling|all fours|prostrat|dogeza|planking)\b",
        r"(躺|趴|仰卧|俯卧|侧卧|卧姿|睡着|睡觉|打盹|爬行|四肢着地|跌倒|坠落|悬浮|漂浮|土下座)",
    )),
    ("坐姿与蹲跪", match_pair(
        r"\b(sit|sitting|seated|squat|squatting|crouch|crouching|kneel|kneeling|seiza|wariza|yokozuwari|indian style|cross-legged|on chair|on bench|on ground|on floor|on bed|on lap|straddling|perched|curled up|hugging knees|throne)\b",
        r"(坐|蹲|跪|正坐|盘腿|抱膝|鸭子坐|跨坐|倚坐|蜷缩)",
    )),
    ("手持物品动作", match_pair(
        r"\b(holding|hold|gripping|clutching|wielding|carrying|brandishing|grasping)\b",
        r"(手持|拿着|抱着|握着|提着|举着|端着)",
    )),
    ("衣物拉扯与日常动作", match_pair(
        r"\b(pull|pulling|lift|lifting|tug|tugging|untie|tie|tying|zip|unzip|button|unbutton|undress|undressing|adjust|adjusting|brush|brushing|comb|combing|wipe|wiping|pour|pouring|drink|drinking|eat|eating|smoke|smoking|read|reading|write|writing|typing|skirt lift|shirt lift|clothes lift|clothes pull|clothes tug|bikini pull|panties pull|strap pull|twirl hair|play with hair|grab|grabbing|scratch|pinch|squeeze)\b",
        r"(撩起|掀裙|拉扯|脱衣|穿衣|整理|调整|系带|解开|喝|吃|抽烟|读书|写字|打字|抓|捏|揉|按|擦|梳|拉|掀)",
    )),
    ("腿部与脚部动作", match_pair(
        r"\b(leg|legs|foot|feet|knee|knees|thigh|thighs|heel|toe|toes|step|stepping|stride|walk|walking|run|running|sprint|jog|jump|jumping|leap|hop|skip|kick|kicking|stomp|stand on one leg|leg up|legs up|leg lift|spread legs|legs apart|crossed legs|tiptoe|pigeon|valgus|split|splits|high kick|feet up|dangling legs|swinging legs|bent knee|knees up)\b",
        r"(腿|脚|膝|踩|踢|跨|跑|跳|走|踮脚|劈叉|翘腿|跷二郎腿|张开腿|并腿|抬腿|屈膝)",
    )),
    ("手臂与手势", match_pair(
        r"\b(hand|hands|arm|arms|finger|fingers|wrist|elbow|palm|fist|wave|waving|point|pointing|peace sign|v sign|thumbs|salute|beckon|snap|clap|applause|shrug|raise|raised|stretch|stretching|crossed arms|behind head|behind back|on hip|on hips|on chest|on face|on cheek|on chin|on lap|on waist|on stomach|on thighs|covering|cupping|heart hands|finger heart|ok sign|middle finger|rock on|double v|paw pose|claw pose|reaching|akimbo|shushing|saluting|praying|clasp|interlocked|crossed fingers|gun gesture|gesture)\b",
        r"(手|臂|指|拳|挥手|比耶|比心|点赞|敬礼|双手|单手|举手|托腮|叉腰|抱胸|抱臂|背手|捂|伸手|招手|鼓掌|祈祷|手势)",
    )),
    ("头部与视线动作", match_pair(
        r"\b(head tilt|tilt head|nod|nodding|shake head|turn head|turning head|look|looking|glance|glancing|gaze|stare|staring|peek|peeking|wink|blink|squint|glare|eye contact|avert|look back|looking back|over shoulder|chin on hand|chin rest|whisper|sniff|smell|yawn|cough|sneeze|spit|air kiss)\b",
        r"(歪头|回头|转头|低头|抬头|视线|看|盯|窥视|回眸|瞥|凑近|贴耳|低语)",
    )),
    ("站姿与整体体态", match_pair(
        r"\b(stand|standing|stance|contrapposto|upright|straight|lean|leaning|slouch|arch|arched|bend|bending|bent over|bow|bowing|curtsy|sway|turn|turning|twisted|torsion|posture|balanced|at attention|parade rest|facing|action pose|dynamic pose)\b",
        r"(站|站姿|挺立|倚靠|靠墙|弯腰|鞠躬|弓背|扭身|转身|平衡|体态|姿势)",
    )),
    ("运动休闲与杂项动作", lambda t, z: True),
]

RULES_HAIR_EYE: list[tuple[str, Callable[[str, str], bool]]] = [
    ("瞳色与异色瞳", match_pair(
        r"\b(eyes?|iris|pupils?)\b.*\b(blue|red|green|yellow|gold|golden|purple|violet|pink|orange|brown|black|white|grey|gray|silver|aqua|cyan|teal|amber|crimson|emerald|indigo|magenta|rainbow|multicolor|two-tone|gradient)\b|"
        r"\b(blue|red|green|yellow|gold|golden|purple|violet|pink|orange|brown|black|white|grey|gray|silver|aqua|cyan|teal|amber|crimson|emerald|indigo|magenta|rainbow|multicolor|two-tone|gradient|light|dark|pale|bright|deep)\s+(eyes?|iris|pupils?)\b|"
        r"\b(heterochromia|mismatched|colored sclera|black sclera|red sclera)\b",
        r"(眼|瞳|虹膜|异色瞳|巩膜).*(色|黑|白|红|蓝|绿|黄|金|紫|粉|橙|棕|灰|银|青|琥珀|虹)|(蓝|红|绿|黄|金|紫|粉|橙|棕|黑|白|灰|银|青|深|浅|琥珀)(眼|瞳)",
    )),
    ("眼型与瞳孔细节", match_pair(
        r"\b(eyes?|eye|iris|pupil|pupils|eyelash|eyelashes|eyebrow|eyebrows|eyelid|eyelids|sclera|tareme|tsurime|sanpaku|jitome|slit|vertical|ringed|spiral|star-shaped|heart-shaped|flower-shaped|diamond-shaped|x-shaped|symbol-shaped|cross-shaped|empty|blank|dull|glassy|sparkl|glowing|narrow|wide|round|sharp|soft|droopy|upturned|half-closed|closed|one eye|blind|blindfold|thick eyebrows|v-shaped)\b",
        r"(眼型|瞳孔|睫毛|眉毛|眼睑|下垂眼|吊眼|三白眼|死鱼眼|竖瞳|星形瞳|心形瞳|空洞眼|高光眼|眼白|细长眼|圆眼|眼线|眼影)",
    )),
    ("发色与染色渐变", match_pair(
        r"\b(hair|locks|bangs)\b.*\b(blonde|blond|black|white|silver|grey|gray|brown|brunette|red|orange|yellow|gold|golden|green|blue|aqua|cyan|teal|purple|violet|pink|magenta|multicolor|two-tone|gradient|streaked|colored|dyed|split-color|inner|roots|tips|rainbow|pastel|platinum|auburn|chestnut|mahogany|ginger|lavender|lilac|mint|peach|coral|rose|crimson|scarlet|navy|indigo|azure|emerald|jade|dark|light|pale|bright|deep|vivid|strawberry|ash|beige|cream|tan|copper)\b|"
        r"\b(blonde|blond|black|white|silver|grey|gray|brown|brunette|red|orange|yellow|gold|golden|green|blue|aqua|cyan|teal|purple|violet|pink|magenta|multicolor|two-tone|gradient|streaked|dyed|split|rainbow|pastel|platinum|auburn|chestnut|lavender|mint|peach|crimson|navy|indigo|emerald|dark|light|pale|bright|deep|ash|beige|cream)\s+(hair|locks|bangs)\b|"
        r"\b(multicolored hair|two-tone hair|gradient hair|streaked hair|colored tips|colored inner hair|split-color hair)\b",
        r"(发色|头发|发梢|挑染|渐变发|双色发|多色发|黑发|白发|金发|银发|灰发|棕发|红发|蓝发|绿发|紫发|粉发|橙发|黄发|青发|褐发|栗发|浅色发|深色发)",
    )),
    ("马尾丸子与编发", match_pair(
        r"\b(ponytail|twintails?|twin tails|pigtails?|braid|braids|braided|bun|buns|double bun|chignon|updo|topknot|odango|side up|two side up|one side up|half up|dreadlocks|cornrows|ringlets|drill|drills|twin drills|low ponytail|high ponytail|side ponytail|side braid|french braid|crown braid|hair ring|hair bobbles|scrunchie)\b",
        r"(马尾|双马尾|辫|编发|丸子|发髻|团子|扎发|绑发|束发|盘发|卷钻|侧马尾|高马尾|低马尾|半扎)",
    )),
    ("发长与发质", lambda t, z: (
        not re.search(r"\b(arm|chest|body|leg|pubic|facial|ear|nose|back|armpit)\s+hair\b", t, re.IGNORECASE)
        and match_pair(
            r"\b(long hair|short hair|medium hair|very long hair|absurdly long hair|extra long hair|shoulder[- ]length|waist[- ]length|knee[- ]length|floor[- ]length|ankle[- ]length|straight hair|smooth hair|silky hair|glossy hair|shiny hair|thick hair|thin hair|fine hair|voluminous hair|bushy hair|fluffy hair|curly hair|wavy hair|spiky hair|frizzy hair|poofy hair|bob cut|pixie cut|wolf cut|shaggy hair|hair length|hair texture|bald|shaved head|buzzcut)\b",
            r"(长发|短发|中长发|齐肩|及腰|及地|直发|顺滑|光泽|浓密发|发长|发质|卷发|波浪发|刺猬头|蓬松发|光头|寸头|波波头)",
        )(t, z)
    )),
    ("刘海与发丝细节", match_pair(
        r"\b(bangs|fringe|ahoge|antenna|cowlick|sidelocks|side locks|forelock|parted|parting|swept|blunt|choppy|wispy|crossed|covering|between eyes|tucked|hair over|strands|loose|messy|disheveled|bedhead|floating|blowing|flowing|wind|wet hair|slicked|curtain|hime cut|asymmetrical|feathered|layered|intake|vents|hair flaps|hair tubes|flipped|pompadour|mullet|undercut|mohawk|fade|split|hairstyle|haircut|hair held back|leaves on hair)\b",
        r"(刘海|呆毛|鬓发|碎发|发丝|姬发|偏分|中分|齐刘海|斜刘海|凌乱发|飘发|湿发|遮眼|露额|分头|碎剪|向后拢|发型)",
    )),
]

# Specific garment types BEFORE trim/collar/sleeve modifiers!
RULES_CLOTHING: list[tuple[str, Callable[[str, str], bool]]] = [
    ("内衣泳装与紧身衣", match_pair(
        r"\b(bikini|swimsuit|swimwear|one-piece swimsuit|school swimsuit|sukumizu|competition swimsuit|sling bikini|micro bikini|string bikini|rash guard|sarong|lingerie|underwear|panties|bra|brassiere|sports bra|bandeau|bustier|corset|garter|negligee|babydoll|chemise|slip|teddy|boxers|briefs|thong|g-string|loincloth|fundoshi|pasties|leotard|bodysuit|unitard|zentai|catsuit|plugsuit|latex|rubber|vinyl|spandex|nightgown|pajamas|sleepwear|bathrobe|naked towel|naked apron|naked shirt|virgin killer|reverse bunny|playboy bunny|bunny suit)\b",
        r"(比基尼|泳装|泳衣|死库水|内衣|内裤|文胸|胸罩|胖次|丁字裤|紧身衣|连体衣|蕾丝内衣|睡衣|浴袍|浴巾|情趣|兜裆布|兔女郎|乳贴|束腹|连体紧身)",
    )),
    ("和服汉服与传统服饰", match_pair(
        r"\b(kimono|yukata|haori|hakama|obi|furisode|miko|shrine maiden|tabi|geta|zori|waraji|hanfu|cheongsam|qipao|china dress|chinese clothes|changshan|hanbok|ao dai|sari|dirndl|lederhosen|kilt|toga|poncho|serape|dashiki|kaftan|abaya|hijab|niqab|burqa|traditional|japanese clothes|korean clothes|ninja|samurai|ronin|geisha|maiko|oiran|happi|jinbei|kasa|sedge hat|tasuki)\b",
        r"(和服|浴衣|袴|羽织|振袖|巫女|汉服|旗袍|中式|韩服|唐装|和风|民族|传统|忍者|武士|艺伎|花魁|甚平|法被|木屐|足袋)",
    )),
    ("制服与职业装", match_pair(
        r"\b(uniform|school uniform|sailor|serafuku|blazer|gakuran|tracksuit|gym uniform|buruma|maid|waitress|butler|nurse|doctor|lab coat|police|officer|detective|soldier|military|army|navy|air force|marine|pilot|captain|general|commander|admiral|sailor suit|stewardess|flight attendant|chef|cook|baker|firefighter|judge|lawyer|priest|nun|habit|monk|cleric|pope|bishop|minister|idol|cheerleader|gymnast|athlete|jersey|sportswear|racing|race queen|mechanic|construction|office|business|suit|tuxedo|salaryman|teacher|librarian|secretary|student|graduation|academic|scout|lifeguard|bartender|casino|dealer|magician|circus|clown|jester|astronaut)\b",
        r"(制服|校服|水手服|西装|燕尾服|运动服|体操服|女仆|管家|护士|医生|白大褂|警服|警察|军装|海军|空军|飞行员|船长|厨师|消防|神父|修女|修士|偶像|啦啦队|球衣|赛车|工装|职业|OL|宇航服|魔术师)",
    )),
    ("盔甲与主题装扮", match_pair(
        r"\b(armor|armour|plate armor|chainmail|gauntlet|greaves|pauldron|cuirass|breastplate|helmet|visor|knight|paladin|samurai armor|mecha|exoskeleton|power armor|cyber|cyberpunk|steampunk|dieselpunk|gothic|lolita|goth|punk|emo|visual kei|witch|wizard|mage|sorcerer|sorceress|necromancer|druid|ranger|archer|rogue|assassin|thief|bandit|pirate|buccaneer|cowboy|western|vampire|zombie|mummy|ghost|demon|devil|angel|valkyrie|fairy|elf|dwarf|barbarian|gladiator|spartan|fantasy|medieval|victorian|edwardian|rococo|baroque|renaissance|regency|flapper|disco|hippie|bohemian|harajuku|gyaru|jiraikei|subculture|cosplay|costume|disguise|mascot|kigurumi|fursuit|santa|christmas|halloween|easter|wedding|bridal)\b",
        r"(盔甲|铠甲|护甲|板甲|锁子甲|护肩|护臂|护胫|骑士|机甲|赛博|蒸汽朋克|哥特|洛丽塔|朋克|魔女|法师|巫师|游侠|刺客|盗贼|海盗|牛仔|吸血鬼|恶魔|天使|圣诞|万圣|婚纱|新娘|cosplay|角色扮演|玩偶服|古装|中世纪|维多利亚|主题装|服装套)",
    )),
    ("鞋靴", match_pair(
        r"\b(shoes?|boots?|booties|heels?|high heels|stilettos|pumps|platforms|wedges|loafers|oxfords|brogues|sneakers?|trainers?|running shoes|canvas shoes|flats|ballet flats|mary janes|sandals?|flip-flops|slides|slippers?|clogs|mules|espadrilles|moccasins|cleats|skates|uwabaki|footwear|combat boots|knee boots|thigh boots|ankle boots|rain boots|cowboy boots|riding boots|lace-up boots|jackboots)\b",
        r"(鞋|靴|高跟|凉鞋|拖鞋|运动鞋|皮鞋|帆布鞋|乐福鞋|玛丽珍|长靴|短靴|及膝靴|马丁靴|厚底|坡跟|室内鞋|靴子)",
    )),
    ("袜类与腿部穿搭", match_pair(
        r"\b(socks?|stockings?|thighhighs?|thigh highs?|pantyhose|tights|leggings|kneehighs?|knee highs?|ankle socks|crew socks|bobby socks|loose socks|leg warmers|spats|gaiters|stirrup|fishnets?|striped socks|lace-top|stay-ups|sheer tights|torn pantyhose|uneven legwear|single sock|single thighhigh|compression shorts|legwear|hosiery|footless|open-crotch|zettai ryouiki)\b",
        r"(袜|丝袜|连裤袜|过膝袜|长筒袜|短袜|中筒袜|渔网袜|泡泡袜|护腿|腿套|紧身裤袜|裤袜|单腿袜|破洞袜|吊带袜|打底裤|绝对领域)",
    )),
    ("连衣裙与礼服", match_pair(
        r"\b(dress|dresses|gown|gowns|sundress|maxi|midi|mini dress|cocktail|evening gown|ballgown|prom|tea-length|shift dress|sheath dress|wrap dress|shirt dress|sweater dress|jumper dress|pinafore|apron dress|tunic|sarafan|robe|muumuu|one-piece|slip dress|skater dress|mermaid dress|a-line)\b",
        r"(连衣裙|长裙|礼服|晚礼服|舞会裙|吊带裙|衬衫裙|针织裙|背心裙|背带裙|太阳裙|茶歇裙|A字裙|鱼尾裙|袍子)",
    )),
    ("半身裙", match_pair(
        r"\b(skirt|skirts|miniskirt|mini skirt|micro skirt|maxiskirt|midiskirt|pleated skirt|pencil skirt|circle skirt|wrap skirt|bubble skirt|tutu|petticoat|crinoline|hoop skirt|skort|kilt|tartan skirt|denim skirt|leather skirt|tennis skirt|suspender skirt|high-waisted skirt|low-rise skirt|overskirt|underskirt|bustle)\b",
        r"(半身裙|短裙|迷你裙|超短裙|百褶裙|铅笔裙|伞裙|蓬蓬裙|裙撑|蛋糕裙|网球裙|背带半身裙|包臀裙|衬裙|长半身裙)",
    )),
    ("裤装与短裤", match_pair(
        r"\b(pants|trousers|jeans|denim|slacks|chinos|khakis|cargo pants|joggers|sweatpants|track pants|yoga pants|capris|culottes|palazzo|harem pants|bell-bottoms|flared pants|baggy pants|shorts|hotpants|short shorts|dolphin shorts|denim shorts|boardshorts|bermuda|cargo shorts|cycling shorts|bike shorts|bloomers|overalls|dungarees|jumpsuit|romper|playsuit|bib overalls|jodhpurs|breeches)\b",
        r"(裤|长裤|短裤|牛仔裤|热裤|工装裤|运动裤|阔腿裤|西裤|铅笔裤|喇叭裤|七分裤|灯笼裤|背带裤|连体裤|休闲裤|瑜伽裤|五分裤)",
    )),
    ("外套大衣与披风", match_pair(
        r"\b(jacket|coat|overcoat|trench|pea coat|duffel|parka|windbreaker|bomber|varsity|leather jacket|denim jacket|blazer|cardigan|shrug|bolero|cape|capelet|cloak|mantle|poncho|shawl|stole|hoodie|zip-up|anorak|vest|waistcoat|gilet|puffer|down jacket|fur coat|fleece|duster|greatcoat|frock|tailcoat|outerwear|sweater vest|tabard|surcoat|double-breasted)\b",
        r"(外套|大衣|夹克|风衣|羽绒服|冲锋衣|开衫|马甲|背心|卫衣|连帽衫|披风|斗篷|披肩|西装外套|牛仔外套|皮夹克|棉服|短外套|外搭)",
    )),
    ("上装与衬衫针织", match_pair(
        r"\b(shirt|shirts|blouse|t-shirt|tee|top|tops|tank top|camisole|tube top|crop top|halter top|polo|henley|jersey|sweater|pullover|knit|jumper|turtleneck|sweatshirt|bodice|apron|smock|flannel|oxford|button-up|button-down|dress shirt|undershirt|singlet|mesh top|ribbed|thermal)\b",
        r"(衬衫|上衣|T恤|短袖衫|长袖衫|毛衣|针织衫|高领衫|吊带|抹胸|露脐|Polo|罩衫|围裙|打底衫|衬衣|汗衫)",
    )),
    ("衣袖领口剪裁与服装状态", match_pair(
        r"\b(sleeves?|sleeved|sleeveless|short sleeves|long sleeves|puffy sleeves|detached sleeves|wide sleeves|bell sleeves|raglan|rolled up|collar|mock neck|v-neck|scoop neck|boat neck|halter|halterneck|off-shoulder|off shoulder|cold shoulder|strapless|spaghetti|straps|open-back|backless|back cutout|cutout|slit|split|cropped|crop|high-low|asymmetrical|pleated|ruffled|frilled|frills|lace|laced|embroidered|sheer|transparent|see-through|translucent|mesh|zipper|zipped|unzipped|button|buttoned|unbuttoned|tied|untied|tucked|untucked|torn|ripped|shredded|tattered|damaged|battle damage|dirty|muddy|stained|wet|damp|soaked|sweaty|wrinkled|creased|baggy|oversized|tight|fitted|skin-tight|clingy|loose|flowing|billowing|layered|trimmed|piped|hem|cuff|cuffs|lapel|pocket|pockets|hood|hooded|drawstring|belted|sashed|corseted|open|closed|unfastened|pulled|pushed|slipping|falling off|partially)\b",
        r"(袖|领|领口|高领|低领|圆领|V领|无袖|短袖|长袖|泡泡袖|分离袖|露肩|无肩带|露背|镂空|开衩|百褶|荷叶边|蕾丝|透明|薄透|系带|纽扣|拉链|破损|撕裂|湿透|褶皱|宽松|修身|紧身|超大|短款|叠穿|衣摆|兜帽|口袋|翻领|滚边|敞开|滑落|解开)",
    )),
    ("其他服装", lambda t, z: True),
]

RULES_ACCESSORIES: list[tuple[str, Callable[[str, str], bool]]] = [
    ("发饰与头饰", match_pair(
        r"\b(hair ornament|hair ribbon|hair bow|hairband|hair band|headband|hairpin|hairclip|hair clip|barrette|scrunchie|bobble|hair tie|hair ring|hair bead|hair bell|hair flower|hair feather|hair jewel|hair stick|kanzashi|comb|hairpiece|hair charm|hairnet|hair scarf|hair wrap|bandana|headpiece|headdress|headgear|headwear|alice band|sweatband|antler|fake ears|cat ears headband|rabbit ears headband|maid headdress|bridal headdress|laurel|wreath|floral wreath|flower crown|circlet|diadem|tiara|halo|horn ornament|ear ornament|ear cuff|tassel hair)\b",
        r"(发饰|发箍|发带|发夹|发卡|发簪|发圈|发花|头饰|头花|头带|发结|发网|抓夹|发梳|假兽耳|花环|头巾)",
    )),
    ("帽子头冠与面纱", match_pair(
        r"\b(hat|hats|cap|caps|beret|beanie|fedora|trilby|top hat|bowler|derby|boater|panama|sun hat|straw hat|witch hat|wizard hat|santa hat|party hat|nurse cap|police cap|military cap|peaked cap|sailor hat|pirate hat|cowboy hat|helmet|hard hat|bike helmet|hood|cowl|bonnet|tam|ushanka|fez|turban|hijab|wimple|mitre|crown|coronet|tiara|diadem|veil|face veil|bridal veil|visor|sun visor|baseball cap|newsboy|bucket hat|flat cap|cloche|kepi|bicorne|tricorne|shako|garrison|pillbox|fascinator|mortarboard|graduation cap|sedge hat|kasa|kabuto|sombrero|headwrap|kerchief)\b",
        r"(帽|头冠|皇冠|王冠|头盔|面纱|帽檐|贝雷帽|棒球帽|礼帽|草帽|巫师帽|毛线帽|鸭舌帽|遮阳帽|头巾|斗笠|渔夫帽|护士帽|军帽|海盗帽|牛仔帽|圣诞帽|兜帽)",
    )),
    ("眼镜眼罩与面具", match_pair(
        r"\b(glasses|eyeglasses|sunglasses|eyewear|spectacles|monocle|pince-nez|goggles|visor|blindfold|eyepatch|eye patch|mask|gas mask|surgical mask|face mask|masquerade|domino mask|kitsune mask|oni mask|plague mask|balaclava|mouth mask|respirator|half-mask|full-face mask|swimming goggles|ski goggles|aviators|round glasses|rimless|semi-rimless|tinted|opaque glasses|frames|shades|reading glasses|loupe|scouter)\b",
        r"(眼镜|墨镜|太阳镜|护目镜|眼罩|独眼罩|面具|口罩|面罩|单片镜|防毒面具|狐狸面具|面饰|目镜|侦测器)",
    )),
    ("耳饰项链与首饰", match_pair(
        r"\b(earring|earrings|ear cuff|ear stud|hoop|drop earring|chandelier|necklace|choker|collar|pendant|locket|amulet|talisman|rosary|cross necklace|dog tag|medallion|medal|chain|beads|pearl|pearls|gem|gemstone|jewel|jewelry|jewellery|brooch|pin|lapel pin|badge|insignia|emblem|cameo|ring|rings|signet|wedding ring|engagement ring|promise ring|knuckle|bracelet|bangle|anklet|torc|nose ring|lip ring|tongue piercing|navel piercing|piercing|piercings|belly chain|body chain|charm|trinket|buckle|button|stud|cufflink)\b",
        r"(耳环|耳钉|耳坠|耳骨夹|项链|项圈|颈圈|颈饰|吊坠|挂坠|坠子|护身符|念珠|宝石|珍珠|珠宝|首饰|胸针|徽章|别针|戒指|指环|手链|手镯|脚链|穿环|耳洞|脐环|唇环|鼻环|身体链|奖章)",
    )),
    ("领带领结与围巾", match_pair(
        r"\b(tie|necktie|bowtie|bow tie|ribbon|bow|cravat|ascot|bolo tie|neckerchief|scarf|muffler|snood|bandana|kerchief|shawls?|stole|boa|feather boa|detached collar|jabot|frilled collar|bib|lanyard|strap|sash|obi|obiage|obijime|cord|tassel|fringe|pom|pom-pom|rosette|knot|loop|braided cord)\b",
        r"(领带|领结|领巾|围巾|丝巾|丝带|蝴蝶结|绶带|披肩|颈巾|项带|流苏|挂绳|饰带|腰绳|领花|波洛领带|假领|围脖)",
    )),
    ("手套与腕臂饰", match_pair(
        r"\b(glove|gloves|mitten|mittens|gauntlet|gauntlets|bracer|bracers|armguard|armband|arm band|armlet|arm warmer|arm warmers|wristband|wrist band|wristlet|wrist cuff|wrist cuffs|cuff|cuffs|sweatband|watch|wristwatch|smartwatch|stopwatch|hand ornament|hand wrap|fingerless|opera gloves|elbow gloves|latex gloves|leather gloves|lace gloves|boxing gloves|handkerchief|detached sleeve|vambrace|pauldron|manacles|handcuffs|shackles|ribbon on wrist)\b",
        r"(手套|露指|护腕|腕带|腕饰|袖套|臂章|臂环|手表|手环|手铐|护臂|腕袖|袖口|护肘|臂饰|拳套)",
    )),
    ("腰带腿饰与包袋", match_pair(
        r"\b(belt|belts|sash|obi|cummerbund|corset belt|chain belt|utility belt|tool belt|holster|sheath|scabbard|pouch|pouches|bag|bags|handbag|purse|clutch|tote|satchel|messenger bag|backpack|rucksack|knapsack|duffel|suitcase|luggage|briefcase|waist bag|fanny pack|sling bag|crossbody|shoulder bag|drawstring bag|school bag|randoseru|tote bag|shopping bag|basket|wallet|coin purse|thigh strap|thigh band|garter|leg band|leg strap|ankle strap|leglet|knee pad|shin guard|boot strap|spur|suspender|suspenders|braces|harness|bandolier|shoulder strap|keyring|keychain)\b",
        r"(腰带|皮带|腰链|腰包|背带|挎包|背包|书包|手提包|钱包|荷包|包|袋|剑鞘|枪套|腿环|腿带|袜带|脚环|吊袜带|护膝|护腿|扣环|钥匙扣|肩带|挂饰|绑带)",
    )),
    ("美甲纹身与其他配饰", match_pair(
        r"\b(nail|nails|nail polish|manicure|pedicure|makeup|lipstick|eyeshadow|eyeliner|blush|mascara|foundation|tattoo|henna|body paint|sticker|bandaid|bandage|plaster|patch|headphones|earphones|earbuds|headset|microphone|earpiece|bluetooth|safety pin|zipper|feather|bell|bells|collar bell|jingle|umbrella|parasol|fan|folding fan|cane|walking stick|key|lock|padlock|chain|chains|rope|whistle|tag|label|ornament|accessory|accessories|decor|decoration)\b",
        r"(美甲|指甲|指甲油|妆|口红|纹身|贴纸|创可贴|绷带|耳机|耳麦|麦克风|铃铛|别针|羽毛|扇子|伞|拐杖|锁|钥匙|链|绳|哨子|装饰|配饰|饰品|挂件|标签)",
    )),
]

RULES_EXPRESSION: list[tuple[str, Callable[[str, str], bool]]] = [
    ("嘴部牙齿与舌头", match_pair(
        r"\b(mouth|lips|tongue|teeth|tooth|fang|fangs|snaggletooth|canine|gum|saliva|drool|lick|licking|bite|biting|chew|pout|pouting|parted lips|open mouth|closed mouth|wide mouth|triangle mouth|cat mouth|omega|wavy mouth|dot mouth|sideways mouth|grin|smirk|sneer|snarl|yawn|whistle|kiss|pucker|duck face|cheek|cheeks|puff|puffed|chin|jaw|braces|buck teeth|shark teeth|missing tooth|vampire teeth|split tongue|long tongue|tongue out|blep|mlem|licking lips|biting lip)\b",
        r"(嘴|唇|舌|牙|虎牙|尖牙|齿|口水|唾液|舔|咬|嘟嘴|噘嘴|鼓脸|猫嘴|张嘴|闭嘴|抿嘴|咧嘴|露齿|哈欠|吐舌|唇彩)",
    )),
    ("脸红与害羞", match_pair(
        r"\b(blush|blushing|blushed|flushed|red face|red cheeks|full-face blush|nose blush|ear blush|shy|bashful|embarrassed|flustered|nervous|timid|sheepish|awkward|hesitant|coy|demure|modest|ashamed|guilty|sweatdrop|sweat drop|nosebleed|aroused|fever|uneasy)\b",
        r"(脸红|红晕|害羞|羞涩|羞耻|尴尬|紧张|不安|不好意思|局促|慌张|流鼻血|汗珠|发烧|潮红|腼腆)",
    )),
    ("哭泣与悲伤", match_pair(
        r"\b(cry|crying|tears|teary|tearful|weeping|sobbing|bawling|sniffling|wailing|streaming tears|teardrop|sad|sadness|unhappy|depressed|gloomy|gloom|melancholy|sorrow|grief|mourn|heartbroken|lonely|despair|hopeless|miserable|disappointed|dejected|downcast|frown|frowning|glum|sullen|Hurt|pain|suffering|agony|distress|regret|sorry|apologetic|wincing|grimace|worried|anxious|troubled|concerned|distressed|pained|bitter|wistful|somber|solemn)\b",
        r"(哭|眼泪|泪|泣|呜|哽咽|悲伤|难过|伤心|忧郁|沮丧|失落|绝望|痛苦|委屈|遗憾|担心|忧虑|焦虑|苦笑|心碎|孤独|落寞|低落|皱眉|愁|哀)",
    )),
    ("生气惊讶与特殊情绪", match_pair(
        r"\b(angry|anger|mad|furious|enraged|rage|wrath|irritated|annoyed|frustrated|grumpy|cranky|glare|glaring|scowl|scowling|glower|snarl|growl|fierce|menacing|threatening|hostile|jealous|envious|resentful|disgust|disgusted|revulsion|contempt|scorn|disdain|dismissive|unimpressed|bored|indifferent|apathetic|stoic|expressionless|deadpan|blank|numb|surprised|surprise|shock|shocked|astonished|amazed|startled|stunned|flabbergasted|dumbfounded|speechless|aghast|horrified|horror|terrified|scared|frightened|afraid|fear|fearful|panic|panicking|paranoid|suspicious|doubt|confused|confusion|bewildered|puzzled|perplexed|blank stare|dizzy|dazed|groggy|drunk|intoxicated|insane|crazy|madness|yandere|manic|hysterical|psychotic|evil|sinister|villainous|malicious|sadistic|masochistic|smug|arrogant|haughty|condescending|proud|confident|determined|serious|focused|intense|stern|strict|commanding|exhausted|tired|sleepy|drowsy|yawning|strained|concentrated|thoughtful|pensive|curious|interested|intrigued|flirty|seductive|sultry|alluring|inviting|tempting|teasing|mischievous|naughty|playful|cheeky|sly|cunning|scheming|plotting|devious|gleeful|ecstatic|orgasm|ahegao|torogao|fucked silly|spaced out|empty|hollow|broken|shadowed|shaded face|pale face|blue face|purple face|dark face|anger vein)\b",
        r"(生气|愤怒|恼火|不爽|瞪|嫉妒|厌恶|鄙视|轻蔑|嫌弃|无聊|冷漠|面无表情|淡定|惊讶|吃惊|震惊|惊吓|害怕|恐惧|恐慌|困惑|疑惑|迷茫|眩晕|醉|疯狂|病娇|邪恶|坏笑|得意|傲慢|自信|认真|严肃|专注|疲惫|困|思索|好奇|诱惑|挑逗|调皮|狡黠|阿黑颜|高潮脸|失神|空洞|黑化|青筋|阴沉)",
    )),
    ("微笑与开心", match_pair(
        r"\b(smile|smiling|happy|happiness|joy|joyful|cheerful|glad|pleased|delighted|elated|excited|enthusiastic|energetic|bright|radiant|beaming|grin|grinning|laugh|laughing|laughter|giggle|chuckle|cackle|snicker|teehee|smirk|smirking|content|satisfied|serene|peaceful|calm|relaxed|gentle|warm|kind|affectionate|loving|tender|fond|adore|adoring|doting|bliss|blissful|euphoric|relieved|hopeful|optimistic|proud|triumphant|amused|entertained|bemused|welcoming|friendly|heart eyes|sparkling eyes|starry|closed-eye smile|light smile|soft smile|sweet smile|big smile|forced smile|wry smile|nervous smile|evil smile|seductive smile|fang smile|open-mouthed smile)\b",
        r"(笑|微笑|开心|高兴|快乐|喜悦|愉快|欢喜|兴奋|元气|灿烂|大笑|窃笑|轻笑|偷笑|满足|平静|温柔|慈爱|幸福|陶醉|安心|友善|自豪|欣慰|坏笑|苦笑|浅笑|甜笑|歪嘴笑|露齿笑|眯眼笑)",
    )),
    ("眉眼状态与面部细节", match_pair(
        r"\b(eye|eyes|eyebrow|eyebrows|eyelid|eyelids|eyelash|eyelashes|wink|winking|blink|blinking|squint|narrowed|wide-eyed|wide eyes|half-closed|closed eyes|one eye closed|empty eyes|rolling eyes|cross-eyed|upturned|furrowed|raised eyebrow|arched|v-shaped|nose|freckle|mole|dimple|wrinkle|crease|eyebags|dark circles|sweat|tear|vein|scar|face|facial|gaze|expression|look|stare|pupil|iris|sparkle|glint|gloss|highlight|shine|reflection|white eyes|black eyes|glowing|bloodshot|watering)\b",
        r"(眉|眼|睫|眨眼|眯眼|闭眼|半闭|睁大|翻白眼|斜眼|眼神|雀斑|痣|酒窝|皱纹|眼袋|黑眼圈|汗|光泽|面部|表情|神态|脸色)",
    )),
]

RULES_SCENE: list[tuple[str, Callable[[str, str], bool]]] = [
    ("徽章纹章与作品场景", match_pair(
        r"\b(emblem|crest|insignia|logo|flag|banner|coat of arms|sigil|monogram|arknights|idolmaster|genshin|touhou|fate|azur lane|kancolle|blue archive|honkai|pokemon|splatoon|hololive|lovelive|bang dream|umamusume|nikke|granblue|persona|zelda|mario|sonic|final fantasy|kingdom hearts|minecraft|terraria|jojo|naruto|bleach|one piece|dragon ball|evangelion|gundam|vocaloid|project sekai|nijisanji|girls frontline|princess connect|fgo|cosplay|print|meme)\b",
        r"(徽章|纹章|标志|旗帜|校徽|军徽|作品|联动|印花|Cosplay|明日方舟|偶像大师|原神|东方|舰队|蔚蓝档案|碧蓝航线|宝可梦|梗)",
    )),
    ("室内空间与房间", match_pair(
        r"\b(indoors|indoor|room|bedroom|living room|dining room|kitchen|bathroom|shower|restroom|toilet|hallway|corridor|stairway|staircase|stairs|basement|attic|cellar|garage|closet|wardrobe|lobby|foyer|entrance|classroom|library|office|studio|workshop|laboratory|lab|hospital|clinic|infirmary|ward|prison|cell|jail|dungeon|tunnel|subway|station|mall|store|shop|supermarket|market|cafe|coffee|restaurant|diner|bar|pub|tavern|inn|hotel|motel|theater|cinema|auditorium|stage|arena|gym|dojo|onsen|bathhouse|sauna|church|cathedral|chapel|temple|shrine|mosque|synagogue|museum|gallery|bank|courthouse|arcade|casino|club|nightclub|bowling|bakery|bookstore|pharmacy|salon|barber|laundromat|apartment|dorm|loft|penthouse|cabin|cottage|interior|ceiling|floor|wall|door|window|curtain|wallpaper|tile|carpet|rug|tatami|shoji|fusuma|pillar|column|arch|fireplace|hearth|chimney|skylight|elevator|escalator)\b",
        r"(室内|房间|卧室|客厅|餐厅|厨房|浴室|卫生间|厕所|走廊|楼梯|地下室|阁楼|车库|衣帽间|大厅|教室|图书馆|办公室|工作室|实验室|医院|诊所|监狱|地牢|超市|商店|咖啡|餐馆|酒吧|旅馆|酒店|剧院|电影院|舞台|体育馆|道场|游泳池|温泉|澡堂|教堂|寺庙|神社|博物馆|画廊|游戏厅|赌场|夜店|书店|公寓|宿舍|天花板|地板|墙壁|门|窗|窗帘|榻榻米|障子|拉门|柱子|壁炉|电梯)",
    )),
    ("室外街道与建筑", match_pair(
        r"\b(outdoors|outdoor|street|road|path|trail|alley|alleyway|sidewalk|crosswalk|intersection|highway|freeway|boulevard|avenue|lane|driveway|plaza|square|courtyard|patio|terrace|balcony|rooftop|roof|building|buildings|skyscraper|tower|spire|castle|fortress|citadel|palace|mansion|villa|house|home|cottage|cabin|hut|shack|tent|camp|village|town|city|cityscape|metropolis|downtown|suburb|neighborhood|slum|ruin|ruins|bridge|overpass|viaduct|dam|pier|dock|wharf|harbor|port|marina|lighthouse|windmill|waterwheel|fountain|statue|monument|memorial|gate|torii|fence|hedge|rail|railing|guardrail|park|playground|garden|yard|backyard|lawn|farm|barn|silo|ranch|greenhouse|cemetery|graveyard|tomb|pagoda|stadium|amusement|carnival|fair|zoo|aquarium|airport|runway|train station|bus stop|parking|gas station|power plant|factory|warehouse|mine|quarry|urban|skyline|architecture|brick|concrete|asphalt|cobblestone)\b",
        r"(室外|户外|街道|马路|小路|小巷|人行道|斑马线|路口|公路|广场|庭院|露台|阳台|屋顶|天台|建筑|大楼|摩天大楼|高塔|城堡|宫殿|豪宅|别墅|房子|小屋|帐篷|村庄|小镇|城市|都市|废墟|桥|码头|港口|灯塔|风车|喷泉|雕像|纪念碑|大门|鸟居|栅栏|围墙|公园|游乐场|花园|院子|农场|墓地|宝塔|体育场|游乐园|动物园|车站|停车场|工厂|仓库|街景|天际线|石砖|水泥)",
    )),
    ("自然地貌与水域", match_pair(
        r"\b(nature|landscape|scenery|vista|horizon|mountain|mountains|hill|hills|peak|ridge|cliff|canyon|gorge|ravine|valley|meadow|field|plain|prairie|steppe|savanna|tundra|desert|dune|oasis|badlands|mesa|plateau|volcano|crater|lava|magma|rock|rocks|boulder|pebble|stone|gravel|sand|sandy|soil|dirt|mud|clay|cave|cavern|grotto|glacier|iceberg|ice|frost|snowfield|arctic|antarctic|water|ocean|sea|bay|gulf|lagoon|cove|strait|coast|coastline|shore|shoreline|beach|seaside|lake|pond|pool|puddle|marsh|swamp|bog|wetland|river|stream|creek|brook|canal|waterfall|cascade|rapids|spring|geyser|hot spring|wave|waves|tide|surf|foam|ripple|splash|underwater|seabed|reef|coral|kelp|abyss|island|archipelago|peninsula|terrain)\b",
        r"(自然|风景|地平线|山|丘陵|悬崖|峡谷|沟壑|山谷|草地|草原|平原|荒野|沙漠|沙丘|绿洲|高原|火山|岩浆|岩石|石头|沙|泥|洞穴|冰川|冰|雪原|海|海洋|海湾|海岸|海滩|湖|池塘|水坑|沼泽|湿地|河|溪|运河|瀑布|泉水|波浪|海浪|水下|珊瑚|岛|半岛|水域|地貌)",
    )),
    ("天空天气与时间", match_pair(
        r"\b(sky|skies|cloud|clouds|cloudy|overcast|clear sky|blue sky|night sky|starry|star|stars|constellation|milky way|galaxy|nebula|cosmos|space|outer space|orbit|planet|earth|moon|crescent|full moon|eclipse|sun|sunrise|sunset|dawn|dusk|twilight|evening|afternoon|morning|noon|midday|midnight|day|daytime|night|nighttime|golden hour|blue hour|weather|rain|rainy|drizzle|downpour|storm|thunder|lightning|thunderstorm|hail|sleet|snow|snowy|snowfall|blizzard|flurry|wind|windy|breeze|gust|tornado|hurricane|cyclone|typhoon|fog|foggy|mist|misty|haze|hazy|smog|steam|dew|rainbow|aurora|northern lights|meteor|shooting star|comet|asteroid)\b",
        r"(天空|蓝天|云|多云|阴天|晴|星空|星|银河|星云|宇宙|太空|星球|地球|月|新月|满月|月食|日食|太阳|日出|日落|黎明|黄昏|暮光|清晨|中午|傍晚|夜晚|深夜|白天|天气|雨|暴雨|雷|闪电|暴风|雪|暴雪|风|龙卷风|台风|雾|薄雾|霾|露|霜|彩虹|极光|流星|彗星)",
    )),
    ("花草树木与植物", match_pair(
        r"\b(flower|flowers|floral|blossom|bloom|petal|petals|rose|roses|tulip|lily|lilies|lotus|sunflower|daisy|dandelion|lavender|orchid|iris|peony|chrysanthemum|poppy|camellia|hibiscus|hydrangea|wisteria|sakura|cherry blossom|plum blossom|peach blossom|jasmine|violet|marigold|carnation|daffodil|bluebell|morning glory|bouquet|garland|wreath|tree|trees|pine|oak|maple|birch|willow|palm|bamboo|cypress|cedar|elm|forest|woods|woodland|jungle|rainforest|grove|orchard|taiga|branch|branches|bough|twig|trunk|bark|root|roots|leaf|leaves|foliage|canopy|stump|log|grass|lawn|turf|reed|cattail|fern|moss|lichen|ivy|vine|vines|creeper|bush|shrub|hedge|thicket|briar|bramble|thorn|thorns|clover|shamrock|herb|weed|seaweed|algae|mushroom|mushrooms|fungus|fungi|toadstool|cactus|succulent|plant|plants|potted|berry|berries|acorn|pinecone|sprout|bud|pollen|nectar|botanical|flora)\b",
        r"(花|花瓣|玫瑰|郁金香|百合|莲|荷花|向日葵|雏菊|蒲公英|薰衣草|兰花|牡丹|菊花|罂粟|山茶|绣球|紫藤|樱花|梅花|桃花|茉莉|花束|树|松树|枫树|柳树|棕榈|竹|森林|树林|丛林|树枝|树干|树皮|树根|树叶|落叶|草|芦苇|蕨|苔藓|常春藤|藤蔓|灌木|荆棘|三叶草|水草|海藻|蘑菇|菌|仙人掌|多肉|植物|盆栽|种子|浆果|嫩芽|花苞)",
    )),
    ("季节节日与奇幻场景", lambda t, z: True),
]

RULES_STYLE: list[tuple[str, Callable[[str, str], bool]]] = [
    ("黑白单色与色调", match_pair(
        r"\b(monochrome|greyscale|grayscale|black and white|b&w|sepia|duotone|limited palette|pastel|muted|vibrant|saturated|desaturated|neon|high contrast|low contrast|palette|tone|tinted|spot color|selective color|inverted|duochrome|tritone|flat color|cell shading|cel shading|halftone|screentone|hatching|crosshatching|stippling)\b",
        r"(单色|黑白|灰度|棕褐|限色|色板|色彩|色调|对比度|柔和|鲜艳|饱和|赛璐璐|平涂|网点|排线|反色|双色|局部上色)",
    )),
    ("漫画四格与Q版", match_pair(
        r"\b(comic|manga|4koma|koma|yonkoma|panel|panels|silent comic|webtoon|doujin|doujinshi|chibi|super deformed|cartoon|western comic|caricature|doodle|parody|meme|gag|storyboard|concept|character sheet|expression sheet|cover|magazine|book cover|poster|illustration|card|dakimakura|pillow|sticker|emoji|icon|avatar|fanart|official art|key visual|promo|splash art|end card|eyecatch|title card|cg)\b",
        r"(漫画|四格|条漫|同人|Q版|卡通|美漫|恶搞|分镜|设定|封面|海报|插画|卡片|抱枕|贴纸|表情包|头像|图标|官方|立绘|宣传图|视觉图)",
    )),
    ("手绘水彩与绘画媒介", match_pair(
        r"\b(sketch|lineart|line art|ink|inking|pencil|graphite|charcoal|crayon|chalk|marker|copic|pen|ballpoint|fountain pen|brush|paintbrush|calligraphy|sumi-e|wash|watercolor|watercolour|gouache|acrylic|oil|oil painting|tempera|impasto|fresco|mural|airbrush|spray|graffiti|collage|parchment|canvas|woodcut|linocut|etching|engraving|lithograph|ukiyo-e|traditional|hand-drawn|handmade|craft|origami|embroidery|knitting|crochet|stained glass|mosaic|tapestry|chalkboard|whiteboard|notebook|textured|grain|rough|unfinished|wip|painterly|artistic)\b",
        r"(素描|线稿|水墨|墨|铅笔|炭笔|粉笔|蜡笔|马克笔|钢笔|毛笔|书法|水彩|水粉|丙烯|油画|厚涂|壁画|喷绘|涂鸦|拼贴|画布|木刻|版画|浮世绘|手绘|彩铅|针织|刺绣|彩绘玻璃|马赛克|纹理|草图|未完成|画风|绘画|艺术)",
    )),
    ("3D写实像素与特殊风格", lambda t, z: True),
]

RULES_CREATURE: list[tuple[str, Callable[[str, str], bool]]] = [
    ("兽娘与兽耳兽尾", match_pair(
        r"\b(girl|boy|kemonomimi|animal ears|cat ears|fox ears|wolf ears|dog ears|rabbit ears|horse ears|horse girl|cow girl|cat tail|fox tail|wolf tail|dog tail|rabbit tail|horse tail|cow tail|lion tail|tiger tail|dragon tail|demon tail|shark tail|fake animal ears|animal ear fluff|playboy bunny|bunny suit|animal costume|animal hood)\b",
        r"(兽娘|兽耳|兽尾|猫耳|猫尾|猫娘|狐耳|狐尾|狐娘|兔耳|兔尾|兔娘|兔女郎|狼耳|狼尾|狼娘|狗耳|狗尾|犬娘|马耳|马娘|牛娘|鼠耳|假动物耳)",
    )),
    ("幻想生物与宝可梦", match_pair(
        r"\b(pokemon|digimon|dragon|drake|wyvern|wyrm|hydra|phoenix|griffin|gryphon|pegasus|unicorn|alicorn|hippogriff|manticore|chimera|cerberus|kraken|leviathan|behemoth|bahamut|golem|elemental|sprite|wisp|spirit|ghost|phantom|specter|wraith|banshee|lich|skeleton|zombie|ghoul|mummy|vampire|werewolf|goblin|orc|troll|ogre|giant|titan|cyclops|gnome|dwarf|halfling|hobbit|elf|dark elf|drow|fairy|pixie|nymph|dryad|sylph|undine|salamander|succubus|incubus|imp|devil|demon|fiend|angel|seraph|cherub|valkyrie|slime|mimic|beholder|tentacle|eldritch|lovecraft|cthulhu|alien|mutant|cyborg|android|robot|automaton|homunculus|mascot|monster|mythical|legendary|kaiju|godzilla|youkai|yokai|kami|shisa|kappa|kirin|qilin|basilisk|cockatrice|roc|thunderbird|fenrir|yeti|bigfoot|nessie|pikachu|eevee|charizard|mewtwo|bulbasaur|squirtle|gengar|lucario|gardevoir|snorlax|meowth|psyduck|jigglypuff|ditto|kirby|yoshi)\b",
        r"(宝可梦|口袋妖怪|数码宝贝|龙|飞龙|凤凰|狮鹫|独角兽|飞马|奇美拉|地狱犬|海妖|傀儡|元素|精灵|幽灵|鬼|亡灵|骷髅|僵尸|木乃伊|吸血鬼|狼人|哥布林|兽人|巨魔|巨人|矮人|魅魔|小恶魔|恶魔|天使|史莱姆|宝箱怪|触手|克苏鲁|外星|怪物|神兽|怪兽|妖怪|河童|麒麟|幻想|神话|幻兽|吉祥物)",
    )),
    ("水生生物与昆虫", match_pair(
        r"\b(fish|goldfish|koi|salmon|tuna|trout|carp|catfish|eel|angelfish|clownfish|pufferfish|shark|hammerhead|ray|manta|stingray|whale|orca|dolphin|porpoise|seal|sea lion|walrus|manatee|dugong|narwhal|beluga|octopus|squid|cuttlefish|nautilus|jellyfish|medusa|anemone|coral|sponge|starfish|sea star|urchin|sea cucumber|crab|lobster|shrimp|prawn|crayfish|krill|barnacle|clam|oyster|mussel|scallop|snail|slug|conch|shell|seashell|turtle|sea turtle|tortoise|frog|toad|tadpole|salamander|newt|axolotl|crocodile|alligator|caiman|gharial|snake|serpent|python|cobra|viper|boa|anaconda|rattlesnake|lizard|gecko|iguana|chameleon|monitor|komodo|skink|insect|bug|beetle|ladybug|firefly|glowworm|butterfly|moth|caterpillar|chrysalis|cocoon|pupa|bee|honeybee|bumblebee|wasp|hornet|yellowjacket|ant|termite|fly|housefly|mosquito|gnat|dragonfly|damselfly|mantis|cricket|grasshopper|locust|katydid|cicada|cockroach|roach|stick insect|flea|louse|tick|mite|spider|tarantula|scorpion|centipede|millipede|worm|earthworm|leech|maggot|grub|larva|aquatic|marine|crustacean|mollusk|amphibian|reptile|arthropod)\b",
        r"(鱼|金鱼|锦鲤|鲤鱼|鲨鱼|鳐|鲸|海豚|海豹|海狮|海象|章鱼|乌贼|鱿鱼|水母|海葵|珊瑚|海星|海胆|海参|蟹|螃蟹|龙虾|虾|贝|蜗牛|蛞蝓|海螺|龟|乌龟|青蛙|蟾蜍|蝌蚪|蝾螈|六角恐龙|鳄鱼|蛇|蜥蜴|变色龙|壁虎|虫|甲虫|瓢虫|萤火虫|蝴蝶|蛾|毛毛虫|蜜蜂|黄蜂|马蜂|蚂蚁|苍蝇|蚊子|蜻蜓|螳螂|蟋蟀|蝗虫|蚂蚱|蝉|蟑螂|蜘蛛|蝎子|蜈蚣|蚯蚓|水蛭|幼虫|水生|两栖|爬行|节肢|昆虫)",
    )),
    ("鸟类与飞行生物", match_pair(
        r"\b(bird|birds|avian|eagle|hawk|falcon|kestrel|osprey|kite|buzzard|harrier|vulture|condor|owl|barn owl|crow|raven|magpie|jay|rook|jackdaw|sparrow|finch|canary|robin|bluebird|cardinal|wren|thrush|starling|lark|swallow|martin|swift|kingfisher|woodpecker|toucan|hornbill|parrot|macaw|cockatoo|budgie|parakeet|cockatiel|lovebird|pigeon|dove|cuckoo|hummingbird|peacock|peafowl|pheasant|grouse|quail|partridge|turkey|chicken|rooster|hen|chick|duck|mallard|duckling|goose|gander|gosling|swan|cygnet|pelican|stork|heron|egret|crane|ibis|spoonbill|flamingo|penguin|puffin|albatross|gull|seagull|tern|sandpiper|plover|snipe|ostrich|emu|cassowary|rhea|kiwi|dodo|bat|feathered|beak|talon|nest|waterfowl|raptor|seabird|poultry)\b",
        r"(鸟|鹰|隼|雕|秃鹫|猫头鹰|乌鸦|渡鸦|喜鹊|麻雀|金丝雀|知更鸟|燕子|翠鸟|啄木鸟|巨嘴鸟|鹦鹉|鸽子|斑鸠|杜鹃|蜂鸟|孔雀|野鸡|鹌鹑|火鸡|鸡|公鸡|母鸡|小鸡|鸭|鹅|天鹅|鹈鹕|鹳|鹭|鹤|朱鹭|火烈鸟|企鹅|海鸥|信天翁|鸵鸟|鸸鹋|几维鸟|渡渡鸟|蝙蝠|飞禽|家禽|猛禽|羽毛|喙|鸟巢|禽)",
    )),
    ("猫狗与陆生动物", lambda t, z: True),
]

RULES_PROPS: list[tuple[str, Callable[[str, str], bool]]] = [
    ("冷兵器与热武器", match_pair(
        r"\b(weapon|sword|katana|blade|saber|sabre|rapier|scimitar|claymore|greatsword|broadsword|longsword|shortsword|dagger|knife|kunai|shuriken|dirk|stiletto|bayonet|axe|battleaxe|hatchet|tomahawk|halberd|spear|lance|pike|polearm|glaive|naginata|trident|scythe|sickle|hammer|warhammer|mace|flail|morningstar|club|baseball bat|staff|rod|wand|scepter|whip|bow|longbow|crossbow|arrow|quiver|boomerang|chakram|slingshot|gun|firearm|pistol|revolver|handgun|rifle|assault rifle|sniper|shotgun|smg|submachine|machine gun|minigun|gatling|cannon|artillery|mortar|bazooka|rocket|launcher|grenade|bomb|mine|dynamite|c4|explosive|missile|torpedo|nuke|bullet|ammo|ammunition|magazine|cartridge|holster|scabbard|sheath|shield|buckler|lightsaber|laser|blaster|plasma|railgun|turret|weaponry)\b",
        r"(武器|剑|刀|太刀|武士刀|大剑|巨剑|短剑|匕首|苦无|手里剑|斧|战斧|戟|长矛|枪矛|长柄|薙刀|三叉戟|镰刀|锤|战锤|狼牙棒|权杖|法杖|魔杖|鞭|弓|弩|箭|箭袋|回旋镖|枪|手枪|左轮|步枪|狙击枪|霰弹枪|冲锋枪|机枪|加特林|大炮|火炮|火箭筒|手雷|炸弹|地雷|导弹|鱼雷|子弹|弹药|弹匣|盾|盾牌|光剑|激光|炮|兵器)",
    )),
    ("食物与饮品", match_pair(
        r"\b(food|meal|dish|snack|dessert|sweet|candy|chocolate|cake|cupcake|cheesecake|shortcake|pie|tart|pastry|croissant|muffin|donut|doughnut|cookie|biscuit|cracker|brownie|macaron|waffle|pancake|crepe|toast|bread|bun|bagel|baguette|sandwich|burger|hamburger|hotdog|pizza|pasta|spaghetti|noodle|ramen|udon|soba|pho|curry|rice|onigiri|rice ball|sushi|sashimi|maki|nigiri|tempura|bento|dumpling|gyoza|baozi|dim sum|soup|stew|salad|steak|meat|beef|pork|chicken|bacon|sausage|ham|egg|fried egg|omelette|cheese|butter|yogurt|ice cream|gelato|sorbet|pudding|jelly|custard|parfait|sundae|popsicle|shaved ice|kakigori|dango|mochi|taiyaki|dorayaki|pocky|marshmallow|popcorn|chips|fries|french fries|pretzel|nut|peanut|almond|fruit|apple|banana|orange|lemon|lime|strawberry|blueberry|raspberry|blackberry|cherry|peach|plum|pear|grape|watermelon|melon|pineapple|mango|kiwi|coconut|avocado|fig|pomegranate|lychee|vegetable|carrot|potato|tomato|onion|garlic|pepper|chili|corn|broccoli|cabbage|lettuce|cucumber|pumpkin|eggplant|mushroom|bean|pea|drink|beverage|juice|milk|milkshake|smoothie|tea|green tea|matcha|black tea|boba|bubble tea|coffee|espresso|latte|cappuccino|cocoa|hot chocolate|soda|cola|lemonade|beer|ale|wine|champagne|sake|whiskey|vodka|rum|gin|tequila|cocktail|martini|alcohol|booze|bottle|can|cup|mug|glass|goblet|wineglass|teacup|teapot|kettle|straw|spoon|fork|chopsticks|plate|bowl|tray|pot|pan|utensil|cutlery|tableware|picnic|feast|banquet|cooking|baking|slice)\b",
        r"(食物|食品|餐|零食|甜点|糖|巧克力|蛋糕|派|挞|面包|吐司|牛角包|甜甜圈|饼干|马卡龙|华夫饼|松饼|可丽饼|三明治|汉堡|热狗|披萨|意面|面条|拉面|乌冬|咖喱|米饭|饭团|寿司|刺身|天妇罗|便当|饺子|包子|汤|沙拉|牛排|肉|牛肉|猪肉|鸡肉|培根|香肠|火腿|蛋|煎蛋|奶酪|芝士|黄油|酸奶|冰淇淋|冰激凌|布丁|果冻|圣代|雪糕|刨冰|团子|麻薯|鲷鱼烧|铜锣烧|百奇|爆米花|薯片|薯条|水果|苹果|香蕉|橙子|柠檬|草莓|蓝莓|樱桃|桃|梨|葡萄|西瓜|菠萝|芒果|椰子|蔬菜|萝卜|土豆|番茄|洋葱|辣椒|玉米|南瓜|饮料|饮品|果汁|牛奶|奶昔|茶|抹茶|奶茶|咖啡|拿铁|可可|汽水|可乐|啤酒|红酒|香槟|清酒|威士忌|伏特加|鸡尾酒|酒|杯|茶壶|吸管|勺|叉|筷|盘|碗|餐盘|锅|餐具|食)",
    )),
    ("家具与寝具", match_pair(
        r"\b(furniture|bed|bunk bed|crib|cradle|cot|hammock|mattress|pillow|cushion|bolster|blanket|duvet|quilt|comforter|sheet|bed sheet|bedspread|futon|kotatsu|tatami|carpet|rug|mat|sofa|couch|loveseat|armchair|chair|stool|bench|throne|recliner|beanbag|rocking chair|office chair|wheelchair|desk|table|dining table|coffee table|nightstand|end table|counter|bookshelf|bookcase|rack|cabinet|cupboard|wardrobe|closet|dresser|bureau|drawer|locker|safe|mirror|vanity|lamp|floor lamp|table lamp|desk lamp|chandelier|sconce|lantern|candle|candlestick|candelabra|clock|wall clock|alarm clock|curtain|drape|blind|shutter|paravent|room divider|bathtub|tub|sink|toilet|urinal|faucet|shower|stove|oven|fridge|refrigerator|freezer|microwave|toaster|blender|dishwasher|washing machine|dryer|vacuum|heater|air conditioner|television|fireplace|hearth|chimney|trash|bin|basket|hamper|bucket|vase|planter|pedestal|podium|cage|crate|box|chest|trunk|coffin)\b",
        r"(家具|床|床单|被子|被褥|枕头|抱枕|靠垫|毯子|被炉|地毯|沙发|椅|椅子|凳|长椅|王座|轮椅|桌|桌子|书桌|餐桌|茶几|床头柜|吧台|书架|架子|柜子|衣柜|抽屉|储物柜|保险箱|镜子|梳妆台|灯|台灯|吊灯|落地灯|蜡烛|烛台|钟|闹钟|表|窗帘|百叶窗|屏风|浴缸|洗手池|马桶|水龙头|炉灶|烤箱|冰箱|微波炉|洗衣机|吸尘器|空调|电视|壁炉|垃圾桶|桶|箱子|宝箱|棺材|寝具)",
    )),
    ("电子设备与书籍文具", match_pair(
        r"\b(phone|smartphone|cellphone|iphone|android|tablet|ipad|laptop|notebook|computer|pc|desktop|monitor|screen|display|keyboard|mouse|mousepad|webcam|printer|scanner|router|modem|usb|flash drive|hard drive|ssd|cpu|gpu|motherboard|ram|chip|circuit|wire|cable|cord|charger|plug|socket|outlet|battery|power bank|headphones|earphones|earbuds|headset|speaker|microphone|radio|cassette|cd|dvd|blu-ray|vinyl|record|turntable|walkman|mp3|ipod|camera|dslr|lens|tripod|film|projector|remote|controller|gamepad|joystick|console|switch|playstation|xbox|arcade|vr|drone|gadget|device|machine|apparatus|meter|gauge|radar|sonar|calculator|watch|stopwatch|timer|flashlight|torch|lighter|book|books|novel|manga|comic|magazine|newspaper|journal|diary|notepad|sketchbook|ledger|binder|folder|file|document|paper|letter|envelope|postcard|card|greeting card|business card|passport|ticket|receipt|bill|money|cash|banknote|coin|credit card|wallet|scroll|parchment|blueprint|map|atlas|globe|chart|graph|diagram|poster|flyer|brochure|menu|calendar|sticker|stamp|pen|pencil|crayon|marker|highlighter|chalk|stylus|quill|ink|eraser|sharpener|ruler|protractor|compass|scissors|cutter|stapler|tape|glue|paperclip|binder clip|pushpin|thumbtack|chalkboard|blackboard|whiteboard|easel|palette|memo|sticky note)\b",
        r"(手机|平板|电脑|笔记本|显示器|屏幕|键盘|鼠标|打印机|U盘|硬盘|电路|电线|电缆|充电器|插座|电池|充电宝|耳机|音箱|麦克风|收音机|磁带|唱片|光盘|相机|摄影|镜头|三脚架|投影仪|遥控器|手柄|游戏机|无人机|设备|仪器|计算器|手电筒|打火机|书|小说|杂志|报纸|日记|笔记本|本子|文件|纸|信|信封|明信片|卡片|护照|票|钱|钞票|硬币|银行卡|卷轴|地图|地球仪|海报|传单|菜单|日历|邮票|笔|铅笔|钢笔|蜡笔|马克笔|画笔|粉笔|墨水|橡皮|尺|圆规|剪刀|美工刀|订书机|胶带|胶水|回形针|图钉|黑板|白板|画架|调色板|便签|文具|电子)",
    )),
    ("乐器玩具与文体用品", match_pair(
        r"\b(instrument|guitar|electric guitar|acoustic|bass|ukulele|violin|viola|cello|double bass|harp|banjo|mandolin|lute|shamisen|koto|pipa|erhu|piano|organ|accordion|synthesizer|keytar|drum|drums|snare|cymbal|tambourine|xylophone|marimba|gong|chime|flute|recorder|piccolo|clarinet|oboe|bassoon|saxophone|sax|trumpet|cornet|trombone|tuba|french horn|bugle|harmonica|ocarina|bagpipe|panpipe|whistle|baton|mic|amp|amplifier|music stand|sheet music|score|toy|toys|doll|action figure|figure|plush|plushie|stuffed|teddy|puppet|marionette|lego|blocks|puzzle|jigsaw|rubik|board game|chess|checkers|shogi|mahjong|playing cards|tarot|dice|domino|yo-yo|spinning top|kite|balloon|pinwheel|frisbee|water gun|ball|balls|soccer|football|basketball|volleyball|baseball|softball|tennis|badminton|shuttlecock|ping pong|table tennis|golf|bowling|billiard|rugby|hockey|puck|cricket|lacrosse|racket|racquet|paddle|hula|jump rope|dumbbell|barbell|kettlebell|treadmill|yoga mat|skateboard|scooter|sled|ski|snowboard|surfboard|swim ring|snorkel|fishing rod|lure|tent|sleeping bag|binoculars|telescope|trophy|award|pom-pom|megaphone)\b",
        r"(乐器|吉他|贝斯|尤克里里|小提琴|中提琴|大提琴|竖琴|三味线|古筝|琵琶|二胡|钢琴|风琴|手风琴|合成器|鼓|镲|铃鼓|木琴|锣|长笛|竖笛|单簧管|萨克斯|小号|长号|大号|圆号|口琴|陶笛|风笛|哨子|指挥棒|乐谱|玩具|玩偶|娃娃|人偶|手办|毛绒|泰迪熊|木偶|积木|拼图|魔方|棋|象棋|国际象棋|将棋|围棋|麻将|扑克|塔罗|骰子|多米诺|悠悠球|陀螺|风筝|气球|风车|飞盘|水枪|球|足球|篮球|排球|棒球|网球|羽毛球|乒乓球|高尔夫|保龄球|台球|冰球|球拍|球棒|呼啦圈|跳绳|哑铃|杠铃|瑜伽垫|滑板|滑冰|滑雪|冲浪板|泳圈|救生圈|鱼竿|望远镜|奖杯|奖牌|喇叭|文体)",
    )),
    ("交通工具与机械", match_pair(
        r"\b(vehicle|car|cars|auto|automobile|sedan|coupe|convertible|suv|van|minivan|truck|pickup|lorry|bus|coach|taxi|cab|limo|limousine|ambulance|fire truck|police car|jeep|humvee|buggy|kart|go-kart|race car|sports car|muscle car|vintage car|rv|camper|caravan|trailer|tractor|bulldozer|excavator|crane|forklift|dump truck|tank|armored|apc|ifv|half-track|motorcycle|motorbike|scooter|moped|vespa|chopper|dirt bike|bicycle|bike|trike|tricycle|unicycle|segway|rickshaw|carriage|wagon|cart|chariot|sleigh|train|locomotive|subway|metro|tram|streetcar|trolley|monorail|railcar|boxcar|railroad|ship|boat|vessel|yacht|sailboat|sailing|canoe|kayak|rowboat|raft|ferry|liner|cruise|destroyer|cruiser|battleship|carrier|aircraft carrier|submarine|frigate|corvette|gunboat|hovercraft|jet ski|speedboat|dinghy|gondola|pirate ship|airplane|plane|aircraft|jet|fighter|bomber|biplane|glider|helicopter|blimp|airship|zeppelin|hot air balloon|uav|spaceship|spacecraft|shuttle|satellite|probe|rover|ufo|mecha|mech|giant robot|engine|motor|gear|gears|cog|wheel|tire|tyre|propeller|rotor|turbine|boiler|pipe|valve|piston|pulley|lever|crank|wrench|screwdriver|drill|saw|pliers|nail|screw|bolt|nut|anvil|forge|welder|machinery|mechanism|conveyor|beacon|antenna|toyota|honda|nissan|mazda|subaru|ford|bmw|mercedes|audi|porsche|ferrari|lamborghini)\b",
        r"(汽车|车|轿车|跑车|货车|卡车|巴士|公交|出租车|救护车|消防车|警车|吉普|房车|拖拉机|推土机|挖掘机|起重机|吊车|叉车|坦克|装甲车|摩托|踏板车|自行车|单车|三轮车|独轮车|人力车|马车|推车|雪橇|火车|机车|地铁|电车|船|帆船|游艇|皮划艇|独木舟|木筏|渡轮|驱逐舰|巡洋舰|战列舰|航母|潜艇|快艇|气垫船|飞机|客机|战斗机|轰炸机|直升机|滑翔机|飞艇|热气球|火箭|飞船|航天器|卫星|UFO|机甲|引擎|发动机|齿轮|车轮|轮胎|螺旋桨|管道|阀门|扳手|螺丝刀|电钻|锯|钳子|钉子|螺丝|螺母|铁砧|机械|工具|交通)",
    )),
    ("日用器物与其他道具", lambda t, z: True),
]

RULES_TEXT: list[tuple[str, Callable[[str, str], bool]]] = [
    ("颜文字与表情符号", match_pair(
        r"(\^_\^|\^\s*\^|\^\^\^|>_<|>=<|t_t|t\.t|o_o|o\.o|0_0|x_x|u_u|w_w|;\)|:\)|:\(|:d|:p|:o|:3|:\/|:\\|xd|owo|uwu|@@|\.\.\.|!+|\?+|♪|♫|♥|♡|★|☆|✦|✧|※|×|÷|\+|=|~|💢|💦|💤|❗|❓|✨)",
        r"(颜文字|闭眼笑|问号|感叹号|省略号|吓一跳|表情符号|符号表情|>_<|流汗符号|青筋|音符|爱心符号)",
    )),
    ("漫画气泡与拟声词", match_pair(
        r"\b(speech bubble|thought bubble|word bubble|balloon|sfx|sound effect|sound effects|onomatopoeia|caption|subtitle|subtitles|dialogue|monologue|narration|text|english text|japanese text|chinese text|korean text|kanji|hiragana|katakana|kana|romaji|cyrillic|arabic|korean|hangul|latin|alphabet|letter|letters|word|words|sentence|number|numbers|numeral|roman numeral|quote|lyric|lyrics|title|heading|label|sign|signpost|news|ticker|scream|whisper|shout|gasp|moan|groan|sigh)\b",
        r"(气泡|对话框|独白|旁白|拟声词|音效|字幕|文字|英文|日文|中文|韩文|假名|汉字|罗马音|数字|字母|标题|标语|台词|对话|歌词|招牌|告示)",
    )),
    ("心形星形与几何图案", match_pair(
        r"\b(heart|hearts|star|stars|sparkle|sparkles|diamond|diamonds|spade|spades|club|clubs|circle|circles|oval|ellipse|square|squares|rectangle|triangle|triangles|pentagon|hexagon|octagon|polygon|crescent|moon|sun|spiral|swirl|stripe|stripes|grid|check|checker|checkered|polka|dot|dots|arrow|arrows|cross|plus|minus|ring|rings|hoop|arc|line|lines|curve|zigzag|chevron|swastika|pentagram|hexagram|trigram|yin yang|infinity|mitsudomoe|tomoe|fleur|ankh|rune|glyph|sigil|seal|crest|emblem|symbol|pattern|motif|shape|geometric|floral|mandala|kaleidoscope|halo|aura)\b",
        r"(心形|爱心|星型|星形|星星|闪亮|菱形|黑桃|梅花|方块|圆|椭圆|正方形|长方形|三角|五角星|六芒星|新月|螺旋|漩涡|条纹|网格|格子|圆点|箭头|十字|环|线|波纹|巴纹|太极|无穷|符文|纹章|图腾|几何|形状|图案|符号)",
    )),
    ("署名水印与来源文字", match_pair(
        r"\b(artist name|signature|signed|watermark|username|twitter|pixiv|patreon|fanbox|skeb|ko-fi|tumblr|deviantart|instagram|youtube|twitch|bilibili|weibo|discord|reddit|url|website|link|email|copyright|character name|copyright name|series name|company name|brand|logo|trademark|dated|date|year|month|day|timestamp|credit|credits|source|commission|request|gift|collaboration|collab|cover|sample|preview|draft|wip|web address|handle|account|self-upload|bad id|bad link|bad source|translated|translation)\b",
        r"(署名|签名|水印|用户名|账号|链接|网址|版权|作品名|角色名|画师|品牌|商标|日期|时间|年份|来源|约稿|样本|预览|翻译|社媒|推特|pixiv|bilibili)",
    )),
    ("梗图界面与杂项符号", lambda t, z: True),
]

RULES_BODY: list[tuple[str, Callable[[str, str], bool]]] = [
    ("角色 Cosplay", match_pair(r"\bcosplay\b", r"(cosplay|角色扮演|扮演)")),
    ("非人角翼尾与奇幻特征", match_pair(
        r"\b(wings?|wing|tail|tails|horn|horns|antler|antlers|halo|halos|fang|fangs|claw|claws|talon|talons|scale|scales|fin|fins|gill|gills|tentacle|tentacles|slime|goo|elemental|fire hair|flame|crystal|robot|cyborg|android|mecha|mechanical|prosthetic|bionic|cybernetic|doll joint|ball-jointed|puppet|monster|demon|devil|angel|fairy|elf|dwarf|orc|goblin|vampire|zombie|mummy|ghost|spirit|mermaid|centaur|harpy|lamia|arachne|furry|anthro|feral|animal ears|cat ears|fox ears|wolf ears|dog ears|rabbit ears|horse ears|cow ears|bear ears|bat ears|pointed ears|pointy ears|long ears|floppy ears|feathered|fur|pelage|whiskers|snout|muzzle|beak|hoof|hooves|paw|paws|pads|extra arms|extra legs|extra eyes|multiple tails|multiple wings|third eye)\b",
        r"(角|鹿角|翼|翅膀|羽翼|尾|尾巴|光环|尖耳|精灵耳|兽耳|兽尾|爪|利爪|鳞片|鳍|鳃|触手|机械|义肢|人偶关节|球形关节|多臂|多腿|多尾|第三只眼|恶魔|天使|妖精|龙|兽|毛发|绒毛|胡须|蹄|肉球|奇幻)",
    )),
    ("胸部与上身特征", match_pair(
        r"\b(breasts?|boobs?|bust|chest|cleavage|sideboob|underboob|tit|tits|nipple|nipples|areola|areolae|pec|pecs|pectoral|hanging|bouncing|jiggle|sagging|perky|flat chest|small breasts|medium breasts|large breasts|huge breasts|gigantic|massive|hyper|oppai|paizuri|lactation|mammary|bare shoulders|collarbone|clavicle|neck|nape|throat|adam's apple|shoulder|shoulders|armpit|armpits|underarm|back|spine|shoulder blade|rib|ribs|ribcage|torso|upper body|midriff|belly|stomach|abs|six-pack|core|oblique|navel|belly button|waist|narrow waist|wide chest|broad shoulders)\b",
        r"(胸|乳|大乳|巨乳|爆乳|贫乳|平胸|中乳|小乳|乳沟|侧乳|下乳|乳头|乳晕|胸肌|锁骨|肩|露肩|腋|腋窝|背|脊背|肩胛|肋骨|腰|细腰|腹|腹肌|肚脐|小腹|腹部|上身|脖子|后颈|颈|喉)",
    )),
    ("腰臀与腿足特征", match_pair(
        r"\b(ass|butt|buttocks|booty|glute|hip|hips|pelvis|groin|crotch|thigh|thighs|thick thighs|thunder thighs|thigh gap|leg|legs|long legs|short legs|calf|calves|shin|knee|knees|ankle|ankles|foot|feet|sole|soles|heel|heels|arch|toe|toes|asshole|anus|pussy|cameltoe|butt crack|underbutt|side hip|hip bone|love handles|lower body|wide hips|narrow hips|curvy|hourglass|pear-shaped|voluptuous|plump|bare legs|barefoot|naked feet|shapely|muscular legs|slender legs|zettai)\b",
        r"(臀|屁股|翘臀|胯|骨盆|腰臀|大腿|肉腿|腿缝|腿|长腿|小腿|膝|脚踝|脚|足|脚底|脚趾|脚背|足弓|足部|下身|曲线|沙漏|丰满|梨形|赤脚|光脚)",
    )),
    ("体型身高与年龄气质", match_pair(
        r"\b(tall|short|petite|tiny|giant|giantess|slim|slender|skinny|thin|lean|lanky|skeletal|gaunt|emaciated|underweight|athletic|fit|toned|muscular|muscle|buff|ripped|shredded|bodybuilder|brawny|burly|stocky|chubby|plump|curvy|thick|thicc|heavyset|fat|obese|bbw|overweight|rotund|stout|pregnant|pregnancy|old|elderly|aged|wrinkled|young|youthful|teen|adolescent|child|kid|loli|shota|toddler|baby|infant|mature|milf|adult|middle-aged|build|physique|proportion|figure|androgynous|feminine|masculine|bishi|bishounen|bishoujo|tomboy|femboy|otoko|crossdress|bara|moe|cute|pretty|beautiful|handsome|ugly|creepy|elegant|regal|wild|boyish|girlish|stature|height|weight)\b",
        r"(高|矮|娇小|纤细|苗条|瘦|骨感|健美|肌肉|壮|丰满|肉感|微胖|胖|孕妇|怀孕|年长|老年|年轻|少女|少年|儿童|萝莉|正太|熟女|成年|中年|体型|身材|身高|比例|气质|中性|男性化|女性化|帅气|可爱|优雅|体格)",
    )),
    ("肤色皮肤与身体印记", match_pair(
        r"\b(skin|skin tone|pale|fair|white skin|dark skin|dark-skinned|tan|tanned|tanline|tanlines|sunburn|bronze|olive|ebony|brown skin|blue skin|green skin|red skin|purple skin|pink skin|grey skin|gray skin|black skin|yellow skin|albino|vitiligo|colored skin|translucent skin|smooth|soft|glossy|oily|shiny|sweaty|wet|damp|freckle|freckles|mole|moles|beauty mark|birthmark|scar|scars|wound|cut|bruise|scrape|scratch|burn|rash|blister|acne|pimple|wrinkle|crease|vein|veins|artery|stretch mark|cellulite|skindentation|indentation|tan line|tattoo|tattoos|henna|body paint|marking|markings|brand|branded|barcode|stitched|stitch|stitches|bandaid|bandage|plaster|cast|sutures|dirt|mud|ash|soot|blood|gore|injury|bleeding)\b",
        r"(肤|皮肤|白皙|苍白|黑皮|深色皮肤|小麦色|晒黑|晒痕|日晒|青色皮肤|蓝色皮肤|红色皮肤|紫色皮肤|灰色皮肤|白化|雀斑|痣|泪痣|胎记|疤|伤疤|伤痕|伤口|淤青|划痕|烧伤|皱纹|青筋|血管|勒痕|纹身|印记|烙印|条形码|缝合|创可贴|绷带|污垢|泥|血|出血|光泽皮肤|油光|湿润皮肤)",
    )),
    ("手部耳部与面部轮廓", match_pair(
        r"\b(hand|hands|finger|fingers|fingernail|fingernails|nail|nails|thumb|palm|knuckle|wrist|arm|arms|forearm|elbow|bicep|tricep|ear|ears|earlobe|nose|nostril|chin|jaw|jawline|cheek|cheeks|cheekbone|forehead|temple|head|skull|face|facial|brow|lip|lips|mouth|teeth|tongue|throat|neck|eyelid|eyelash|eyebrow|joint|bone|bones|collarbone|spine|silhouette|profile|contour|anatomy|limb|limbs|appendage|beard|mustache|goatee|stubble|facial hair)\b",
        r"(手|手指|指甲|手掌|手腕|手臂|前臂|肘|二头肌|耳|耳朵|鼻|下巴|下颌|脸颊|额头|太阳穴|头|颅骨|脸|面部|轮廓|解剖|骨|肢体|胡子|胡须)",
    )),
]

# Tightened adult rules: NO bare "head", "shaft", "butt", "collar", "rope", "wet", "blood", "sweat", "saliva", "teacher", "sister", etc.
RULES_ADULT_SAFE: list[tuple[str, Callable[[str, str], bool]]] = [
    ("打码与审查", match_pair(
        r"\b(censor|censored|censorship|uncensored|mosaic censoring|bar censor|heart censor|light censor|steam censor|convenient censor(?:ing)?|novelty censor|tentacle censor|pixelated censoring|redaction|black bar|white bar|covering sticker|sticker censor|out-of-frame censor(?:ing)?|blanket censor|hair censor|flower censor|smoke censor|decensored|blur censor)\b",
        r"(打码|马赛克|审查|无码|未审查|圣光|暗牧|条形打码|心形打码|去码|遮挡贴纸)",
    )),
    ("亲密行为与体位", match_pair(
        r"\b(sex|sexual|intercourse|penetration|penetrating|vaginal|anal|oral sex|fellatio|irrumatio|cunnilingus|anilingus|rimjob|blowjob|deepthroat|handjob|footjob|titfuck|paizuri|thighjob|buttjob|grinding|frottage|tribadism|fingering|fisting|masturbat(?:e|ing|ion)|jerk off|dry hump|cowgirl position|reverse cowgirl|missionary|doggystyle|doggy style|standing sex|spooning|sixty-nine|mating press|piledriver|suspended congress|full nelson|prone bone|spitroast|double penetration|gangbang|group sex|threesome|foursome|orgy|rape|molest|grope|groping|fondl(?:e|ing)|french kiss|tongue kiss|making out|foreplay|after sex|impregnat(?:e|ion)|breeding|creampie|facial cumshot|bukkake|cumshot|gokkun|swallow cum|cum in|cum on|cum bath|cumdrip|ejaculat(?:e|ion)|orgasm|ahegao|torogao|fucked silly|squirt(?:ing)?|object insertion|dildo|vibrator|sex toy|butt plug|hitachi|fleshlight|onahole|tentacle sex|bondage|bdsm|shibari|kinbaku|tied up|ball gag|spank(?:ing)?|femdom|maledom|pet play|breast sucking|nipple lick|nipple tweak|grabbing breasts|breast grab|squeezing breasts|teamwork \(sexual\)|having sex|penis in|dick in|cock in|peeping|voyeur|exhibitionism|bestiality|zoophilia|incest|hentai|porn|erotic|lewd|smut|sexual abuse)\b",
        r"(性交|做爱|插入|阴道|肛交|口交|深喉|手交|足交|乳交|腿交|素股|指交|自慰|手淫|女上位|骑乘|正常位|后入|侧入|传教士|群交|3P|轮奸|强奸|猥亵|袭胸|揉胸|爱抚|舌吻|前戏|射精|内射|颜射|口爆|吞精|高潮|潮吹|失禁|假阳具|跳蛋|振动棒|肛塞|情趣用品|触手奸|束缚|捆绑|SM|调教|打屁股|母乳喷|吸奶|偷窥|露出|户外性|性行为|性虐待|体位|色情|情色|工口)",
    )),
    ("私密部位与体液", match_pair(
        r"\b(penis|dick|cock|phallus|penis shaft|glans|foreskin|testicle|testicles|ballsack|scrotum|erection|flaccid|bulge|pussy|vagina|vulva|labia|clitoris|clit|cunt|cameltoe|pubic hair|pubic|pubes|anus|asshole|butthole|rectum|perineum|cum|semen|sperm|jizz|precum|pre-cum|smegma|pussy juice|love juice|femcum|squirt|vaginal fluid|lubricant|urine|piss|scat|lactation|breast milk|condom|used condom|nipple|nipples|areola|areolae|genital|genitalia|crotchless|open-crotch)\b",
        r"(阴茎|肉棒|龟头|包皮|睾丸|蛋蛋|勃起|鸡巴|阳具|阴部|阴道|外阴|阴唇|阴蒂|小穴|私处|阴毛|肛门|后庭|屁眼|精液|精子|爱液|淫水|潮吹液|先走液|尿液|排泄|乳汁|母乳|避孕套|安全套|分泌物|生殖器|露点|乳头|乳晕|骆驼趾)",
    )),
    ("裸露与衣着状态", match_pair(
        r"\b(nude|naked|completely nude|fully nude|unclothed|undressed|topless|bottomless|no bra|no panties|no underwear|commando|pantyless|braless|naked apron|naked shirt|naked towel|naked ribbon|naked coat|naked jacket|naked cape|naked socks|naked boots|naked scarf|naked hat|naked collar|naked bow|naked tie|breasts out|one breast out|boobs out|nipple slip|areola slip|wardrobe malfunction|pantyshot|upskirt|downblouse|crotch shot|ass focus|covered nipples|covered pussy|implied nude|partially undressed|nudity|stripper|skinny dipping|bare ass|bare breasts|bare butt|naked feet)\b",
        r"(全裸|赤裸|半裸|裸的|上空|真空|无内裤|无内衣|裸体|裸围裙|裸衬衫|裸浴巾|裸丝带|走光|露胸|露乳|露点|露臀|露内裤|胖次走光|衣衫不整|爆衣|隔衣显露乳头)",
    )),
    ("关系与成人题材", match_pair(
        r"\b(hetero|yuri|yaoi|bara|futa|futanari|hermaphrodite|intersex|cuntboy|dickgirl|shemale|genderswap|genderbend|incest|twincest|ntr|netorare|netori|cheating|cuckold|harem|reverse harem|impregnation|breeding|toddlercon|mind break|hypnosis|mind control|aphrodisiac|somnophilia|time stop|blackmail|prostitut(?:e|ion)|brothel|fetish|kink|nsfw|r18|r-18|18\+|ecchi|h-game)\b",
        r"(异性恋|百合|耽美|扶他|双性|性转|女体化|男体化|乱伦|牛头人|NTR|出轨|后宫|妊娠|催眠|恶堕|洗脑|催情|昏睡|睡奸|时间停止|援交|色情|限制级|R18|恋物|癖好)",
    )),
]

# Cross-domain rescue rules applied ONLY to entries currently in 其他通用
OTHER_RESCUE_RULES: list[tuple[str, str, Callable[[str, str], bool]]] = [
    ("成人与亲密", "打码与审查", RULES_ADULT_SAFE[0][1]),
    ("成人与亲密", "亲密行为与体位", RULES_ADULT_SAFE[1][1]),
    ("成人与亲密", "私密部位与体液", RULES_ADULT_SAFE[2][1]),
    ("成人与亲密", "裸露与衣着状态", RULES_ADULT_SAFE[3][1]),
    ("成人与亲密", "关系与成人题材", RULES_ADULT_SAFE[4][1]),
    ("造型与特征", "角色 Cosplay", RULES_BODY[0][1]),
    ("造型与特征", "胸部与上身特征", match_pair(r"\b(breasts?|boobs?|cleavage|sideboob|underboob|flat chest|oppai|collarbone|armpits?|navel|midriff|belly|abs)\b", r"(胸|乳|乳沟|侧乳|下乳|锁骨|腋|肚脐|腹肌)")),
    ("造型与特征", "腰臀与腿足特征", match_pair(r"\b(ass|butt|buttocks|thighs?|thick thighs|thigh gap|hips?|wide hips|groin|crotch|soles?|toes?|barefoot|feet|curvy|hourglass)\b", r"(臀|大腿|肉腿|腿缝|胯|脚底|脚趾|赤脚|曲线)")),
    ("造型与特征", "体型身高与年龄气质", match_pair(r"\b(loli|shota|milf|child|kid|teen|adult|elderly|petite|slender|skinny|chubby|plump|muscular|muscle|pregnant|aged down|aged up|tomboy|femboy|otoko no ko|bishoujo|bishounen|androgynous|male|female)\b", r"(萝莉|正太|熟女|孩子|幼儿|幼儿化|矮|娇小|纤细|苗条|肉感|丰满|胖|肌肉|怀孕|女性|男性)")),
    ("造型与特征", "肤色皮肤与身体印记", match_pair(r"\b(dark-skinned|pale skin|tan|tanned|tanlines?|freckles?|mole|scars?|bruise|tattoo|skindentation|skin|albinism|vitiligo|sweat|oily|glossy skin|blood|wound|injury|bandaid|bandage|branded)\b", r"(黑皮肤|晒黑|晒痕|雀斑|痣|疤|伤|淤青|纹身|勒痕|肤色|流汗|血|创可贴|绷带|烙印)")),
    ("造型与特征", "非人角翼尾与奇幻特征", match_pair(r"\b(horns?|wings?|tail|tails|halo|elf|pointy ears|animal ears|cat ears|fox ears|wolf ears|rabbit ears|horse ears|fangs?|claws?|scales?|tentacles?|mermaid|centaur|fairy|angel|demon|vampire|zombie|ghost|robot|cyborg|android|furry|anthro)\b", r"(角|翅膀|尾巴|光环|尖耳|兽耳|猫耳|狐耳|兔耳|虎牙|爪|鳞片|触手|人鱼|精灵|天使|恶魔|吸血鬼|僵尸|幽灵|机器人|半机械|兽人)")),
    ("造型与特征", "手部耳部与面部轮廓", match_pair(r"\b(fingers?|fingernails?|palm|wrist|forearm|elbow|shoulder|neck|chin|forehead|cheek|jaw|skull|beard|mustache|goatee|knee|knees|ankle|ribs?|spine|ears?|nose)\b", r"(手指|指甲|手掌|手腕|前臂|肘|肩膀|脖子|颈|下巴|额头|脸颊|下颌|颅骨|胡子|胡须|膝|脚踝|脊背|耳|鼻)")),
    ("服装与穿搭", "内衣泳装与紧身衣", RULES_CLOTHING[0][1]),
    ("服装与穿搭", "和服汉服与传统服饰", RULES_CLOTHING[1][1]),
    ("服装与穿搭", "制服与职业装", RULES_CLOTHING[2][1]),
    ("服装与穿搭", "盔甲与主题装扮", RULES_CLOTHING[3][1]),
    ("服装与穿搭", "鞋靴", RULES_CLOTHING[4][1]),
    ("服装与穿搭", "袜类与腿部穿搭", RULES_CLOTHING[5][1]),
    ("服装与穿搭", "连衣裙与礼服", RULES_CLOTHING[6][1]),
    ("服装与穿搭", "半身裙", RULES_CLOTHING[7][1]),
    ("服装与穿搭", "裤装与短裤", RULES_CLOTHING[8][1]),
    ("服装与穿搭", "外套大衣与披风", RULES_CLOTHING[9][1]),
    ("服装与穿搭", "上装与衬衫针织", RULES_CLOTHING[10][1]),
    ("服装与穿搭", "衣袖领口剪裁与服装状态", match_pair(r"\b(sleeves?|collar|turtleneck|strapless|off-shoulder|off shoulder|halter|backless|cutout|pleated|ruffled|frills?|lace|see-through|sheer|transparent|torn|ripped|wet clothes|highleg|clothes|outfit|costume|garment|attire|apparel|fashion|wardrobe|hem|cuff)\b", r"(袖|领|无肩带|露肩|露背|镂空|百褶|荷叶边|蕾丝|透视|破损|湿衣|高叉|衣服|服饰|穿搭|装束)")),
    ("配饰与细节", "发饰与头饰", match_pair(r"\b(hair ornament|hair ribbon|hair bow|hairband|headband|hairpin|hairclip|scrunchie|kanzashi|hair flower|headdress|headpiece|headwear)\b", r"(发饰|发箍|发带|发夹|发簪|发圈|发花|头饰)")),
    ("配饰与细节", "帽子头冠与面纱", match_pair(r"\b(hat|cap|beret|beanie|helmet|crown|tiara|diadem|veil|bonnet|hood|fedora|straw hat|witch hat)\b", r"(帽|皇冠|头冠|头盔|面纱|兜帽)")),
    ("配饰与细节", "眼镜眼罩与面具", match_pair(r"\b(glasses|sunglasses|eyewear|goggles|monocle|eyepatch|blindfold|mask)\b", r"(眼镜|墨镜|护目镜|眼罩|面具|口罩)")),
    ("配饰与细节", "耳饰项链与首饰", match_pair(r"\b(earrings?|necklace|choker|pendant|brooch|jewel|jewelry|gem|gemstone|pearl|ring|rings|bracelet|bangle|anklet|piercing|amulet|medal|badge|ornament)\b", r"(耳环|耳钉|项链|项圈|吊坠|胸针|珠宝|宝石|珍珠|戒指|手链|手镯|脚链|穿环|护身符|徽章|饰品)")),
    ("配饰与细节", "领带领结与围巾", match_pair(r"\b(necktie|bowtie|tie|ribbon|bow|scarf|muffler|neckerchief|ascot|tassel|pom pom)\b", r"(领带|领结|丝带|蝴蝶结|围巾|领巾|流苏|毛绒球)")),
    ("配饰与细节", "手套与腕臂饰", match_pair(r"\b(gloves?|mittens?|wrist cuffs?|wristband|armband|armlet|gauntlet|watch|arm warmers)\b", r"(手套|腕袖|护腕|臂章|手表|袖套)")),
    ("配饰与细节", "腰带腿饰与包袋", match_pair(r"\b(belt|sash|obi|backpack|bag|handbag|purse|wallet|pouch|thigh strap|garter|suspenders?|harness|chain|holster|keychain|charm)\b", r"(腰带|背包|书包|包|钱包|腿环|袜带|背带|挂饰|链子|钥匙扣)")),
    ("配饰与细节", "美甲纹身与其他配饰", match_pair(r"\b(nail polish|manicure|makeup|lipstick|eyeshadow|eyeliner|headphones?|earphones?|bell|feather|umbrella|parasol|fan|cane|buttons?|zipper|buckle|pin)\b", r"(指甲油|美甲|口红|妆|耳机|铃铛|羽毛|伞|扇子|纽扣|拉链|别针)")),
    ("发型与眼睛", "发色与染色渐变", RULES_HAIR_EYE[2][1]),
    ("发型与眼睛", "马尾丸子与编发", match_pair(r"\b(ponytail|twintails?|pigtails?|braids?|braided|hair bun|double bun|two side up|one side up|drill|drills|half up|updo|odango)\b", r"(马尾|双马尾|辫|丸子|发髻|扎发|绑发|侧绑)")),
    ("发型与眼睛", "发长与发质", RULES_HAIR_EYE[4][1]),
    ("发型与眼睛", "刘海与发丝细节", match_pair(r"\b(bangs|ahoge|sidelocks|hime cut|hair over|messy hair|floating hair|hairstyle|haircut|hair)\b", r"(刘海|呆毛|鬓发|姬发|发型)")),
    ("发型与眼睛", "瞳色与异色瞳", RULES_HAIR_EYE[0][1]),
    ("发型与眼睛", "眼型与瞳孔细节", match_pair(r"\b(tsurime|tareme|sanpaku|jitome|slit pupils?|star-shaped pupils?|heart-shaped pupils?|eyelashes?|eyebrows?|sclera|empty eyes|glowing eyes|closed eyes|half-closed eyes|wink)\b", r"(吊眼|下垂眼|三白眼|死鱼眼|竖瞳|睫毛|眉毛|巩膜|闭眼|眨眼)")),
    ("表情与五官", "微笑与开心", match_pair(r"\b(smile|smiling|grin|laugh|giggle|happy|cheerful|smug|joy)\b", r"(微笑|大笑|开心|高兴|得意|窃笑)")),
    ("表情与五官", "脸红与害羞", match_pair(r"\b(blush|embarrassed|shy|flustered|sweatdrop|nosebleed)\b", r"(脸红|害羞|尴尬|紧张|流鼻血|汗珠)")),
    ("表情与五官", "哭泣与悲伤", match_pair(r"\b(cry|crying|tears|sad|depressed|gloom|frown|sobbing|weeping)\b", r"(哭|眼泪|悲伤|难过|忧郁|沮丧|皱眉)")),
    ("表情与五官", "生气惊讶与特殊情绪", match_pair(r"\b(angry|anger|furious|glare|scowl|shock|surprised|scared|afraid|fear|panic|confused|yandere|smirk|expression|emotion|mood)\b", r"(生气|愤怒|瞪|震惊|惊讶|害怕|困惑|病娇|表情|情绪)")),
    ("表情与五官", "嘴部牙齿与舌头", match_pair(r"\b(open mouth|closed mouth|parted lips|lips|tongue|fang|teeth|drool|saliva|pout|lick)\b", r"(张嘴|闭嘴|唇|舌|虎牙|牙|口水|唾液|嘟嘴)")),
    ("动作与姿势", "双人与群体互动", RULES_POSE[0][1]),
    ("动作与姿势", "躺卧与趴姿", RULES_POSE[1][1]),
    ("动作与姿势", "坐姿与蹲跪", RULES_POSE[2][1]),
    ("动作与姿势", "手持物品动作", RULES_POSE[3][1]),
    ("动作与姿势", "衣物拉扯与日常动作", RULES_POSE[4][1]),
    ("动作与姿势", "站姿与整体体态", match_pair(r"\b(standing|stand|leaning|bowing|contrapposto|upright|bent over|arched back)\b", r"(站姿|站立|倚靠|鞠躬|弯腰|弓背)")),
    ("动作与姿势", "手臂与手势", match_pair(r"\b(arms? up|hands? up|arms? crossed|on hips?|behind head|behind back|wave|waving|pointing|salute|peace sign|v sign|thumbs up|clapping|gesture|pose)\b", r"(举手|挥手|抱臂|叉腰|比耶|敬礼|指向|手势|姿势)")),
    ("动作与姿势", "头部与视线动作", match_pair(r"\b(head tilt|looking back|looking down|looking up|looking away|looking side|looking at viewer|eye contact|peek|glancing|shaft look)\b", r"(歪头|回头|低头|抬头|视线|看向|仰视)")),
    ("动作与姿势", "腿部与脚部动作", match_pair(r"\b(running|walking|jumping|kicking|stepping|tiptoe|spread legs|legs up|leg lift|crossed legs|squat|kneel|split|dance|dancing)\b", r"(跑|走|跳|踢|踮脚|张开腿|抬腿|跷二郎腿|跳舞)")),
    ("镜头与光影", "景别与人物构图", match_pair(r"\b(full body|upper body|lower body|cowboy shot|close-up|portrait|headshot|wide shot|medium shot|cropped|focus)\b", r"(全身|半身|大腿以上|特写|肖像|大头|远景|中景|裁切)")),
    ("镜头与光影", "视角与镜头方向", match_pair(r"\b(from above|from below|from behind|from side|high angle|low angle|dutch angle|pov|perspective|profile|fisheye|foreshortening|isometric|top-down)\b", r"(俯拍|仰拍|背面|侧面|第一人称|透视|鱼眼|视角|镜头)")),
    ("镜头与光影", "背景样式与虚化", match_pair(r"\b(background|bokeh|depth of field|blurry|blurred|vignette|speed lines|halftone|silhouette|gradient bg)\b", r"(背景|虚化|景深|散景|集中线|剪影)")),
    ("镜头与光影", "光影与色彩氛围", match_pair(r"\b(lighting|backlighting|rim light|spotlight|sunlight|moonlight|neon|shadow|shadows|glow|glowing|lens flare|sunbeam|god rays|chiaroscuro|ambient|refraction)\b", r"(光照|逆光|灯光|阴影|发光|辉光|眩光|光束|光影|折射)")),
    ("镜头与光影", "画幅边框与多视图", match_pair(r"\b(multiple views|reference sheet|character sheet|split screen|letterboxed|pillarboxed|border|inset|collage|turnaround|comic panel)\b", r"(多视图|设定图|参考图|分屏|宽屏|边框|插图框|拼贴|三视图)")),
    ("场景与自然", "室内空间与房间", match_pair(r"\b(indoors|bedroom|bathroom|kitchen|classroom|library|office|hospital|church|temple|shrine|cafe|restaurant|bar|store|shop|hotel|hallway|stairs|room|dungeon|curtains|tatami|window|door|floor|wall|ceiling)\b", r"(室内|卧室|浴室|厨房|教室|图书馆|办公室|医院|教堂|寺庙|神社|咖啡|酒吧|商店|酒店|走廊|楼梯|房间|窗帘|榻榻米|窗|门|地板|墙)")),
    ("场景与自然", "室外街道与建筑", match_pair(r"\b(outdoors|street|road|alley|city|town|village|building|skyscraper|castle|tower|bridge|harbor|port|park|garden|rooftop|balcony|ruins|courtyard|plaza|torii|fence|sidewalk|house|market|station|school|beach)\b", r"(室外|街道|城市|小镇|村|建筑|城堡|高塔|桥|港口|公园|花园|屋顶|阳台|废墟|鸟居|栅栏|人行道|车站|学校|海滩)")),
    ("场景与自然", "自然地貌与水域", match_pair(r"\b(ocean|sea|lake|river|stream|waterfall|pond|pool|mountain|hill|cliff|valley|ravine|desert|island|cave|rock|sand|snow|ice|glacier|lava|volcano|underwater|reef|shore|coast|landscape|scenery)\b", r"(海|湖|河|溪|瀑布|池塘|山|悬崖|山谷|峡谷|沟壑|沙漠|岛|洞穴|岩石|沙|雪|冰|岩浆|火山|水下|珊瑚|风景|地貌)")),
    ("场景与自然", "天空天气与时间", match_pair(r"\b(sky|cloud|moon|sun|star|stars|galaxy|sunset|sunrise|dawn|dusk|twilight|night|day|morning|evening|rain|storm|thunder|lightning|snowfall|blizzard|fog|mist|rainbow|aurora|weather)\b", r"(天空|云|月亮|太阳|星星|银河|日落|日出|黎明|黄昏|夜晚|白天|清晨|傍晚|雨|风暴|雷|闪电|雪|雾|彩虹|极光|天气)")),
    ("场景与自然", "花草树木与植物", match_pair(r"\b(flower|petal|rose|lily|lotus|tulip|sunflower|sakura|cherry blossom|orchid|lavender|tree|forest|leaf|leaves|grass|moss|vine|ivy|bush|bamboo|mushroom|cactus|plant|bouquet)\b", r"(花|花瓣|玫瑰|百合|荷花|郁金香|向日葵|樱花|兰花|薰衣草|树|森林|树叶|草|苔藓|藤|竹|蘑菇|仙人掌|植物|花束)")),
    ("物品与道具", "冷兵器与热武器", match_pair(r"\b(weapon|sword|katana|blade|dagger|knife|spear|lance|polearm|halberd|axe|scythe|hammer|bow|arrow|crossbow|gun|pistol|revolver|rifle|shotgun|sniper|machine gun|cannon|bomb|grenade|missile|shield|kunai|shuriken|wand|staff|whip|ammunition|baton)\b", r"(武器|剑|刀|日本刀|匕首|枪矛|长柄|戟|斧|镰刀|锤|弓|箭|弩|手枪|步枪|霰弹枪|狙击|机枪|大炮|炸弹|导弹|盾|苦无|手里剑|法杖|魔杖|鞭|弹药)")),
    ("物品与道具", "食物与饮品", match_pair(r"\b(food|cake|bread|cookie|candy|chocolate|ice cream|pudding|donut|pie|pizza|burger|sandwich|sushi|ramen|noodle|rice|bento|meat|steak|soup|salad|fruit|apple|strawberry|berry|banana|lemon|cherry|peach|grape|melon|vegetable|tea|coffee|milk|juice|beer|wine|sake|cocktail|soda|drink|cup|mug|glass|bottle|plate|bowl|spoon|fork|chopsticks|egg|slice|can)\b", r"(食物|蛋糕|面包|饼干|糖|巧克力|冰淇淋|布丁|甜甜圈|披萨|汉堡|三明治|寿司|拉面|面条|米饭|便当|肉|汤|沙拉|水果|苹果|草莓|浆果|香蕉|柠檬|樱桃|桃|葡萄|西瓜|茶|咖啡|牛奶|果汁|啤酒|红酒|清酒|鸡尾酒|饮料|杯|瓶|盘|碗|勺|叉|筷|蛋)")),
    ("物品与道具", "家具与寝具", match_pair(r"\b(bed|pillow|blanket|sheet|futon|kotatsu|sofa|couch|chair|stool|bench|table|desk|cabinet|shelf|bookshelf|closet|wardrobe|mirror|lamp|lantern|candle|candelabra|clock|bathtub|sink|toilet|towel|box|chest|cage|vase)\b", r"(床|枕头|毯|被|沙发|椅|凳|桌|柜|书架|衣柜|镜|灯|灯笼|蜡烛|烛台|钟|浴缸|马桶|毛巾|箱|笼|花瓶)")),
    ("物品与道具", "电子设备与书籍文具", match_pair(r"\b(phone|smartphone|tablet|laptop|computer|keyboard|mouse|monitor|screen|camera|headphones|microphone|speaker|controller|gamepad|book|manga|magazine|newspaper|notebook|scroll|map|letter|envelope|card|paper|poster|calendar|photo|pen|pencil|brush|scissors|ruler|money|cash|coin|ticket|tape|board|cover)\b", r"(手机|平板|电脑|键盘|鼠标|显示器|屏幕|相机|耳机|麦克风|音箱|手柄|书|漫画|杂志|报纸|笔记本|卷轴|地图|信|卡片|纸|海报|日历|照片|笔|画笔|剪刀|尺|钱|硬币|票|胶带)")),
    ("物品与道具", "交通工具与机械", match_pair(r"\b(car|truck|bus|train|subway|ship|boat|submarine|airplane|jet|helicopter|rocket|spaceship|ufo|bicycle|bike|motorcycle|scooter|tank|mecha|engine|gear|wheel|tire|wrench|hammer|drill|machine|mechanism|robot|toyota|honda|nissan|mazda|subaru|ford|bmw|mercedes|audi|porsche|ferrari|lamborghini)\b", r"(车|汽车|卡车|巴士|火车|地铁|船|潜艇|飞机|直升机|火箭|飞船|自行车|摩托|坦克|机甲|齿轮|轮胎|扳手|电钻|机械|机器)")),
    ("物品与道具", "日用器物与其他道具", match_pair(r"\b(stick|rod|object|container|jar|bucket|basket|rope|cord|wire|hook|nail|screw|key|lock|switch|lever|button|jar|pot|pan|kettle)\b", r"(棒|棍|杆|物体|容器|桶|篮|绳|线|钩|钥匙|锁|开关)")),
    ("画风与媒介", "漫画四格与Q版", match_pair(r"\b(4koma|comic|manga|chibi|doujin|webtoon|storyboard|parody|meme|official art|fanart|concept art|key visual|card \(medium\)|dakimakura)\b", r"(四格|漫画|Q版|同人|条漫|分镜|梗|官方|设定|抱枕)")),
    ("画风与媒介", "黑白单色与色调", match_pair(r"\b(monochrome|greyscale|grayscale|sepia|limited palette|screentone|halftone|cel shading|spot color)\b", r"(单色|黑白|灰度|限色|网点|赛璐璐)")),
    ("画风与媒介", "手绘水彩与绘画媒介", match_pair(r"\b(sketch|lineart|watercolor|oil painting|acrylic|gouache|ink|sumi-e|pencil|charcoal|ukiyo-e|traditional media|painting|pastel|crayon)\b", r"(素描|线稿|水彩|油画|丙烯|水墨|铅笔|炭笔|浮世绘|手绘|蜡笔)")),
    ("画风与媒介", "3D写实像素与特殊风格", match_pair(r"\b(3d|cgi|render|blender|mmd|voxel|pixel art|photorealistic|realistic|figurine|nendoroid|vaporwave|synthwave|retro|vintage|vhs|glitch|crt)\b", r"(3D|三维|渲染|像素|写实|手办|复古|故障)")),
    ("文字与符号", "颜文字与表情符号", RULES_TEXT[0][1]),
    ("文字与符号", "漫画气泡与拟声词", match_pair(r"\b(speech bubble|thought bubble|sfx|sound effect|english text|japanese text|chinese text|korean text|kanji|hiragana|katakana|caption|subtitle|dialogue)\b", r"(气泡|拟声词|音效|字幕|文字|英文|日文|中文|韩文|假名|汉字|对话)")),
    ("文字与符号", "心形星形与几何图案", match_pair(r"\b(heart|star|diamond|diamonds|spade|clover|triangle|square|circle|pentagram|hexagram|rune|mitsudomoe|symbol|shape|geometric|lines?|stripes?)\b", r"(心形|星形|菱形|黑桃|梅花|三角|正方形|圆|六芒星|符文|巴纹|形状|几何|线条)")),
    ("文字与符号", "署名水印与来源文字", match_pair(r"\b(artist name|signature|watermark|twitter username|pixiv|patreon|skeb|copyright|dated|character name|trademark|logo|url|website|weibo|bilibili)\b", r"(署名|签名|水印|用户名|版权|日期|网址|标志|商标|推特)")),
    ("动物与生物", "兽娘与兽耳兽尾", match_pair(r"\b(cat girl|fox girl|wolf girl|dog girl|rabbit girl|horse girl|cow girl|kemonomimi|playboy bunny|animal ears|cat ears|fox ears|rabbit ears|horse ears)\b", r"(猫娘|狐娘|狼娘|犬娘|兔娘|马娘|牛娘|兽耳|兽娘|猫耳|狐耳|兔耳)")),
    ("动物与生物", "猫狗与陆生动物", match_pair(r"\b(cat|kitten|dog|puppy|wolf|fox|bear|panda|lion|tiger|rabbit|bunny|mouse|rat|hamster|squirrel|horse|pony|deer|cow|sheep|goat|pig|elephant|monkey|raccoon|otter|hedgehog)\b", r"(猫|狗|犬|狼|狐|熊|熊猫|狮|虎|兔|鼠|仓鼠|松鼠|马|鹿|牛|羊|猪|象|猴|浣熊|水獭|刺猬)")),
    ("动物与生物", "鸟类与飞行生物", match_pair(r"\b(bird|eagle|owl|crow|raven|parrot|pigeon|dove|duck|goose|swan|penguin|peacock|chicken|rooster|flamingo|crane|hawk|bat)\b", r"(鸟|鹰|猫头鹰|乌鸦|鹦鹉|鸽|鸭|鹅|天鹅|企鹅|孔雀|鸡|火烈鸟|鹤|蝙蝠)")),
    ("动物与生物", "水生生物与昆虫", match_pair(r"\b(fish|koi|shark|whale|dolphin|octopus|squid|jellyfish|crab|lobster|shrimp|turtle|frog|snake|lizard|crocodile|butterfly|moth|bee|wasp|ant|dragonfly|mantis|spider|scorpion|beetle|firefly|snail|shell)\b", r"(鱼|鲨|鲸|海豚|章鱼|鱿鱼|水母|蟹|虾|龟|蛙|蛇|蜥蜴|鳄|蝴蝶|蛾|蜜蜂|蚁|蜻蜓|螳螂|蜘蛛|蝎|甲虫|萤火虫|蜗牛)")),
    ("动物与生物", "幻想生物与宝可梦", match_pair(r"\b(pokemon|digimon|dragon|phoenix|unicorn|pegasus|griffin|slime|goblin|orc|yokai|youkai|kitsune|oni|kappa|kirin|cthulhu|kaiju|monster|creature|beast)\b", r"(宝可梦|数码宝贝|龙|凤凰|独角兽|飞马|狮鹫|史莱姆|哥布林|兽人|妖怪|河童|麒麟|克苏鲁|怪兽|幻兽)")),
]

RULES_OTHER: list[tuple[str, Callable[[str, str], bool]]] = [
    ("作品角色形态与再临", match_pair(
        r"\([^)]*(ascension|costume|outfit|ver\.|version|alter|lily|summer|winter|santa|swimsuit|bride|child|young|old|uniform|dress|suit|skin|form|mode|stage|phase|series|tycoon|eden|world trigger|fate|arknights|azur lane|genshin|blue archive|nikke|honkai|sekai|kancolle|umamusume|hololive|vtuber|touhou|pokemon|kirby|splatoon|hetalia|disgaea|zelda|tales|musou|reverse 1999|grand order|girls' frontline|housamo|idolmaster|persona|granblue|limbus|punishing)\b[^)]*\)\s*$",
        r"(再临|形态|皮肤|版本|衣装|Fate|明日方舟|碧蓝航线|原神|蔚蓝档案|宝可梦|东方|偶像大师|星穹铁道|崩坏)",
    )),
    ("画师原创与同人角色", match_pair(r"", r"(画师·|画师原创)")),
    ("作品专属设定（A–M）", lambda t, z: bool(re.search(r"\([^)]+\)\s*$", t)) and bool(t.strip()) and "a" <= t.strip().lower()[0] <= "m"),
    ("作品专属设定（N–Z与其他）", match_pair(r"\([^)]+\)\s*$", "")),
    ("职业与身份角色", match_pair(
        r"\b(girl|boy|woman|man|lady|gentleman|knight|mage|wizard|witch|ninja|samurai|pirate|cowboy|maid|butler|nurse|doctor|teacher|student|professor|scientist|engineer|detective|police|officer|soldier|army|military|commander|captain|admiral|general|pilot|astronaut|chef|cook|baker|waiter|waitress|bartender|idol|singer|dancer|musician|artist|painter|writer|author|actor|actress|model|athlete|boxer|wrestler|fighter|monk|priest|nun|cleric|bishop|pope|shrine maiden|miko|paladin|ranger|archer|hunter|assassin|thief|rogue|bandit|merchant|noble|prince|princess|king|queen|emperor|empress|duke|duchess|lord|count|baron|hero|heroine|villain|boss|minion|servant|guard|sentinel|scout|spy|agent|hacker|streamer|virtual youtuber|vtuber|youtuber|gamer|player|protagonist|antagonist|oc|persona|avatar|mascot|mother|father|sister|brother|daughter|son|wife|husband|bride|groom|family|sibling|friend|rival|partner|teammate|classmate|neighbor|stranger|crowd|audience|staff|crew|worker|employee|ceo|president|manager|secretary|librarian|gardener|farmer|miner|blacksmith|smith|carpenter|tailor|alchemist|necromancer|druid|bard|summoner|tamer|trainer|apprentice|master|sensei|senpai|kouhai|gyaru|otaku|neet|delinquent|yankee|gang|mafia|yakuza|mercenary|bounty|survivor|refugee|prisoner|sailor|driver|rider|courier|postman|reporter|journalist|photographer|director|producer|coach|referee|judge|lawyer|mayor|senator|minister|diplomat|ambassador|explorer|adventurer|traveler|pilgrim|nomad|hermit|oracle|prophet|sage|shaman|medium|exorcist|vampire hunter|monster hunter|reaper|shinigami|valkyrie|succubus|incubus|goddess|god|deity|saint|angel|devil|demon|spirit|fairy|elf|dwarf|orc|goblin|human|cyborg|android|clone|mutant|hybrid)\b",
        r"(职业|身份|角色|骑士|法师|巫师|忍者|武士|海盗|牛仔|女仆|管家|护士|医生|教师|老师|学生|科学家|侦探|警察|士兵|军|指挥官|队长|船长|飞行员|宇航员|厨师|偶像|歌手|舞者|画师|演员|拳击|僧侣|神父|修女|巫女|圣骑|弓箭|猎人|刺客|盗贼|商人|贵族|王子|公主|国王|女王|皇帝|女皇|英雄|反派|护卫|间谍|特工|黑客|主播|虚拟主播|玩家|主角|母亲|父亲|姐妹|兄弟|女儿|儿子|妻子|丈夫|新娘|新郎|家人|朋友|对手|队友|同学|职工|总裁|秘书|图书管理员|农夫|铁匠|炼金|召唤师|驯兽|师傅|前辈|后辈|辣妹|宅|不良|黑帮|佣兵|幸存者|囚犯|司机|记者|摄影师|导演|教练|法官|律师|冒险者|旅行者|贤者|萨满|驱魔|死神|女神|神|圣女|人类|克隆)",
    )),
    ("颜色花纹与材质", match_pair(
        r"\b(red|crimson|scarlet|maroon|burgundy|pink|rose|magenta|fuchsia|coral|salmon|orange|amber|peach|apricot|yellow|gold|golden|lemon|cream|ivory|beige|tan|khaki|brown|chocolate|chestnut|mahogany|coffee|green|emerald|jade|olive|lime|mint|sage|teal|cyan|aqua|turquoise|blue|azure|cobalt|navy|indigo|royal|sky|cerulean|purple|violet|lavender|lilac|plum|mauve|grape|white|snow|pearl|silver|grey|gray|charcoal|slate|black|ebony|obsidian|rainbow|multicolor|multicolored|colorful|two-tone|dual|gradient|ombre|iridescent|holographic|metallic|chrome|shiny|glossy|matte|frosted|translucent|transparent|opaque|clear|sheer|pastel|neon|fluorescent|vivid|muted|dark|light|pale|bright|deep|vibrant|saturated|desaturated|warm|cool|monotone|striped|stripes|plaid|tartan|checkered|checker|gingham|polka|dotted|dots|floral|flowery|camo|camouflage|leopard|zebra|tiger|cow|animal print|paisley|argyle|herringbone|chevron|zigzag|honeycomb|swirl|marble|tie-dye|splatter|speckled|patterned|print|printed|textured|texture|leather|suede|denim|cotton|linen|silk|satin|velvet|wool|fleece|fur|fluffy|fuzzy|plush|lace|mesh|net|fishnet|nylon|spandex|latex|rubber|vinyl|pvc|plastic|glass|crystal|diamond|gem|jade|amber|pearl|metal|steel|iron|copper|bronze|brass|titanium|aluminum|tin|wood|wooden|bamboo|paper|cardboard|stone|granite|brick|concrete|clay|ceramic|porcelain|foam|sponge|wax|liquid|gel|slime|sticky|slimy|wet|damp|dry|rough|smooth|soft|hard|sharp|blunt|hairy|prickly|gloss|sheen|glitter|shimmer|sparkle|color)\b",
        r"(红|粉|橙|黄|金|绿|青|蓝|紫|白|银|灰|黑|棕|褐|米色|卡其|彩虹|多色|双色|渐变|虹彩|金属|光泽|哑光|半透明|透明|不透明|荧光|霓虹|柔和|鲜艳|深色|浅色|条纹|格子|圆点|波点|碎花|迷彩|豹纹|斑马纹|虎纹|印花|花纹|图案|纹理|材质|皮革|牛仔|棉|麻|丝绸|绸缎|丝绒|羊毛|绒|皮草|蕾丝|网眼|渔网|尼龙|乳胶|橡胶|塑料|玻璃|水晶|钻石|宝石|玉|铁|钢|铜|青铜|黄铜|木|竹|纸|石|大理石|砖|水泥|陶瓷|瓷|粘液|柔软|光滑|粗糙|坚硬|闪亮|亮片|颜色)",
    )),
    ("光效烟雾与元素特效", match_pair(
        r"\b(fire|flame|flames|blaze|inferno|ember|embers|ash|ashes|burn|burning|smoke|smoky|steam|vapor|fog|mist|haze|dust|spark|sparks|sparkle|sparkles|sparkling|glitter|glittering|shimmer|glow|glowing|shine|shining|bright|radiance|aura|energy|mana|chi|qi|chakra|magic|magical|spell|arcane|rune|glyph|beam|laser|ray|rays|bolt|lightning|thunder|electric|electricity|static|arc|plasma|explosion|blast|boom|burst|shockwave|impact|splash|spray|splatter|drip|dripping|bubble|bubbles|foam|water|droplet|drop|drops|ripple|wave|ice|frost|freeze|frozen|crystal|shard|shards|snow|snowflake|hail|wind|breeze|gust|gale|whirlwind|tornado|cyclone|swirl|vortex|black hole|gravity|float|floating|levitat|telekinesis|portal|rift|warp|glitch|distortion|blur|motion|speed|trail|streak|afterimage|echo|ghost|shadow|darkness|void|abyss|corruption|miasma|poison|toxic|acid|venom|slime|blood|petal|petals|feather|feathers|confetti|streamer|lantern|firework|fireworks|particle|particles|debris|flare|flash|strobe|lens flare|bokeh|effect|fx|vfx)\b",
        r"(火|火焰|燃烧|余烬|灰烬|烟|烟雾|蒸汽|雾|薄雾|灰尘|火花|闪光|闪烁|闪粉|发光|辉光|光环|光辉|能量|魔力|气息|魔法|咒语|法阵|符文|光束|激光|闪电|雷电|电流|静电|爆炸|冲击波|爆裂|飞溅|水花|水滴|波纹|冰|霜|冰晶|雪花|风|漩涡|旋风|黑洞|重力|漂浮|悬浮|传送门|裂缝|故障|扭曲|残影|拖尾|暗影|黑暗|虚空|毒|酸|瘴气|血|花瓣|羽毛|彩带|烟花|粒子|特效|光效)",
    )),
    ("氛围主题与通用概念", match_pair(
        r"\b(theme|concept|mood|atmosphere|style|aesthetic|vibe|aura|feeling|emotion|cute|kawaii|cool|badass|epic|dramatic|cinematic|intense|dynamic|static|calm|peaceful|serene|quiet|loud|busy|crowded|empty|lonely|solitary|nostalgic|retro|vintage|classic|modern|futuristic|minimal|maximal|ornate|fancy|elegant|graceful|noble|royal|regal|luxurious|rich|poor|dirty|clean|neat|messy|chaotic|orderly|organized|balanced|symmetrical|asymmetrical|contrast|harmony|unity|duality|good|evil|holy|sacred|divine|corrupt|pure|innocent|naive|wise|smart|clever|foolish|clumsy|lucky|unlucky|mystery|mysterious|secret|hidden|revealed|forgotten|lost|found|broken|fixed|repaired|damaged|destroyed|ruined|new|old|ancient|antique|fresh|stale|rotten|decay|bloom|growth|death|life|birth|rebirth|sleep|dream|nightmare|fantasy|reality|illusion|mirror|reflection|truth|lie|memory|time|past|future|present|eternal|infinite|horror|creepy|scary|spooky|eerie|macabre|grotesque|gore|violent|bloody|peace|war|battle|conflict|victory|defeat|heroic|tragic|comedy|funny|humor|silly|absurd|weird|strange|odd|bizarre|surreal|wholesome|heartwarming|sweet|bitter|spicy|sour|salty|hot|cold|warm|wet|dry|soft|hard|heavy|light|fast|slow|big|small|huge|tiny|high|low|deep|shallow|near|far|front|back|left|right|up|down|inside|outside|open|closed|full|single|double|triple|multiple|few|many|original|crossover|collaboration|parody|tribute|homage|reference|meta|fourth wall|pov|day|night|morning|evening|season|summer|winter|spring|autumn|festival|party|celebration|vacation|holiday|travel|journey|adventure|quest|mission|story|plot|scene|event|action|activity|hobby|habit|routine|work|job|career|duty|school|club|sport|game|music|art|science|history|culture|religion|myth|legend|folklore|magic|tech|technology|nature|city|urban|rural|wild|domestic|casual|formal|official|imminent|implied)\b",
        r"(主题|概念|氛围|气息|感觉|可爱|帅气|史诗|戏剧|电影感|强烈|动感|静态|平静|宁静|安静|热闹|孤独|怀旧|复古|经典|现代|未来|华丽|优雅|高贵|奢华|脏|干净|整洁|凌乱|混乱|对称|对比|和谐|善|恶|神圣|纯洁|腐化|神秘|秘密|隐藏|遗忘|破损|毁灭|新|旧|古老|腐朽|生长|死亡|生命|梦境|噩梦|幻想|现实|幻觉|记忆|时间|过去|未来|永恒|恐怖|诡异|血腥|和平|战争|战斗|胜利|失败|英雄|悲剧|喜剧|搞笑|滑稽|怪异|超现实|温馨|治愈|甜蜜|苦|辣|冷|热|温暖|凉爽|软|硬|快|慢|大|小|高|低|远|近|日常|正式|官方|原创|联动|致敬|梗|假日|旅行|冒险|任务|剧情|故事|事件|活动|爱好|工作|学校|社团|运动|游戏|音乐|艺术|科学|历史|文化|宗教|神话|传说|科技|都市|乡村|休闲|暗示|即将)",
    )),
]

PARENT_RULES: dict[str, list[tuple[str, Callable[[str, str], bool]]]] = {
    "镜头与光影": RULES_CAMERA,
    "动作与姿势": RULES_POSE,
    "发型与眼睛": RULES_HAIR_EYE,
    "服装与穿搭": RULES_CLOTHING,
    "配饰与细节": RULES_ACCESSORIES,
    "表情与五官": RULES_EXPRESSION,
    "场景与自然": RULES_SCENE,
    "画风与媒介": RULES_STYLE,
    "动物与生物": RULES_CREATURE,
    "物品与道具": RULES_PROPS,
    "文字与符号": RULES_TEXT,
    "造型与特征": RULES_BODY,
}


def classify_other_fallback(text: str) -> str:
    t = (text or "").strip().lower()
    if t and "a" <= t[0] <= "k":
        return "通用词（A–K）"
    return "通用词（L–Z与其他）"


def classify_entry(orig_root: str, text: str, title: str) -> tuple[str, str]:
    """Return (target_root_name, target_sub_name)."""
    t = text or ""
    z = title or ""

    if orig_root == "场景与自然" and re.search(r"\bcosplay\b", t, re.IGNORECASE):
        return ("造型与特征", "角色 Cosplay")

    if orig_root == "其他通用":
        for target_root, target_sub, fn in OTHER_RESCUE_RULES:
            if fn(t, z):
                return (target_root, target_sub)
        for target_sub, fn in RULES_OTHER:
            if fn(t, z):
                return ("其他通用", target_sub)
        return ("其他通用", classify_other_fallback(t))

    if orig_root in PARENT_RULES:
        for target_sub, fn in PARENT_RULES[orig_root]:
            if fn(t, z):
                return (orig_root, target_sub)
        return (orig_root, SUBCATEGORIES[orig_root][-1])

    raise ValueError(f"Unexpected root category for reclassification: {orig_root}")
