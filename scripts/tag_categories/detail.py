from __future__ import annotations

import re
from typing import Callable

from . import primary as v1, secondary as v2
from .primary import match_pair as mp

# v3 Override Level-2 rules (replaces matching keys in v2.L2_RULES)
# =====================================================================

L2_V3: dict[tuple[str, str], list[tuple[str, Callable[[str, str], bool]]]] = dict(v2.L2_RULES)

# ---------- 1. 成人与亲密：精细体位 & 私密部位 ----------
L2_V3[("成人与亲密", "亲密行为与体位")] = [
    ("后入与狗爬式", mp(
        r"\b(sex from behind|from behind.*sex|doggy ?style|doggy|prone bone|bent over.*sex|top-down bottom-up)\b",
        r"(后入|狗爬|背面体位|趴着做|后背位)",
    )),
    ("骑乘与女上位", mp(
        r"\b(cowgirl|reverse cowgirl|amazon position|straddling.*sex|riding.*penis|riding.*dick|girl on top|woman on top|squatting cowgirl|upright straddle)\b",
        r"(骑乘|女上位|牛仔位|反向牛仔|跨坐做)",
    )),
    ("正常位与传教士", mp(
        r"\b(missionary|mating press|piledriver|folded|lotus position|spoons?|spooning|sideways sex|on back.*sex)\b",
        r"(正常位|传教士|种付|交配压|侧入|勺子位|对面坐|莲花位)",
    )),
    ("站立壁咚与抱操", mp(
        r"\b(standing sex|suspended congress|full nelson|carrying.*sex|against wall|pinned.*wall|ekiben|train position)\b",
        r"(站立位|站立性交|站着做|火车便当|抵墙|抱操|悬空)",
    )),
    ("口交深喉与舔阴", mp(
        r"\b(fellatio|blowjob|oral sex|oral|deepthroat|irrumatio|cunnilingus|anilingus|rimjob|face sitting|facesitting|69|sixty-nine|autofellatio|licking penis|sucking penis)\b",
        r"(口交|深喉|吹箫|舔阴|舔穴|舔肛|颜面骑乘|69式|六九式|含住)",
    )),
    ("乳交与胸部爱抚", mp(
        r"\b(paizuri|titfuck|underboob paizuri|naizuri|breast sucking|breast grab|grabbing breasts|groping breasts|squeezing breasts|fondling breasts|nipple tweak|nipple lick|nipple fuck|breast press)\b",
        r"(乳交|夹胸|揉胸|袭胸|捏胸|吸奶|舔乳头|摸胸|胸部爱抚)",
    )),
    ("手交足交与腿交", mp(
        r"\b(handjob|footjob|thighjob|buttjob|armpit sex|hairjob|tailjob|kneejob|frottage|dry hump|grinding|intercrural|sumata|tribadism|scissoring|rubbing)\b",
        r"(手交|手冲|足交|脚交|腿交|素股|臀交|腋交|发交|磨蹭|摩擦|磨镜)",
    )),
    ("肛交与双洞", mp(
        r"\b(anal|double penetration|triple penetration|dp|spitroast|gaping anus|anal object|anal beads|butt plug|enema|prostate)\b",
        r"(肛交|后庭|双洞|三洞|拉珠|肛塞|灌肠|前列腺)",
    )),
    ("自慰指交与情趣器具", mp(
        r"\b(masturbat\w*|jerk off|fingering|fisting|object insertion|insertion|dildo|vibrator|sex toy|hitachi|wand|fleshlight|onahole|egg vibrator|rotor|sybian|machine sex|fuck machine|milking machine)\b",
        r"(自慰|手淫|指交|拳交|插入|假阳具|跳蛋|振动棒|飞机杯|性玩具|情趣|榨精|按摩棒)",
    )),
    ("捆绑束缚与SM调教", mp(
        r"\b(bondage|bdsm|shibari|kinbaku|tied up|bound|restrained|chastity|ball gag|gag|tape gag|bit gag|spank\w*|whip\w*|paddle|femdom|maledom|pet play|leash|collar|handcuffs|shackles|pillory|stocks|hogtie|suspension|blindfold|humiliat\w*|sexual abuse|rape|molest\w*|forced|non-con)\b",
        r"(束缚|捆绑|SM|调教|贞操|口球|封口|手铐|镣铐|打屁股|鞭打|项圈|牵引|强制|强奸|性虐待|猥亵|凌辱|拘束)",
    )),
    ("射精内射高潮与事后", mp(
        r"\b(cum\w*|creampie|bukkake|gokkun|facial|ejaculat\w*|orgasm|ahegao|torogao|fucked silly|squirt\w*|after sex|afterglow|impregnat\w*|breeding|pregnant sex|used condom|overflow)\b",
        r"(射精|内射|颜射|口爆|吞精|精液|高潮|潮吹|阿黑颜|失神|事后|受孕|中出|溢出)",
    )),
    ("多人触手与暗示即将", lambda t, z: True),
]

L2_V3[("成人与亲密", "私密部位与体液")] = [
    ("阴茎与勃起", mp(
        r"\b(penis|dick|cock|phallus|penis shaft|glans|foreskin|testicles?|ballsack|scrotum|erection|erect|flaccid|bulge|veiny penis|large penis|small penis|precum|pre-cum|smegma)\b",
        r"(阴茎|肉棒|龟头|包皮|睾丸|蛋蛋|勃起|鸡巴|阳具|先走液|鼓包)",
    )),
    ("阴毛与私密毛发", mp(
        r"\b(pubic hair|pubic|pubes|stubble|bush|landing strip|trimmed pubic|happy trail)\b",
        r"(阴毛|私密毛发|耻毛|体毛)",
    )),
    ("肛门与后庭", mp(
        r"\b(anus|asshole|butthole|rectum|perineum|spread anus|anal)\b",
        r"(肛门|后庭|屁眼|菊花|会阴)",
    )),
    ("阴部与小穴", mp(
        r"\b(pussy|vagina|vulva|labia|clitoris|clit|cunt|cameltoe|spread pussy|crotchless|genitals?|genitalia|open-crotch)\b",
        r"(阴部|阴道|外阴|阴唇|阴蒂|小穴|私处|骆驼趾|生殖器)",
    )),
    ("乳头与乳晕", mp(
        r"\b(nipples?|areolae?|areola|inverted nipple|puffy nipple|long nipple|pierced nipple)\b",
        r"(乳头|乳晕|露点|凸点|乳环)",
    )),
    ("避孕套与私密配件", mp(
        r"\b(condom|used condom|lubricant|lotion|wrapper)\b",
        r"(避孕套|安全套|润滑)",
    )),
    ("精液爱液与母乳体液", lambda t, z: True),
]

# ---------- 2. 造型与特征：精细到各个身体部位 ----------
L2_V3[("造型与特征", "胸部与上身特征")] = [
    ("小胸与平胸", mp(
        r"\b(flat chest|small breasts?|petite breasts?|tiny breasts?|micro breasts?|barely there|mosquito bite|a[- ]cup|aa[- ]cup|modest chest)\b",
        r"(平胸|贫乳|小乳|小胸|微乳|飞机场|A罩杯|胸小)",
    )),
    ("大胸与巨乳", mp(
        r"\b(large breasts?|huge breasts?|gigantic breasts?|massive breasts?|hyper breasts?|heavy breasts?|enormous breasts?|oversized breasts?|big breasts?|big boobs?|colossal breasts?|impossibly large breasts?|voluptuous breasts?|oppai|busty)\b",
        r"(大乳|巨乳|爆乳|超乳|丰满胸|大胸|巨胸)",
    )),
    ("中胸与常规胸型", mp(
        r"\b(medium breasts?|perky breasts?|average breasts?|firm breasts?|round breasts?|b[- ]cup|c[- ]cup)\b",
        r"(中乳|中胸|标准胸|挺拔|匀称胸)",
    )),
    ("侧乳与下乳", mp(
        r"\b(sideboob|underboob)\b",
        r"(侧乳|下乳)",
    )),
    ("乳沟", mp(
        r"\b(cleavage|boob window|keyhole)\b",
        r"(乳沟|胸窗)",
    )),
    ("乳贴与遮胸", mp(
        r"\b(pasties|covered nipples|nipple cover|handbra|hair over breasts)\b",
        r"(乳贴|遮胸|捂胸)",
    )),
    ("腰线肚脐与腹肌肋骨", mp(
        r"\b(navel|belly|midriff|stomach|abs|six-pack|oblique|ribs?|ribcage|waist|narrow waist|tummy|torso|muffin top|solar plexus)\b",
        r"(肚脐|脐|腹|腹肌|马甲线|腰|细腰|肋骨|躯干|肚)",
    )),
    ("锁骨香肩腋窝与后背", mp(
        r"\b(collarbone|clavicle|shoulder|shoulders|bare shoulders|armpit|armpits|underarm|back|spine|shoulder blade|nape|neck|pectorals?|pecs)\b",
        r"(锁骨|肩|腋|腋窝|后背|脊背|肩胛|后颈|颈|胸肌)",
    )),
    ("胸前压挤与互动", lambda t, z: True),
]

L2_V3[("造型与特征", "腰臀与腿足特征")] = [
    ("臀部与翘臀", mp(r"\b(ass|butt|buttocks|booty|glute|underbutt|butt crack|bubble butt|huge ass|spanked)\b", r"(臀|屁股|翘臀|臀缝|下臀)")),
    ("腰胯与骨盆曲线", mp(r"\b(hip|hips|wide hips|narrow hips|side hip|hip bone|curvy|hourglass|pear-shaped|love handles|voluptuous)\b", r"(胯|腰臀|骨盆|曲线|沙漏|梨形)")),
    ("大腿与肉腿", mp(r"\b(thigh|thighs|thick thighs|thunder thighs|thigh gap|zettai|shapely)\b", r"(大腿|肉腿|腿缝|绝对领域)")),
    ("小腿与膝盖", mp(r"\b(calf|calves|shin|knee|knees|leg|legs|long legs|short legs|bare legs|ankle|ankles)\b", r"(小腿|膝盖|膝|腿|长腿|裸腿|脚踝)")),
    ("脚趾与足尖", mp(r"\b(toe|toes|toenail|pedicure|tip toe|tiptoe)\b", r"(脚趾|趾|足尖|脚指甲)")),
    ("脚部与足底", mp(r"\b(foot|feet|sole|soles|heel|heels|arch|barefoot|naked feet|instep)\b", r"(脚|足|脚底|足底|足弓|赤脚|光脚|脚背)")),
    ("腹股沟与股间", lambda t, z: True),
]

L2_V3[("造型与特征", "手部耳部与面部轮廓")] = [
    ("手指与指甲", mp(r"\b(finger|fingers|fingernail|fingernails|nail|nails|thumb|knuckle|clenched)\b", r"(手指|指|指甲|拇指|指节)")),
    ("手掌与手部", mp(r"\b(hand|hands|palm|fist|back of hand)\b", r"(手掌|手|拳)")),
    ("手臂手腕与手肘", mp(r"\b(arm|arms|forearm|wrist|wrists|elbow|bicep|tricep|cuff|cuffs)\b", r"(手臂|手腕|前臂|肘|胳膊|二头肌)")),
    ("肩膀与后颈喉部", mp(r"\b(shoulder|shoulders|neck|throat|nape|adam's apple|collarbone|underarm|armpit)\b", r"(肩|颈|脖子|喉|后颈|锁骨|腋)")),
    ("耳朵与精灵尖耳", mp(r"\b(ear|ears|earlobe|pointy|pointed|elf ears|long ears|floppy ears|pierced ear)\b", r"(耳|耳朵|尖耳|精灵耳|耳垂)")),
    ("胡须与骨骼颅骨", mp(r"\b(beard|mustache|goatee|stubble|facial hair|skull|bone|bones|skeleton|rib|spine|joint)\b", r"(胡子|胡须|络腮胡|颅骨|骨|肋骨|骨架|关节)")),
    ("鼻子脸颊下巴与额头", lambda t, z: True),
]

L2_V3[("造型与特征", "肤色皮肤与身体印记")] = [
    ("黑皮小麦色与晒痕", mp(r"\b(dark-skinned|dark skin|tan|tanned|tanline|tanlines|sunburn|bronze|olive|ebony|brown skin|black skin)\b", r"(黑皮|深色皮肤|小麦色|晒黑|晒痕|古铜|日晒)")),
    ("异色皮肤（蓝红绿等）", mp(r"\b(blue skin|green skin|red skin|purple skin|pink skin|grey skin|gray skin|yellow skin|colored skin|translucent skin|striped skin)\b", r"(蓝皮|绿皮|红皮|紫皮|粉皮|灰皮|异色皮肤)")),
    ("白皙与常规肤色", mp(r"\b(pale|fair|white skin|albino|vitiligo|skin tone|light skin|porcelain skin)\b", r"(白皙|苍白|白皮|白化|肤色)")),
    ("纹身与身体彩绘", mp(r"\b(tattoo|tattoos|henna|body paint|marking|markings|barcode|rune|brand|branded|stamp|symbol|emblem|crest)\b", r"(纹身|刺青|彩绘|印记|烙印|条形码|符文)")),
    ("伤疤血迹与创可贴绷带", mp(r"\b(blood|bloody|bleeding|gore|scar|scars|wound|cut|bruise|scrape|scratch|burn|bandaid|bandage|bandages|bandaged|plaster|cast|stitch|stitches|stitched|injury|injuries|sutures)\b", r"(血|流血|伤疤|疤|伤口|淤青|创可贴|绷带|石膏|缝合|伤痕|烧伤)")),
    ("痣雀斑与皮肤光泽勒痕", lambda t, z: True),
]

L2_V3[("造型与特征", "非人角翼尾与奇幻特征")] = [
    ("猫尾狐尾与毛绒尾", mp(r"\b(cat tail|fox tail|wolf tail|dog tail|rabbit tail|squirrel tail|fluffy tail|bushy tail|raccoon tail|multiple tails|kitsune)\b", r"(猫尾|狐尾|狼尾|狗尾|兔尾|毛绒尾|多尾)")),
    ("龙尾恶魔尾与其他尾", mp(r"\b(tail|tails|dragon tail|demon tail|shark tail|cow tail|horse tail|scorpion tail|snake tail|docked tail|tail ornament)\b", r"(尾|尾巴|龙尾|恶魔尾|鲨鱼尾)")),
    ("天使羽翼与鸟翼", mp(r"\b(angel wings?|feathered wings?|white wings?|bird wings?|fairy wings?|butterfly wings?)\b", r"(天使翼|羽翼|白翼|鸟翼|妖精翼|蝶翼)")),
    ("恶魔蝠翼与机械翼", mp(r"\b(wing|wings|bat wings?|demon wings?|dragon wings?|black wings?|mechanical wings?|multiple wings?|mini wings?|head wings?)\b", r"(翼|翅膀|蝠翼|恶魔翼|龙翼|黑翼|机械翼)")),
    ("恶魔角龙角与鹿角", mp(r"\b(horn|horns|antler|antlers|single horn|broken horn|demon horns?|dragon horns?|oni horns?)\b", r"(角|鹿角|独角|断角|恶魔角|龙角|鬼角)")),
    ("光环与头顶特效", mp(r"\b(halo|halos|glowing halo|angel halo)\b", r"(光环|天使环|头环)")),
    ("兽耳毛发与爪鳞", mp(r"\b(fur|furry|pelage|claw|claws|talon|talons|scale|scales|fin|fins|gill|gills|fang|fangs|whiskers|snout|muzzle|beak|hoof|hooves|paw|paws|pads|ears|feather|fluff)\b", r"(毛|绒毛|爪|鳞|鳍|鳃|牙|胡须|喙|蹄|肉球|兽耳|羽毛)")),
    ("奇幻种族与机械人偶", lambda t, z: True),
]

# ---------- 3. 动作与姿势：精细到具体体态/手势/部位动作 ----------
L2_V3[("动作与姿势", "站姿与整体体态")] = [
    ("倚靠与扶墙", mp(r"\b(lean|leaning|against wall|against railing|against tree|against table|slouch)\b", r"(倚靠|靠墙|靠着|扶墙|斜靠)")),
    ("弯腰俯身与鞠躬", mp(r"\b(bend|bending|bent over|bow|bowing|curtsy|stoop)\b", r"(弯腰|鞠躬|俯身|屈身|前倾)")),
    ("弓背扭身与转身", mp(r"\b(arch|arched|twist|twisted|torsion|turn|turning|sway)\b", r"(弓背|挺腰|扭身|转身|回身)")),
    ("站立与立正", mp(r"\b(stand|standing|stance|upright|at attention|parade rest|balancing|straight|contrapposto)\b", r"(站|站姿|挺立|立正|平衡)")),
    ("经典与动感Pose", lambda t, z: True),
]

L2_V3[("动作与姿势", "坐姿与蹲跪")] = [
    ("正坐鸭子坐与盘腿", mp(r"\b(seiza|wariza|yokozuwari|indian style|cross-legged|lotus|w-sitting)\b", r"(正坐|鸭子坐|盘腿|盘膝|W坐)")),
    ("蹲姿与抱膝", mp(r"\b(squat|squatting|crouch|crouching|hugging knees|curled up|asian squat)\b", r"(蹲|蹲姿|抱膝|蜷缩)")),
    ("跪姿与跨坐", mp(r"\b(kneel|kneeling|on one knee|straddle|straddling|on lap|all fours)\b", r"(跪|单膝|跨坐|骑坐|膝坐)")),
    ("椅子与床边坐姿", lambda t, z: True),
]

L2_V3[("动作与姿势", "躺卧与趴姿")] = [
    ("仰卧（平躺）", mp(r"\b(on back|supine|lying on back|flat on back)\b", r"(仰卧|平躺|躺背|仰躺)")),
    ("俯卧（趴着）", mp(r"\b(on stomach|prone|lying on stomach|belly down|face down)\b", r"(俯卧|趴|平趴|趴着)")),
    ("侧卧与蜷缩", mp(r"\b(on side|lying on side|fetal|curled up|reclining|lounging)\b", r"(侧卧|侧躺|蜷缩|斜倚)")),
    ("四肢着地与爬行", mp(r"\b(all fours|crawling|hands and knees|prostrat|dogeza|planking)\b", r"(四肢着地|爬行|土下座|俯身跪)")),
    ("漂浮悬浮与睡眠", lambda t, z: True),
]

L2_V3[("动作与姿势", "手臂与手势")] = [
    ("比耶点赞与OK手势", mp(r"\b(peace|v sign|double v|thumbs up|thumbs down|ok sign|middle finger|rock on|horns sign)\b", r"(比耶|V手势|剪刀手|点赞|OK|中指|摇滚)")),
    ("比心与爱心手势", mp(r"\b(heart hands|finger heart|heart gesture|heart shape)\b", r"(比心|爱心手势|指心)")),
    ("指向招手与挥手", mp(r"\b(point|pointing|wave|waving|beckon|beckoning|shushing|come hither|gun gesture)\b", r"(指|指向|招手|挥手|嘘)")),
    ("敬礼祈祷与合十", mp(r"\b(salute|saluting|pray|praying|clasp|interlocked|crossed fingers|namaste|bow hands)\b", r"(敬礼|祈祷|合十|十指相扣)")),
    ("举手抱臂叉腰与背手", mp(r"\b(arms? up|hands? up|raised|crossed arms|behind head|behind back|on hip|on hips|akimbo|stretch|stretching|reaching)\b", r"(举手|抱臂|抱胸|叉腰|背手|伸手|抬手|伸懒腰)")),
    ("托腮捂嘴与手触身体", lambda t, z: True),
]

L2_V3[("动作与姿势", "腿部与脚部动作")] = [
    ("抬腿与单腿站立", mp(r"\b(leg up|legs up|leg lift|stand on one leg|one leg up|high leg|tiptoe|tip toe|dangling legs|swinging legs|feet up|foot up)\b", r"(抬腿|单腿站|举腿|踮脚|晃腿|露脚|抬脚)")),
    ("跷二郎腿与并腿", mp(r"\b(crossed legs|legs crossed|leg cross|closed legs|knees together|pigeon-toed)\b", r"(跷二郎腿|翘腿|并腿|内八)")),
    ("张开双腿与劈叉踢腿", mp(r"\b(spread legs|legs apart|split|splits|high kick|kick|kicking|m legs|wide stance)\b", r"(张开腿|分腿|劈叉|踢腿|踢|M形腿|开腿)")),
    ("走跑跳与舞蹈", lambda t, z: True),
]

L2_V3[("动作与姿势", "头部与视线动作")] = [
    ("歪头", mp(r"\b(head tilt|tilt head|tilted head)\b", r"(歪头|歪着头)")),
    ("回头与回眸", mp(r"\b(looking back|look back|over shoulder|turning head|turn around)\b", r"(回头|回眸|转头|越肩看)")),
    ("低头与抬头", mp(r"\b(looking down|looking up|head down|head up|bowing head|chin up|chin down)\b", r"(低头|抬头|仰头|俯视看)")),
    ("视线与眼神互动", lambda t, z: True),
]

L2_V3[("动作与姿势", "衣物拉扯与日常动作")] = [
    ("掀裙与撩衣", mp(r"\b(skirt lift|dress lift|shirt lift|clothes lift|lift skirt|lift shirt|lifting clothes|lifting)\b", r"(掀裙|撩衣|掀起|撩起)")),
    ("拉扯泳衣内衣与袜子", mp(r"\b(bikini pull|panties pull|bra pull|swimsuit|strap pull|thighhigh|sock|pull|tug|pulling|tugging)\b", r"(拉扯泳衣|拉内裤|拽|拉|提袜|调整泳衣|扯)")),
    ("脱衣与穿衣整理", mp(r"\b(undress|undressing|dress|dressing|untie|unzip|unbutton|adjust|adjusting|tie|tying|zip|button)\b", r"(脱衣|穿衣|整理|解开|系带|扣|拉链)")),
    ("吃喝抽烟与读写画画", mp(r"\b(eat|eating|drink|drinking|sip|smoke|smoking|read|reading|write|writing|typing|draw|drawing|paint|painting|brush|comb|wipe|pour|cook)\b", r"(吃|喝|抽烟|读|写|打字|画|涂|梳|擦|倒|烹饪)")),
    ("抓捏揉拉与互动动作", lambda t, z: True),
]

L2_V3[("动作与姿势", "双人与群体互动")] = [
    ("拥抱与依偎", mp(r"\b(hug|hugging|cuddle|embrace|snuggle|back hug)\b", r"(拥抱|抱住|依偎|背后抱)")),
    ("牵手与挽手", mp(r"\b(hold hands|holding hands|interlocked|arm in arm|linked arms|handshake)\b", r"(牵手|挽手|握手|十指相扣)")),
    ("亲吻与舔舐贴脸", mp(r"\b(kiss|kissing|licking|cheek|nuzzle|forehead|neck|imminent kiss|whisper)\b", r"(亲吻|吻|舔|贴脸|蹭|耳语)")),
    ("公主抱背抱与骑肩", mp(r"\b(carry|carrying|bridal|piggyback|shoulder ride|lifting person)\b", r"(公主抱|背着|骑肩|抱起)")),
    ("膝枕摸头喂食与壁咚", mp(r"\b(lap pillow|headpat|petting|patting|grooming|feeding|kabedon|leaning on)\b", r"(膝枕|摸头|喂食|壁咚|倚靠)")),
    ("战斗打闹与群体互动", lambda t, z: True),
]

# ---------- 4. 发型与眼睛：精细到单色发色/单色瞳色 ----------
L2_V3[("发型与眼睛", "发色与染色渐变")] = [
    ("双色渐变与挑染", mp(r"\b(multicolor|multicolored|two-tone|gradient|streaked|streaks|split-color|colored tips|inner hair|rainbow|mismatched|alternate hair color|dyed|and.*hair)\b", r"(双色|多色|渐变|挑染|发梢|内染|虹彩|异色发)")),
    ("黑发", mp(r"\bblack\b", r"(黑发|乌发)")),
    ("白发与银灰发", mp(r"\b(white|silver|grey|gray|platinum|ash)\b", r"(白发|银发|灰发|白金)")),
    ("金发与黄发", mp(r"\b(blonde|blond|gold|golden|yellow|strawberry blonde)\b", r"(金发|黄发|浅金)")),
    ("棕发与褐发", mp(r"\b(brown|brunette|chestnut|auburn|beige|tan|copper|chocolate)\b", r"(棕发|褐发|栗发|茶发)")),
    ("红发与橙发", mp(r"\b(red|orange|ginger|crimson|scarlet|coral|peach|amber)\b", r"(红发|橙发|绯发|橘发)")),
    ("蓝发与青发", mp(r"\b(blue|aqua|cyan|teal|azure|navy|indigo|turquoise)\b", r"(蓝发|青发|水蓝|靛蓝)")),
    ("绿发", mp(r"\b(green|emerald|jade|mint|lime|olive)\b", r"(绿发|薄荷绿|翠绿)")),
    ("紫发", mp(r"\b(purple|violet|lavender|lilac|plum|magenta)\b", r"(紫发|薰衣草紫)")),
    ("粉发", mp(r"\b(pink|rose|salmon)\b", r"(粉发|桃发)")),
    ("其他发色与发色概念", lambda t, z: True),
]

L2_V3[("发型与眼睛", "瞳色与异色瞳")] = [
    ("异色瞳与特殊巩膜", mp(r"\b(heterochromia|mismatched|multicolor|two-tone|gradient|rainbow|sclera)\b", r"(异色瞳|虹膜异色|多色瞳|巩膜)")),
    ("蓝眼与青眼", mp(r"\b(blue|aqua|cyan|teal|azure|navy|indigo|turquoise)\b", r"(蓝眼|蓝瞳|青眼|水蓝瞳)")),
    ("红眼与粉眼", mp(r"\b(red|crimson|scarlet|pink|magenta|rose|ruby)\b", r"(红眼|红瞳|粉眼|粉瞳|绯瞳)")),
    ("黄眼与金眼", mp(r"\b(yellow|gold|golden|amber|orange)\b", r"(黄眼|金眼|琥珀瞳|橙瞳)")),
    ("绿眼", mp(r"\b(green|emerald|jade|mint|lime)\b", r"(绿眼|绿瞳|翠瞳)")),
    ("紫眼", mp(r"\b(purple|violet|lavender|lilac)\b", r"(紫眼|紫瞳)")),
    ("棕眼与黑眼", mp(r"\b(brown|black|dark|hazel|grey|gray|silver|white)\b", r"(棕眼|黑眼|深色瞳|灰瞳|白瞳)")),
    ("其他瞳色与眼色概念", lambda t, z: True),
]

L2_V3[("发型与眼睛", "发长与发质")] = [
    ("长发与超长发", mp(r"\b(very long|absurdly long|extra long|long hair|waist[- ]length|knee[- ]length|floor[- ]length|ankle[- ]length)\b", r"(超长发|长发|及腰|及膝|及地)")),
    ("短发与波波头", mp(r"\b(short hair|bob cut|pixie cut|buzzcut|bald|shaved head|crop)\b", r"(短发|波波头|寸头|光头)")),
    ("中长发", mp(r"\b(medium hair|shoulder[- ]length)\b", r"(中长发|中发|齐肩)")),
    ("卷发波浪与直发湿发", lambda t, z: True),
]

L2_V3[("发型与眼睛", "刘海与发丝细节")] = [
    ("齐刘海与斜刘海", mp(r"\b(blunt bangs|choppy bangs|swept bangs|arched bangs|wispy bangs|bangs|fringe)\b", r"(齐刘海|斜刘海|刘海)")),
    ("中分偏分与露额", mp(r"\b(parted|parting|curtain|slicked back|hair held back|forehead|flipped)\b", r"(中分|偏分|背头|向后拢|露额)")),
    ("呆毛与鬓发", mp(r"\b(ahoge|antenna|cowlick|sidelocks|side locks|hime cut|hair flaps|hair tubes)\b", r"(呆毛|鬓发|姬发|天线)")),
    ("遮眼发丝飘发与凌乱", lambda t, z: True),
]

L2_V3[("发型与眼睛", "眼型与瞳孔细节")] = [
    ("竖瞳与动物瞳", mp(r"\b(slit|vertical|cat|dragon|reptile|snake)\s*(pupils?|eyes?)?\b", r"(竖瞳|猫眼|蛇瞳|龙瞳)")),
    ("星形心形花形瞳", mp(r"\b(star-shaped|heart-shaped|flower-shaped|diamond-shaped|x-shaped|cross-shaped|symbol-shaped|ringed|spiral|shaped|pupils?)\b", r"(星形|心形|花形|菱形|螺旋瞳|瞳孔)")),
    ("吊眼下垂眼与三白眼", mp(r"\b(tareme|tsurime|sanpaku|jitome|droopy|upturned|narrow|wide|round|eyelid|eyelids)\b", r"(下垂眼|吊眼|三白眼|死鱼眼|眼型|眼睑)")),
    ("空洞无高光与发光眼", mp(r"\b(empty|blank|dull|glassy|hollow|glowing|sparkl|bright|shadowed)\b", r"(空洞|无高光|发光|高光|闪)")),
    ("睫毛眉毛与眼妆", mp(r"\b(eyelash|eyelashes|eyebrow|eyebrows|eyeliner|eyeshadow|mascara|thick eyebrows|v-shaped)\b", r"(睫毛|眉毛|眼线|眼影|眼妆)")),
    ("其他眼部细节", lambda t, z: True),
]

# ---------- 5. 表情与五官 ----------
L2_V3[("表情与五官", "微笑与开心")] = [
    ("大笑与露齿笑", mp(r"\b(grin|grinning|laugh|laughing|laughter|open-mouthed smile|big smile|cackle)\b", r"(大笑|露齿笑|咧嘴笑|哈哈)")),
    ("坏笑得意与狡黠", mp(r"\b(smirk|smirking|evil smile|seductive smile|smug|naughty|sly|snicker|giggle|chuckle)\b", r"(坏笑|得意|窃笑|邪笑|歪嘴笑|狡黠)")),
    ("眯眼笑与开心幸福", mp(r"\b(closed-eye smile|happy|happiness|joy|cheerful|delighted|excited|elated|bliss|blissful|content|satisfied|ecstatic)\b", r"(眯眼笑|开心|高兴|快乐|幸福|兴奋|满足)")),
    ("浅笑与温柔微笑", lambda t, z: True),
]

L2_V3[("表情与五官", "脸红与害羞")] = [
    ("汗珠与流鼻血", mp(r"\b(sweatdrop|sweat drop|nosebleed|sweat)\b", r"(汗珠|流汗|流鼻血|鼻血)")),
    ("害羞尴尬与紧张", mp(r"\b(shy|bashful|embarrassed|flustered|nervous|timid|sheepish|awkward|hesitant|coy|demure|modest|ashamed|uneasy)\b", r"(害羞|羞涩|尴尬|紧张|不安|腼腆|羞耻)")),
    ("普通脸红与全脸红", lambda t, z: True),
]

L2_V3[("表情与五官", "哭泣与悲伤")] = [
    ("流泪与大哭", mp(r"\b(cry|crying|tears|teary|tearful|weeping|sobbing|bawling|sniffling|wailing|streaming tears|teardrop)\b", r"(哭|眼泪|泪|泣|哽咽|呜)")),
    ("皱眉痛苦与担忧", mp(r"\b(frown|frowning|hurt|pain|suffering|agony|distress|wincing|grimace|worried|anxious|troubled|concerned|pained)\b", r"(皱眉|痛苦|委屈|担心|忧虑|焦虑|痛)")),
    ("委屈伤心与忧郁", lambda t, z: True),
]

L2_V3[("表情与五官", "生气惊讶与特殊情绪")] = [
    ("生气愤怒与瞪视", mp(r"\b(angry|anger|mad|furious|enraged|rage|wrath|irritated|annoyed|frustrated|grumpy|glare|glaring|scowl|glower|snarl|growl|fierce|anger vein)\b", r"(生气|愤怒|恼火|不爽|瞪|青筋|怒)")),
    ("惊讶震惊与惊吓", mp(r"\b(surprised|surprise|shock|shocked|astonished|amazed|startled|stunned|flabbergasted|dumbfounded|speechless|aghast|horrified|horror|terrified|scared|frightened|afraid|fear|panic)\b", r"(惊讶|吃惊|震惊|惊吓|害怕|恐惧|恐慌)")),
    ("病娇疯狂与黑化", mp(r"\b(insane|crazy|madness|yandere|manic|hysterical|psychotic|evil|sinister|villainous|shadowed|shaded face|dark face|empty|hollow|broken)\b", r"(病娇|疯狂|黑化|邪恶|阴沉|空洞|失神)")),
    ("冷漠无表情与疲惫困倦", mp(r"\b(bored|indifferent|apathetic|stoic|expressionless|deadpan|blank|numb|exhausted|tired|sleepy|drowsy|yawning|unimpressed)\b", r"(冷漠|面无表情|无聊|淡定|疲惫|困|打哈欠)")),
    ("诱惑陶醉与特殊情绪", mp(r"\b(flirty|seductive|sultry|alluring|inviting|tempting|teasing|mischievous|playful|cheeky|orgasm|ahegao|torogao|fucked silly|drunk|dizzy|dazed)\b", r"(诱惑|挑逗|调皮|陶醉|阿黑颜|高潮脸|醉|眩晕)")),
    ("困惑迷茫与严肃", lambda t, z: True),
]

L2_V3[("表情与五官", "嘴部牙齿与舌头")] = [
    ("吐舌舔舐与唾液", mp(r"\b(tongue|saliva|drool|lick|licking|blep|mlem|split tongue|long tongue)\b", r"(舌|口水|唾液|舔|吐舌)")),
    ("虎牙与尖牙", mp(r"\b(fang|fangs|snaggletooth|canine|vampire teeth|shark teeth)\b", r"(虎牙|尖牙|犬齿|鲨鱼牙)")),
    ("露齿与咬唇", mp(r"\b(teeth|tooth|braces|buck teeth|missing tooth|bite|biting|biting lip|grin)\b", r"(牙|齿|咬唇|咬|露齿)")),
    ("猫嘴与特殊嘴型", mp(r"\b(cat mouth|triangle mouth|omega|wavy mouth|dot mouth|sideways mouth|chestnut mouth)\b", r"(猫嘴|三角嘴|波浪嘴|嘴型)")),
    ("双唇微启与嘟嘴", mp(r"\b(parted lips|pout|pouting|pucker|duck face|lips|lipstick)\b", r"(双唇微启|嘟嘴|噘嘴|唇|口红)")),
    ("鼓脸与脸颊", mp(r"\b(cheek|cheeks|puff|puffed|chin|jaw|chewing)\b", r"(鼓脸|脸颊|腮|下巴)")),
    ("张嘴与闭嘴", lambda t, z: True),
]

# ---------- 6. 镜头与光影 ----------
L2_V3[("镜头与光影", "景别与人物构图")] = [
    ("全身", mp(r"\b(full body|full-length|head to toe)\b", r"(全身)")),
    ("大腿以上与半身", mp(r"\b(cowboy shot|upper body|lower body|waist up|knee up|medium shot|three-quarter)\b", r"(大腿以上|半身|上半身|下半身|中景)")),
    ("胸像特写与大头", mp(r"\b(portrait|headshot|bust|close-up|closeup|face focus|extreme close-up)\b", r"(特写|肖像|大头|胸像|近景)")),
    ("局部聚焦特写", lambda t, z: True),
]

L2_V3[("镜头与光影", "视角与镜头方向")] = [
    ("俯拍与高角度", mp(r"\b(from above|high angle|high-angle|bird|top-down|overhead|looking down)\b", r"(俯拍|俯视|高角度|顶视)")),
    ("仰拍与低角度", mp(r"\b(from below|low angle|low-angle|worm|bottom-up|upside-down|looking up)\b", r"(仰拍|仰视|低角度|倒置)")),
    ("侧面与背影", mp(r"\b(from behind|from side|profile|sideways|rear|over shoulder|back view)\b", r"(侧面|背面|背影|侧脸|正侧)")),
    ("第一人称POV与鱼眼透视", mp(r"\b(pov|fisheye|dutch angle|foreshortening|perspective|isometric|vanishing point|wide shot|telephoto|camera|lens)\b", r"(第一人称|鱼眼|斜角|透视|镜头)")),
    ("正面与看向观众", lambda t, z: True),
]

L2_V3[("镜头与光影", "背景样式与虚化")] = [
    ("纯色与简洁背景", mp(r"\b(simple background|white background|black background|grey background|gray background|brown background|pink background|blue background|red background|yellow background|green background|purple background|solid|plain|transparent background)\b", r"(简洁背景|白背景|黑背景|灰背景|纯色|透明背景)")),
    ("渐变与图案背景", mp(r"\b(gradient|polka dot|plaid|checkered|striped|pattern|abstract|floral background|starry background)\b", r"(渐变|圆点|格子|条纹|图案背景|抽象)")),
    ("剪影网点与集中线", mp(r"\b(silhouette|halftone|speed lines|focus lines|motion blur|zoom layer|chromatic aberration)\b", r"(剪影|网点|集中线|速度线|色差|动态模糊)")),
    ("背景虚化与景深", lambda t, z: True),
]

# ---------- 7. 配饰与细节重点桶继续细拆 ----------
L2_V3[("配饰与细节", "帽子头冠与面纱")] = [
    ("棒球帽与鸭舌帽", mp(r"\b(baseball cap|flat cap|newsboy cap|visor|sun visor|truckers? cap|backward cap|peaked cap|snapback|cap)\b", r"(棒球帽|鸭舌帽|遮阳帽|报童帽|平顶帽)")),
    ("贝雷帽与毛线帽", mp(r"\b(beret|beanie|knit hat|knit cap|woolen hat|winter hat|pom pom hat|pom-pom hat|tam|ushanka|fur hat|trapper hat)\b", r"(贝雷帽|毛线帽|针织帽|冬帽|毛帽|雷锋帽|绒球帽)")),
    ("礼帽与绅士帽", mp(r"\b(top hat|bowler|derby|fedora|trilby|boater|panama|cloche)\b", r"(礼帽|高帽|绅士帽|圆顶礼帽)")),
    ("草帽与遮阳宽檐帽", mp(r"\b(sun hat|straw hat|floppy hat|wide-brimmed|sombrero|bucket hat|garden hat|kasa|sedge hat|bamboo hat)\b", r"(草帽|遮阳草帽|宽檐帽|渔夫帽|斗笠)")),
    ("巫师帽与魔女帽", mp(r"\b(witch hat|wizard hat|sorcerer hat|magic hat)\b", r"(巫师帽|魔女帽|女巫帽|魔法帽)")),
    ("圣诞派对与主题帽", mp(r"\b(santa hat|christmas hat|party hat|jester hat|nightcap|elf hat|pirate hat|bicorne|tricorne|cowboy hat|graduation cap|mortarboard|cat hat|animal hat|mini hat|tiny hat|mushroom hat)\b", r"(圣诞帽|派对帽|小丑帽|睡帽|海盗帽|牛仔帽|学士帽|迷你帽|主题帽)")),
    ("军帽警帽与水手帽", mp(r"\b(military cap|army cap|police cap|officer cap|sailor hat|sailor cap|navy hat|captain hat|garrison cap|kepi|shako|pith helmet|aviator|flight cap|station master)\b", r"(军帽|警帽|水手帽|海军帽|船长帽|飞行帽|大檐帽)")),
    ("护士女仆与厨师帽", mp(r"\b(nurse cap|maid cap|chef hat|toque|mob cap|bonnet)\b", r"(护士帽|女仆帽|厨师帽|头巾帽|软帽)")),
    ("头冠王冠与发冠", mp(r"\b(crown|coronet|tiara|diadem|circlet|royal crown|mini crown|flower crown|star crown|wreath)\b", r"(皇冠|王冠|头冠|发冠|冠饰|冕|小皇冠)")),
    ("头盔与面纱头巾兜帽", mp(r"\b(helmet|hard hat|bike helmet|space helmet|visor helmet|kabuto|veil|face veil|bridal veil|hood|cowl|turban|hijab|wimple|headwrap|kerchief|bandana|babushka)\b", r"(头盔|安全帽|面纱|新娘头纱|兜帽|头巾|包头|修女帽)")),
    ("纯色与通用帽子", lambda t, z: True),
]

L2_V3[("配饰与细节", "耳饰项链与首饰")] = [
    ("耳环与耳钉", mp(r"\b(earring|earrings|ear cuff|ear stud|hoop|drop earring|ear ornament|ear jewel)\b", r"(耳环|耳钉|耳坠|耳骨夹|耳饰)")),
    ("项圈与铃铛颈环", mp(r"\b(choker|collar|neck ring|spiked collar|bell collar|leash collar|o-ring|slave collar|lace choker|ribbon choker)\b", r"(项圈|颈环|颈圈|蕾丝颈链|铃铛项圈)")),
    ("项链与珠链", mp(r"\b(necklace|pearl necklace|chain necklace|bead necklace|beads|chain)\b", r"(项链|珍珠项链|珠链|长链)")),
    ("吊坠与护身符", mp(r"\b(pendant|locket|amulet|talisman|rosary|cross necklace|dog tag|medallion|charm)\b", r"(吊坠|挂坠|护身符|念珠|十字架|狗牌|护符)")),
    ("穿环（耳/唇/鼻/脐/舌）", mp(r"\b(piercing|piercings|pierced|nose ring|lip ring|tongue piercing|navel piercing|eyebrow piercing|ear piercing|nipple piercing|septum|gauge|stud)\b", r"(穿环|耳洞|唇环|鼻环|舌环|脐环|眉环|穿孔)")),
    ("戒指与指环", mp(r"\b(ring|rings|signet|wedding ring|engagement ring)\b", r"(戒指|指环|婚戒)")),
    ("手链手镯与脚链", mp(r"\b(bracelet|bangle|anklet|torc|wristband|hand chain)\b", r"(手链|手镯|脚链|手环)")),
    ("胸针徽章与宝石首饰", lambda t, z: True),
]

# ---------- 8. 服装与穿搭重点桶继续细拆 ----------
L2_V3[("服装与穿搭", "制服与职业装")] = [
    ("作品专属学园校服", mp(r"\b(academy|high school|middle school|idolmaster|kancolle|blue archive|azur lane|fate|touhou|genshin|lovelive|bang dream|umamusume|honkai|persona|pokemon|danganronpa|k-on|haruhi|railgun|index|evangelion|madoka|nijisanji|hololive)\b", r"(学园|学院|中学|高中|偶像大师|舰娘|蔚蓝档案|碧蓝航线)")),
    ("常规校服与西式校服", mp(r"\b(school uniform|schoolgirl|schoolboy|gakuran|uniform|student)\b", r"(校服|学生制服|制服)")),
    ("水手服", mp(r"\b(sailor|serafuku|sailor collar|sailor suit|sailor dress)\b", r"(水手服|水手领)")),
    ("女仆与管家装", mp(r"\b(maid|waitress|butler|waiter|apron)\b", r"(女仆|女服务|管家)")),
    ("军装与战术服", mp(r"\b(military|army|soldier|general|commander|admiral|tactical|camo|combat|special forces)\b", r"(军装|军服|陆军|士兵|指挥|战术|迷彩)")),
    ("警服与海员服", mp(r"\b(police|officer|detective|navy|air force|marine|pilot|captain|sailor|stewardess|flight attendant)\b", r"(警服|警察|海军|空军|飞行员|船长|海员|空姐)")),
    ("医护与白大褂", mp(r"\b(nurse|doctor|lab coat|hospital|medical|surgeon|clinic|pharmacist)\b", r"(护士|医生|白大褂|医护|医疗|实验服)")),
    ("运动服与体操服", mp(r"\b(tracksuit|gym uniform|buruma|jersey|sportswear|athlete|gymnast|cheerleader|racing|race queen|tennis|baseball|soccer|basketball)\b", r"(运动服|体操服|球衣|啦啦队|赛车|体育)")),
    ("西装与OL正装", mp(r"\b(suit|tuxedo|business|office|salaryman|secretary|formal|blazer|tie|double-breasted)\b", r"(西装|正装|燕尾服|商务|OL|秘书)")),
    ("神职偶像与其他职业装", lambda t, z: True),
]

L2_V3[("服装与穿搭", "内衣泳装与紧身衣")] = [
    ("绳结与微比基尼", mp(r"\b(micro bikini|sling bikini|string bikini|side-tie bikini|high-cut bikini|o-ring bikini|front-tie|cow print bikini|shell bikini|leaf bikini|bandeau bikini)\b", r"(微比基尼|绳结|细带|高叉比基尼|贝壳比基尼|超小泳衣)")),
    ("常规比基尼", mp(r"\b(bikini|striped bikini|frilled bikini|halter bikini|triangle bikini|sports bikini|bikini top|bikini bottom)\b", r"(比基尼|分体泳衣)")),
    ("死库水与校园泳衣", mp(r"\b(school swimsuit|sukumizu|old school swimsuit|new school swimsuit|competition swimsuit)\b", r"(死库水|校园泳衣|竞速泳衣)")),
    ("连体泳衣与竞速泳衣", mp(r"\b(swimsuit|swimwear|one-piece swimsuit|rash guard|swim|monokini|sarong)\b", r"(泳衣|泳装|连体泳|防晒衣)")),
    ("丁字裤与兜裆布", mp(r"\b(thong|g-string|crotchless|open-crotch|fundoshi|loincloth|backless panties|side-tie panties|micro panties)\b", r"(丁字裤|兜裆布|开裆|系带内裤|T字裤)")),
    ("三角内裤与蕾丝胖次", mp(r"\b(panties|panty|underwear|briefs|boxers|bloomers|drawers|spats)\b", r"(内裤|胖次|平角裤|三角裤|底裤|蕾丝内裤)")),
    ("文胸与运动内衣", mp(r"\b(bra|brassiere|sports bra|bandeau|bustier|bralette|strapless bra|front-closure bra|pasties)\b", r"(文胸|胸罩|内衣上装|抹胸文胸|运动内衣|乳贴)")),
    ("兔女郎装", mp(r"\b(bunny suit|playboy bunny|reverse bunny)\b", r"(兔女郎|逆兔女郎)")),
    ("连体紧身衣与胶衣", mp(r"\b(leotard|bodysuit|unitard|zentai|catsuit|plugsuit|latex|rubber|vinyl|spandex)\b", r"(紧身衣|连体衣|紧身连体|乳胶|胶衣|驾驶服)")),
    ("睡衣浴袍与情趣束腹", lambda t, z: True),
]


# =====================================================================
# Cross-category rescue BEFORE per-root routing
# =====================================================================
CROSS_RESCUE_ADULT_POS = mp(
    r"\b(sex from behind|doggystyle|doggy style|cowgirl position|reverse cowgirl|missionary|mating press|piledriver|standing sex|suspended congress|spooning|sixty-nine|fellatio|blowjob|deepthroat|irrumatio|cunnilingus|anilingus|rimjob|paizuri|titfuck|handjob|footjob|thighjob|buttjob|sumata|tribadism|anal sex|double penetration|gangbang|group sex|threesome|foursome|orgy|masturbat\w*|fingering|fisting|sex toy|dildo|vibrator|butt plug|fleshlight|onahole|bondage|bdsm|shibari|kinbaku|chastity|creampie|bukkake|gokkun|cumshot|ahegao|torogao|after sex)\b",
    r"(后入式|狗爬式|骑乘位|女牛仔位|女上位|传教士|正常位|站立性交|火车便当|口交|深喉|舔阴|舔肛|乳交|手交|手冲|足交|腿交|素股|肛交|双洞|群交|3P|自慰|手淫|指交|性玩具|假阳具|跳蛋|振动棒|肛塞|束缚|捆绑|贞操|内射|颜射|口爆|吞精|阿黑颜|事后)",
)

CROSS_RESCUE_ADULT_PART = mp(
    r"\b(pubic hair|pubes|penis|dick|cock|pussy|vagina|vulva|clitoris|anus|asshole|cum|semen|sperm|precum|pussy juice|used condom|condom|nipples?|areolae?)\b",
    r"(阴毛|阴茎|肉棒|龟头|阴部|阴道|阴蒂|小穴|肛门|后庭|精液|爱液|避孕套|乳头|乳晕)",
)

CROSS_RESCUE_FLAT_BREAST = mp(
    r"\b(flat chest|small breasts?|small breast|petite breasts?|tiny breasts?|micro breasts?)\b",
    r"(平胸|贫乳|小乳|小胸|微乳)",
)

CROSS_RESCUE_LARGE_BREAST = mp(
    r"\b(large breasts?|huge breasts?|gigantic breasts?|massive breasts?|hyper breasts?|impossibly large breasts?)\b",
    r"(大乳|巨乳|爆乳|超巨乳|大胸)",
)


def classify_v3(orig_root: str, text: str, title: str) -> tuple[str, str, str | None]:
    t = text or ""
    z = title or ""

    # 1. Cross-category rescue for explicit sex/position tags (e.g. from 镜头与光影, 物品与道具, 动作与姿势)
    if CROSS_RESCUE_ADULT_POS(t, z):
        for l2_name, fn in L2_V3[("成人与亲密", "亲密行为与体位")]:
            if fn(t, z):
                return ("成人与亲密", "亲密行为与体位", l2_name)

    # 2. Cross-category rescue for explicit private parts (e.g. pubic hair in 发型与眼睛)
    if CROSS_RESCUE_ADULT_PART(t, z):
        # keep clothing/action tags like 'panties' unless explicitly private-part focused
        if orig_root in ("发型与眼睛", "镜头与光影", "物品与道具", "动作与姿势", "其他通用", "造型与特征"):
            for l2_name, fn in L2_V3[("成人与亲密", "私密部位与体液")]:
                if fn(t, z):
                    return ("成人与亲密", "私密部位与体液", l2_name)

    # 3. Cross-category rescue for small/flat/large breasts (e.g. flat chest grab in 物品与道具)
    if CROSS_RESCUE_FLAT_BREAST(t, z):
        return ("造型与特征", "胸部与上身特征", "小胸与平胸")
    if CROSS_RESCUE_LARGE_BREAST(t, z):
        return ("造型与特征", "胸部与上身特征", "大胸与巨乳")

    # 4. Gloves/mittens/arm warmers in 服装与穿搭 -> 配饰与细节 / 手套与腕臂饰
    if orig_root == "服装与穿搭" and re.search(r"\b(gloves?|mittens?|arm warmers?)\b", t, re.IGNORECASE):
        if re.search(r"\b(gloves?|mittens?)\b", t, re.IGNORECASE):
            return ("配饰与细节", "手套与腕臂饰", "手套（长/短/露指）")
        return ("配饰与细节", "手套与腕臂饰", "腕带袖套与护臂")

    # 5. Normal v1 root/L1 routing, then v3 L2 routing
    root_name, l1_name = v1.classify_entry(orig_root, t, z)

    if root_name == "其他通用" and l1_name in ("通用词（A–K）", "通用词（L–Z与其他）"):
        bucket = v2.alpha_bucket(t, v2.GENERIC_ALPHA_RANGES)
        return ("其他通用", bucket, None)

    rules = L2_V3.get((root_name, l1_name))
    if rules:
        for l2_name, fn in rules:
            if fn(t, z):
                return (root_name, l1_name, l2_name)
        return (root_name, l1_name, rules[-1][0])

    return (root_name, l1_name, None)
