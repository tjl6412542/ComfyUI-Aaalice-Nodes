from __future__ import annotations

import re
from typing import Callable

from .primary import match_pair as mp

def alpha_bucket(text: str, ranges: list[tuple[str, str, str]]) -> str:
    ch = (text or "").strip().lower()[:1]
    for label, lo, hi in ranges:
        if lo <= ch <= hi:
            return label
    return ranges[-1][0]


# =====================================================================
# Level-2 rules keyed by (root_name, l1_name)
# Each entry is (l2_name, predicate(text, title) -> bool). Last rule is catch-all.
# =====================================================================

L2_RULES: dict[tuple[str, str], list[tuple[str, Callable[[str, str], bool]]]] = {
    # ---------- 造型与特征 ----------
    ("造型与特征", "胸部与上身特征"): [
        ("小胸与平胸", mp(
            r"\b(flat chest|small breasts?|petite breasts?|tiny breasts?|micro breasts?|barely there|mosquito bite|a[- ]cup|aa[- ]cup|modest chest)\b",
            r"(平胸|贫乳|小乳|小胸|微乳|飞机场|A罩杯|胸小)",
        )),
        ("大胸与巨乳", mp(
            r"\b(large breasts?|huge breasts?|gigantic breasts?|massive breasts?|hyper breasts?|heavy breasts?|enormous breasts?|oversized breasts?|big breasts?|big boobs?|colossal breasts?|voluptuous breasts?|oppai|busty)\b",
            r"(大乳|巨乳|爆乳|超乳|丰满胸|大胸|巨胸|雄伟)",
        )),
        ("中胸与常规胸型", mp(
            r"\b(medium breasts?|perky breasts?|average breasts?|firm breasts?|round breasts?|b[- ]cup|c[- ]cup)\b",
            r"(中乳|中胸|标准胸|挺拔|匀称胸)",
        )),
        ("乳沟侧乳与下乳", mp(
            r"\b(cleavage|sideboob|underboob|breasts? apart|squeezed together|hanging breasts?|sagging breasts?|bouncing breasts?|jiggle|plump breasts?|drooping|breast curtains?|peek|boob window|keyhole)\b",
            r"(乳沟|侧乳|下乳|胸距|挤胸|摇晃|下垂|胸窗)",
        )),
        ("乳贴与胸部互动", mp(
            r"\b(pasties|between breasts?|breast rest|breast press|breast lift|breast hold|breast grab|breast pad|breast pocket|breast tattoo|breast belt|breast reduction|breast expansion|breastfeeding|boob|breasts?|chest|bra|strap)\b",
            r"(乳贴|乳间|托胸|压胸|胸口|胸部|胸罩|乳房|乳)",
        )),
        ("腰腹与肚脐", mp(
            r"\b(navel|belly|midriff|stomach|abs|six-pack|oblique|ribs?|ribcage|waist|narrow waist|tummy|torso|muffin top|solar plexus)\b",
            r"(肚脐|脐|腹|腹肌|马甲线|腰|细腰|肋骨|躯干|肚)",
        )),
        ("锁骨肩颈与腋下", lambda t, z: True),
    ],
    ("造型与特征", "腰臀与腿足特征"): [
        ("脚部足底与脚趾", mp(r"\b(foot|feet|sole|soles|toe|toes|heel|heels|ankle|ankles|arch|barefoot|naked feet|toenail|pedicure|instep)\b", r"(脚|足|脚底|脚趾|脚踝|赤脚|光脚|足弓|脚背)")),
        ("大腿与腿型", mp(r"\b(thigh|thighs|thick thighs|thunder thighs|thigh gap|leg|legs|long legs|short legs|calf|calves|shin|knee|knees|zettai|shapely legs)\b", r"(大腿|肉腿|腿缝|腿|长腿|小腿|膝)")),
        ("腹股沟与下身线条", mp(r"\b(groin|crotch|pelvis|pubic|hip bone|cameltoe|v-line|adonis belt|lower body|inguinal)\b", r"(腹股沟|胯部|骨盆|下身|人鱼线|股间)")),
        ("臀部与腰胯曲线", lambda t, z: True),
    ],
    ("造型与特征", "体型身高与年龄气质"): [
        ("娇小萝莉与正太", mp(r"\b(loli|shota|child|kid|toddler|baby|infant|petite|tiny|young|youthful|girl|boy|teen|adolescent|flat|mini|short stack|short girl|short boy|aged down)\b", r"(萝莉|正太|幼儿|小孩|儿童|娇小|年幼|少女|少年|矮小|幼女)")),
        ("熟女与年长气质", mp(r"\b(milf|dilf|mature|adult|middle-aged|old|elderly|aged|wrinkled|grandma|grandpa|aged up|older|senior|cougar)\b", r"(熟女|成熟|成年|中年|老年|年长|老人|老奶奶|老爷爷)")),
        ("肌肉健美与高大体型", mp(r"\b(muscle|muscular|buff|ripped|shredded|bodybuilder|athletic|fit|toned|brawny|burly|tall|giant|giantess|huge|large|broad|bara|strong|abs)\b", r"(肌肉|健美|壮硕|强壮|高大|巨人|女巨人|高个|大块头)")),
        ("性别与体型对比", mp(r"\b(male|female|height difference|size difference|androgynous|feminine|masculine|tomboy|femboy|otoko|crossdress|bishoujo|bishounen|bishi|gender)\b", r"(男性|女性|身高差|体型差|中性|女性化|男性化|伪娘|假小子|美少年|美少女)")),
        ("纤细苗条与丰满肉感", lambda t, z: True),
    ],
    ("造型与特征", "肤色皮肤与身体印记"): [
        ("纹身与身体彩绘", mp(r"\b(tattoo|tattoos|henna|body paint|marking|markings|barcode|rune|brand|branded|stamp|symbol|emblem|crest)\b", r"(纹身|刺青|彩绘|印记|烙印|条形码|符文)")),
        ("伤疤创可贴与血迹", mp(r"\b(blood|bloody|bleeding|gore|scar|scars|wound|cut|bruise|scrape|scratch|burn|bandaid|bandage|bandages|bandaged|plaster|cast|stitch|stitches|stitched|injury|injuries|sutures)\b", r"(血|流血|伤疤|疤|伤口|淤青|创可贴|绷带|石膏|缝合|伤痕|烧伤)")),
        ("肤色与晒痕", mp(r"\b(skin|dark-skinned|pale|fair|tan|tanned|tanline|tanlines|sunburn|bronze|olive|ebony|albino|vitiligo|colored skin|blue skin|green skin|red skin|purple skin|grey skin|gray skin|black skin|white skin|yellow skin|pink skin)\b", r"(肤色|皮肤|晒黑|晒痕|苍白|黑皮|白皙|小麦色|白化)")),
        ("痣雀斑与皮肤质感", lambda t, z: True),
    ],
    ("造型与特征", "手部耳部与面部轮廓"): [
        ("手部与手指", mp(r"\b(hand|hands|finger|fingers|fingernail|fingernails|nail|nails|thumb|palm|knuckle|fist|clenched)\b", r"(手|手指|指甲|手掌|拇指|拳|指节)")),
        ("手臂手腕与肩膀", mp(r"\b(arm|arms|forearm|wrist|wrists|elbow|shoulder|shoulders|bicep|tricep|cuff|cuffs|underarm|armpit)\b", r"(手臂|手腕|前臂|肘|肩|胳膊|二头肌)")),
        ("耳朵与尖耳", mp(r"\b(ear|ears|earlobe|pointy|pointed|elf ears|long ears|floppy ears|pierced ear|cat ears|fox ears|wolf ears)\b", r"(耳|耳朵|尖耳|精灵耳|耳垂)")),
        ("颈部下巴与胡须", mp(r"\b(neck|throat|nape|chin|jaw|jawline|beard|mustache|goatee|stubble|facial hair|adam's apple|collarbone)\b", r"(颈|脖子|喉|下巴|下颌|胡子|胡须|络腮胡|锁骨)")),
        ("其他面部与肢体", lambda t, z: True),
    ],
    ("造型与特征", "非人角翼尾与奇幻特征"): [
        ("尾巴", mp(r"\b(tail|tails|multiple tails|twin tails|bushy tail|fluffy tail|dragon tail|cat tail|fox tail|wolf tail|demon tail|shark tail|docked tail|tail ornament)\b", r"(尾|尾巴)")),
        ("翅膀与羽翼", mp(r"\b(wing|wings|feathered wings|bat wings|angel wings|demon wings|dragon wings|fairy wings|butterfly wings|mechanical wings|multiple wings|mini wings|head wings|back wings)\b", r"(翼|翅膀|羽翼|蝠翼)")),
        ("角与光环", mp(r"\b(horn|horns|antler|antlers|halo|halos|single horn|broken horn|demon horns|dragon horns|oni horns|crown|glowing halo)\b", r"(角|鹿角|光环|独角)")),
        ("机械义肢与人偶关节", mp(r"\b(robot|cyborg|android|mecha|mechanical|prosthetic|bionic|cybernetic|doll joint|ball-jointed|puppet|wire|metal|cyber|gear|machine|plug)\b", r"(机械|义肢|人偶关节|球形关节|机器人|半机械|仿生|电子)")),
        ("兽耳与毛发爪鳞", mp(r"\b(fur|furry|pelage|claw|claws|talon|talons|scale|scales|fin|fins|gill|gills|fang|fangs|whiskers|snout|muzzle|beak|hoof|hooves|paw|paws|pads|ears|feathered|feather|fluff)\b", r"(毛|绒毛|爪|鳞|鳍|鳃|牙|胡须|喙|蹄|肉球|兽耳|羽毛)")),
        ("天使恶魔与奇幻种族", lambda t, z: True),
    ],
    ("造型与特征", "角色 Cosplay"): [
        ("Cosplay（A–F）", lambda t, z: alpha_bucket(t, [("Cosplay（A–F）", "a", "f"), ("other", "g", "z")]) == "Cosplay（A–F）"),
        ("Cosplay（G–M）", lambda t, z: alpha_bucket(t, [("Cosplay（G–M）", "g", "m"), ("other", "n", "z")]) == "Cosplay（G–M）"),
        ("Cosplay（N–S）", lambda t, z: alpha_bucket(t, [("Cosplay（N–S）", "n", "s"), ("other", "t", "z")]) == "Cosplay（N–S）"),
        ("Cosplay（T–Z与其他）", lambda t, z: True),
    ],

    # ---------- 配饰与细节 ----------
    ("配饰与细节", "帽子头冠与面纱"): [
        ("棒球帽与鸭舌帽", mp(r"\b(baseball cap|flat cap|newsboy cap|visor|sun visor|truckers? cap|cap backwards|backward cap|peaked cap|snapback|cap)\b", r"(棒球帽|鸭舌帽|遮阳帽|报童帽|平顶帽|帽子鸭舌)")),
        ("贝雷帽与毛线帽", mp(r"\b(beret|beanie|knit hat|knit cap|woolen hat|winter hat|pom pom hat|pom-pom hat|tam|ushanka|fur hat|trapper hat)\b", r"(贝雷帽|毛线帽|针织帽|冬帽|毛帽|雷锋帽|绒球帽)")),
        ("礼帽草帽与宽檐帽", mp(r"\b(top hat|bowler|derby|fedora|trilby|boater|panama|sun hat|straw hat|floppy hat|wide-brimmed|brim|sombrero|cloche|bucket hat|garden hat|kasa|sedge hat|bamboo hat)\b", r"(礼帽|高帽|草帽|遮阳草帽|宽檐帽|礼帽|绅士帽|渔夫帽|斗笠|圆顶礼帽)")),
        ("巫师帽与主题帽", mp(r"\b(witch hat|wizard hat|santa hat|christmas hat|party hat|jester hat|nightcap|elf hat|pirate hat|bicorne|tricorne|cowboy hat|chef hat|toque|graduation cap|mortarboard|kabuto|cat hat|animal hat|mini hat|tiny hat|mushroom hat)\b", r"(巫师帽|魔女帽|圣诞帽|派对帽|小丑帽|睡帽|海盗帽|牛仔帽|厨师帽|学士帽|迷你帽|主题帽|魔法帽)")),
        ("军帽警帽与水手帽", mp(r"\b(military cap|army cap|police cap|officer cap|sailor hat|sailor cap|navy hat|captain hat|nurse cap|maid cap|garrison cap|kepi|shako|pith helmet|aviator|flight cap|station master)\b", r"(军帽|警帽|水手帽|海军帽|船长帽|护士帽|女仆帽|飞行帽|大檐帽)")),
        ("头冠王冠与发冠", mp(r"\b(crown|coronet|tiara|diadem|circlet|royal crown|mini crown|flower crown|star crown|wreath)\b", r"(皇冠|王冠|头冠|发冠|冠饰|冕|小皇冠)")),
        ("头盔与面纱头巾", mp(r"\b(helmet|hard hat|bike helmet|space helmet|visor helmet|veil|face veil|bridal veil|hood|cowl|bonnet|turban|hijab|wimple|headwrap|kerchief|bandana|babushka)\b", r"(头盔|安全帽|面纱|新娘头纱|兜帽|头巾|软帽|包头|修女帽)")),
        ("其他帽子", lambda t, z: True),
    ],
    ("配饰与细节", "发饰与头饰"): [
        ("发箍与头带", mp(r"\b(hairband|hair band|headband|alice band|sweatband|ears headband|cat ear headband|rabbit ear headband)\b", r"(发箍|头带|发带|发圈箍)")),
        ("发夹发簪与小发饰", mp(r"\b(hairpin|hairclip|hair clip|barrette|hair stick|kanzashi|comb|hair bead|hair bell|hair jewel|hair charm|hair feather|hair flower|hair leaf|bobby pin|x hair ornament|star hair ornament|heart hair ornament|cross hair ornament|flower hair ornament|hair ornament)\b", r"(发夹|发卡|发簪|发梳|发花|发饰|别针发饰|珠饰)")),
        ("发圈发丝带与发结", mp(r"\b(hair ribbon|hair bow|scrunchie|bobble|hair tie|hair ring|hair wrap|hair scarf|hairnet|ponytail holder)\b", r"(发圈|发绳|发饰丝带|发结|蝴蝶结发饰|发网)")),
        ("女仆头饰与花环头饰", lambda t, z: True),
    ],
    ("配饰与细节", "眼镜眼罩与面具"): [
        ("眼镜与墨镜", mp(r"\b(glasses|eyeglasses|sunglasses|eyewear|spectacles|monocle|pince-nez|tinted|reading glasses|round glasses|rimless|semi-rimless|frames|shades|loupe)\b", r"(眼镜|墨镜|太阳镜|单片镜|框镜|平光镜|圆框|无框)")),
        ("护目镜与目镜", mp(r"\b(goggles|visor|scouter|ski goggles|swimming goggles|welding|vr|ar)\b", r"(护目镜|目镜|侦测器|泳镜|滑雪镜|护眼)")),
        ("眼罩与蒙眼", mp(r"\b(blindfold|eyepatch|eye patch|sleep mask|medical eyepatch|covered eye)\b", r"(眼罩|独眼罩|蒙眼|睡眠眼罩|医用眼罩)")),
        ("面具与口罩", lambda t, z: True),
    ],
    ("配饰与细节", "耳饰项链与首饰"): [
        ("耳环与耳饰", mp(r"\b(earring|earrings|ear cuff|ear stud|hoop|drop earring|ear ornament|ear jewel)\b", r"(耳环|耳钉|耳坠|耳骨夹|耳饰)")),
        ("项圈与颈环", mp(r"\b(choker|collar|neck ring|spiked collar|bell collar|leash collar|o-ring|slave collar|lace choker|ribbon choker)\b", r"(项圈|颈环|颈圈|蕾丝颈链|铃铛项圈)")),
        ("项链与吊坠", mp(r"\b(necklace|pendant|locket|amulet|talisman|rosary|cross necklace|dog tag|medallion|pearl necklace|chain necklace|bead necklace)\b", r"(项链|吊坠|挂坠|长链|护身符|念珠|十字架|狗牌|珍珠项链)")),
        ("穿环（耳/唇/脐等）", mp(r"\b(piercing|piercings|pierced|nose ring|lip ring|tongue piercing|navel piercing|eyebrow piercing|ear piercing|nipple piercing|septum|gauge|stud)\b", r"(穿环|耳洞|唇环|鼻环|舌环|脐环|眉环|穿孔)")),
        ("戒指与手镯手链", mp(r"\b(ring|rings|signet|wedding ring|engagement ring|bracelet|bangle|anklet|torc|wristband|hand chain)\b", r"(戒指|指环|婚戒|手链|手镯|脚链|手环)")),
        ("胸针徽章与宝石首饰", lambda t, z: True),
    ],
    ("配饰与细节", "领带领结与围巾"): [
        ("丝带与蝴蝶结", mp(r"\b(ribbon|bow|rosette|knot|loop|ribbon trim|trimmed ribbon)\b", r"(丝带|蝴蝶结|花结|缎带)")),
        ("领带与领结", mp(r"\b(tie|necktie|bowtie|bow tie|cravat|ascot|bolo tie|school tie|striped tie|red tie|blue tie)\b", r"(领带|领结|领花|波洛领带)")),
        ("围巾披肩与领巾", mp(r"\b(scarf|muffler|snood|neckerchief|bandana|kerchief|shawls?|stole|boa|feather boa|winter scarf|plaid scarf|capelet)\b", r"(围巾|围脖|领巾|披肩|丝巾|斗篷小披肩)")),
        ("饰带与流苏", lambda t, z: True),
    ],
    ("配饰与细节", "手套与腕臂饰"): [
        ("手套（长/短/露指）", mp(r"\b(glove|gloves|mitten|mittens|fingerless|opera gloves|elbow gloves|latex gloves|leather gloves|lace gloves|boxing gloves|single glove|archery)\b", r"(手套|连指手套|露指|长手套|短手套|皮手套|蕾丝手套|拳套)")),
        ("腕带袖套与护臂", lambda t, z: True),
    ],
    ("配饰与细节", "腰带腿饰与包袋"): [
        ("腰带与皮带", mp(r"\b(belt|belts|sash|obi|cummerbund|corset belt|chain belt|utility belt|tool belt|buckle)\b", r"(腰带|皮带|腰链|腰封|扣带)")),
        ("包袋与背包", mp(r"\b(bag|bags|handbag|purse|clutch|tote|satchel|messenger bag|backpack|rucksack|knapsack|duffel|suitcase|luggage|briefcase|waist bag|fanny pack|sling bag|crossbody|shoulder bag|school bag|randoseru|wallet|coin purse|pouch|pouches|basket)\b", r"(包|背包|书包|手提包|挎包|钱包|行李箱|公文包|腰包|袋|篮)")),
        ("腿环袜带与吊袜带", mp(r"\b(thigh strap|thigh band|garter|leg band|leg strap|ankle strap|leglet|boot strap|knee pad|shin guard|suspender|suspenders)\b", r"(腿环|腿带|袜带|吊袜带|脚环|护膝|护腿|背带)")),
        ("链条挂饰与其他绑带", lambda t, z: True),
    ],
    ("配饰与细节", "美甲纹身与其他配饰"): [
        ("美甲与妆容", mp(r"\b(nail|nails|nail polish|manicure|pedicure|makeup|lipstick|eyeshadow|eyeliner|blush|mascara|foundation|tattoo|henna|body paint)\b", r"(美甲|指甲|指甲油|妆|口红|眼影|眼线|睫毛膏|纹身)")),
        ("耳机与耳麦", mp(r"\b(headphones?|earphones?|earbuds?|headset|microphone|earpiece|bluetooth)\b", r"(耳机|耳麦|麦克风|耳塞)")),
        ("扇子与伞", mp(r"\b(fan|folding fan|paper fan|uchiwa|umbrella|parasol|cane|walking stick)\b", r"(扇|折扇|团扇|伞|阳伞|拐杖)")),
        ("铃铛羽毛纽扣与其他", lambda t, z: True),
    ],

    # ---------- 服装与穿搭 ----------
    ("服装与穿搭", "上装与衬衫针织"): [
        ("衬衫", mp(r"\b(shirt|blouse|dress shirt|button-up|button-down|oxford|flannel)\b", r"(衬衫|衬衣|衬)")),
        ("毛衣与针织衫", mp(r"\b(sweater|pullover|knit|knitted|jumper|turtleneck|ribbed|cable knit|aram)\b", r"(毛衣|针织|高领衫|套头衫)")),
        ("T恤与短款上衣", mp(r"\b(t-shirt|tee|crop top|cropped|polo|henley|jersey|sweatshirt|undershirt)\b", r"(T恤|短款上衣|Polo|汗衫|打底衫|短衫)")),
        ("围裙与罩衫", mp(r"\b(apron|smock|tabard|bodice|waist apron)\b", r"(围裙|罩衫|胸衣)")),
        ("吊带背心与抹胸", lambda t, z: True),
    ],
    ("服装与穿搭", "外套大衣与披风"): [
        ("夹克与短外套", mp(r"\b(jacket|bomber|varsity|leather jacket|denim jacket|windbreaker|blazer|bolero|shrug|cropped jacket)\b", r"(夹克|短外套|冲锋衣|皮夹克|牛仔外套|西装外套)")),
        ("大衣与风衣", mp(r"\b(coat|overcoat|trench|pea coat|duffel|parka|duster|greatcoat|fur coat|puffer|down jacket|anorak)\b", r"(大衣|风衣|棉服|羽绒服|派克|毛皮大衣)")),
        ("马甲与背心", mp(r"\b(vest|waistcoat|gilet|sweater vest)\b", r"(马甲|背心)")),
        ("披风斗篷与披肩", mp(r"\b(cape|capelet|cloak|mantle|poncho|shawl|stole|tabard|surcoat)\b", r"(披风|斗篷|披肩|斗篷衫)")),
        ("卫衣与连帽衫", mp(r"\b(hoodie|zip-up|pullover hoodie)\b", r"(卫衣|连帽衫)")),
        ("开衫与外搭", lambda t, z: True),
    ],
    ("服装与穿搭", "连衣裙与礼服"): [
        ("礼服与长裙", mp(r"\b(gown|evening|ballgown|prom|formal|cocktail|maxi|mermaid|wedding|bridal|princess)\b", r"(礼服|晚礼服|舞会|长裙|鱼尾|婚纱|正式)")),
        ("袍子与罩裙", mp(r"\b(robe|tunic|muumuu|kaftan|pinafore|apron dress|sarafan|jumper dress|cloak|cassock)\b", r"(袍|罩衫|背带裙|围裙裙|长袍)")),
        ("日常连衣裙", lambda t, z: True),
    ],
    ("服装与穿搭", "半身裙"): [
        ("短裙与迷你裙", mp(r"\b(miniskirt|mini skirt|micro skirt|short skirt|tennis skirt|skort)\b", r"(短裙|迷你裙|超短裙|网球裙|裤裙)")),
        ("百褶裙与长裙", mp(r"\b(pleated skirt|maxiskirt|midiskirt|long skirt|pencil skirt|circle skirt|plaid skirt|tartan skirt)\b", r"(百褶裙|长半身裙|铅笔裙|伞裙|格纹裙|中长裙)")),
        ("裙撑与其他半身裙", lambda t, z: True),
    ],
    ("服装与穿搭", "裤装与短裤"): [
        ("灯笼裤与泳裤运动短裤", mp(r"\b(bloomers|buruma|trunks|swim trunks|boardshorts|gym shorts|track shorts|running shorts|athletic shorts|boxing shorts|basketball shorts|soccer shorts|swim shorts)\b", r"(灯笼裤|泳裤|沙滩裤|运动短裤|体操短裤)")),
        ("连体裤与背带裤", mp(r"\b(overalls|dungarees|jumpsuit|romper|playsuit|bib overalls)\b", r"(背带裤|连体裤|工装连体)")),
        ("短裤与热裤", mp(r"\b(shorts|hotpants|short shorts|dolphin shorts|denim shorts|cargo shorts|bermuda|cycling shorts|bike shorts)\b", r"(短裤|热裤|牛仔短裤|五分裤|骑行裤)")),
        ("长裤与牛仔裤", lambda t, z: True),
    ],
    ("服装与穿搭", "制服与职业装"): [
        ("校服与学院制服", mp(r"\b(school uniform|academy|high school|middle school|student|gakuran|schoolgirl|schoolboy|uniform)\b", r"(校服|学园|学院|中学|高中|学生制服|制服)")),
        ("水手服", mp(r"\b(sailor|serafuku|sailor collar|sailor suit|sailor dress|navy)\b", r"(水手服|水手领)")),
        ("女仆与管家装", mp(r"\b(maid|waitress|butler|waiter|apron)\b", r"(女仆|女服务|管家)")),
        ("军装警服与海员服", mp(r"\b(military|army|navy|air force|marine|soldier|police|officer|detective|general|commander|admiral|captain|pilot|kancolle|tactical|camo)\b", r"(军装|军服|警服|警察|海军|空军|陆军|士兵|舰娘|指挥|飞行员|战术)")),
        ("医护与白大褂", mp(r"\b(nurse|doctor|lab coat|hospital|medical|surgeon|clinic|pharmacist)\b", r"(护士|医生|白大褂|医护|医疗|实验服)")),
        ("运动服与体操服", mp(r"\b(tracksuit|gym uniform|buruma|jersey|sportswear|athlete|gymnast|cheerleader|racing|race queen|tennis|baseball|soccer|basketball)\b", r"(运动服|体操服|灯笼裤|球衣|啦啦队|赛车|体育)")),
        ("西装与正装", mp(r"\b(suit|tuxedo|business|office|salaryman|secretary|formal|blazer|tie|double-breasted)\b", r"(西装|正装|燕尾服|商务|OL|秘书)")),
        ("神职偶像与其他职业装", lambda t, z: True),
    ],
    ("服装与穿搭", "和服汉服与传统服饰"): [
        ("和服与浴衣", mp(r"\b(kimono|yukata|furisode|obi|uchikake|japanese clothes)\b", r"(和服|浴衣|振袖|和风)")),
        ("袴羽织与巫女服", mp(r"\b(hakama|haori|miko|shrine maiden|happi|jinbei|samurai|ninja|tasuki|geta|zori|tabi)\b", r"(袴|羽织|巫女|甚平|法被|武士|忍者|木屐|足袋)")),
        ("汉服旗袍与中式服饰", mp(r"\b(hanfu|cheongsam|qipao|china dress|chinese clothes|changshan|tang|wuxia|xianxia)\b", r"(汉服|旗袍|中式|唐装|古风|长衫)")),
        ("韩服及其他民族服饰", lambda t, z: True),
    ],
    ("服装与穿搭", "内衣泳装与紧身衣"): [
        ("比基尼", mp(r"\b(bikini|micro bikini|sling bikini|string bikini|bandeau|triangle bikini|halter bikini|o-ring bikini|side-tie bikini|high-cut bikini|striped bikini)\b", r"(比基尼|分体泳衣|绳结泳衣)")),
        ("连体泳衣与死库水", mp(r"\b(swimsuit|swimwear|one-piece swimsuit|school swimsuit|sukumizu|competition swimsuit|rash guard|swim|monokini|sarong)\b", r"(泳衣|泳装|死库水|连体泳|竞速泳|防晒衣)")),
        ("内裤与胖次", mp(r"\b(panties|panty|underwear|briefs|boxers|thong|g-string|crotchless|bloomers|loincloth|fundoshi|bikini bottom|drawers|spats)\b", r"(内裤|胖次|丁字裤|兜裆布|平角裤|三角裤|底裤)")),
        ("文胸与胸罩", mp(r"\b(bra|brassiere|sports bra|bandeau|bustier|bralette|strapless bra|front-closure bra|pasties)\b", r"(文胸|胸罩|内衣上装|抹胸文胸|运动内衣|乳贴)")),
        ("紧身衣与连体衣", mp(r"\b(leotard|bodysuit|unitard|zentai|catsuit|plugsuit|latex|rubber|vinyl|spandex|bunny suit|playboy bunny|reverse bunny)\b", r"(紧身衣|连体衣|紧身连体|乳胶|胶衣|驾驶服|兔女郎)")),
        ("睡衣浴袍与家居服", mp(r"\b(pajamas|sleepwear|nightgown|bathrobe|robe|loungewear|onesie|naked towel|naked apron|naked shirt|towel)\b", r"(睡衣|睡裙|浴袍|家居服|浴巾|裸围裙|裸衬衫)")),
        ("情趣内衣与束腹", lambda t, z: True),
    ],
    ("服装与穿搭", "盔甲与主题装扮"): [
        ("盔甲与骑士护甲", mp(r"\b(armor|armour|plate|chainmail|gauntlet|greaves|pauldron|cuirass|breastplate|knight|paladin|samurai armor|shield|helmet|visor)\b", r"(盔甲|铠甲|护甲|板甲|骑士|护肩|护臂|护胫|头盔)")),
        ("机甲与假面/科幻装", mp(r"\b(mecha|kamen rider|rider|exoskeleton|power armor|cyber|cyberpunk|sci-fi|plugsuit|tron|futuristic|steampunk|dieselpunk)\b", r"(机甲|假面|骑士变身|外骨骼|赛博|科幻|蒸汽朋克|未来)")),
        ("婚纱与新娘装", mp(r"\b(wedding|bridal|bride|groom|tuxedo|veil)\b", r"(婚纱|新娘|婚礼|新郎)")),
        ("哥特洛丽塔与奇幻装", mp(r"\b(gothic|lolita|goth|punk|witch|wizard|mage|sorcerer|sorceress|fairy|elf|vampire|demon|angel|valkyrie|fantasy|medieval|victorian|rococo|baroque|renaissance)\b", r"(哥特|洛丽塔|朋克|魔女|法师|妖精|精灵|吸血鬼|恶魔|天使|奇幻|中世纪|维多利亚)")),
        ("节日与主题装扮", lambda t, z: True),
    ],
    ("服装与穿搭", "袜类与腿部穿搭"): [
        ("过膝袜与长筒袜", mp(r"\b(thighhighs?|thigh highs?|kneehighs?|knee highs?|over-the-knee|stay-ups|lace-top|single thighhigh|striped thighhighs?)\b", r"(过膝袜|长筒袜|大腿袜|及膝袜|单腿过膝)")),
        ("连裤袜与丝袜", mp(r"\b(pantyhose|tights|sheer tights|opaque tights|torn pantyhose|ripped pantyhose|black pantyhose|stockings?)\b", r"(连裤袜|丝袜|裤袜|透肉|黑丝|白丝)")),
        ("短袜与泡泡袜", mp(r"\b(ankle socks?|crew socks?|bobby socks?|loose socks?|short socks?|sock|socks|tabi)\b", r"(短袜|中筒袜|泡泡袜|袜子|足袋)")),
        ("渔网袜与连体袜", mp(r"\b(fishnet|bodystocking|mesh|open-crotch)\b", r"(渔网|连体袜|网袜)")),
        ("护腿腿套与打底裤", lambda t, z: True),
    ],
    ("服装与穿搭", "鞋靴"): [
        ("靴子与长靴", mp(r"\b(boots?|booties|combat boots|knee boots|thigh boots|ankle boots|rain boots|cowboy boots|riding boots|jackboots|lace-up boots)\b", r"(靴|长靴|短靴|及膝靴|马丁靴|雨靴|过膝靴)")),
        ("高跟鞋与厚底鞋", mp(r"\b(heels?|high heels?|stilettos?|pumps?|platforms?|wedges?|mary janes?)\b", r"(高跟|厚底|坡跟|玛丽珍|细跟)")),
        ("运动鞋与皮鞋乐福鞋", mp(r"\b(sneakers?|trainers?|running shoes?|canvas shoes?|loafers?|oxfords?|brogues?|flats?|uwabaki|skates?|cleats?)\b", r"(运动鞋|帆布鞋|皮鞋|乐福鞋|牛津鞋|平底鞋|室内鞋|滑冰鞋)")),
        ("凉鞋与拖鞋", mp(r"\b(sandals?|flip-flops?|slides?|slippers?|clogs?|mules?|espadrilles?|geta|zori|waraji)\b", r"(凉鞋|拖鞋|木屐|草鞋|穆勒)")),
        ("鞋类状态与杂项", lambda t, z: True),
    ],
    ("服装与穿搭", "衣袖领口剪裁与服装状态"): [
        ("衣袖样式", mp(r"\b(sleeves?|sleeved|sleeveless|puffy sleeves?|detached sleeves?|wide sleeves?|bell sleeves?|raglan|cuff|cuffs)\b", r"(袖|无袖|长袖|短袖|泡泡袖|分离袖|袖口)")),
        ("领口与露肩露背", mp(r"\b(collar|neckwear|turtleneck|mock neck|v-neck|scoop neck|halter|off-shoulder|off shoulder|cold shoulder|strapless|open-back|backless|lapel)\b", r"(领|领口|高领|无肩带|露肩|露背|翻领)")),
        ("镂空开衩与蕾丝荷叶边", mp(r"\b(cutout|slit|split|pleated|ruffled|frilled|frills|lace|laced|embroidered|trimmed|piped|hem|layered)\b", r"(镂空|开衩|百褶|荷叶边|蕾丝|刺绣|滚边|衣摆|叠穿)")),
        ("破损湿身与透视状态", mp(r"\b(torn|ripped|shredded|tattered|damaged|dirty|muddy|stained|wet|damp|soaked|sweaty|sheer|transparent|see-through|translucent|mesh)\b", r"(破损|撕裂|破衣|脏|湿|湿透|透视|薄透|透明)")),
        ("敞开滑落与其他穿搭状态", lambda t, z: True),
    ],

    # ---------- 发型与眼睛 ----------
    ("发型与眼睛", "发色与染色渐变"): [
        ("双色渐变与挑染", mp(r"\b(multicolor|multicolored|two-tone|gradient|streaked|streaks|split-color|colored tips|inner hair|rainbow|mismatched|alternate hair color|dyed)\b", r"(双色|多色|渐变|挑染|发梢|内染|虹彩|异色发)")),
        ("黑发白发与银灰发", mp(r"\b(black|white|silver|grey|gray|platinum|ash|dark)\b", r"(黑发|白发|银发|灰发|深色发|浅灰|白金)")),
        ("金发棕发与红橙发", mp(r"\b(blonde|blond|brown|brunette|gold|golden|red|orange|auburn|chestnut|ginger|yellow|copper|beige|cream|amber|crimson|scarlet)\b", r"(金发|棕发|褐发|红发|橙发|黄发|栗发|琥珀|米发)")),
        ("蓝绿紫粉发色", lambda t, z: True),
    ],
    ("发型与眼睛", "马尾丸子与编发"): [
        ("单马尾与双马尾", mp(r"\b(ponytail|twintails?|twin tails?|pigtails?|high ponytail|low ponytail|side ponytail|short twintails?)\b", r"(马尾|双马尾|单马尾|高马尾|低马尾|侧马尾)")),
        ("丸子头与盘发", mp(r"\b(bun|buns|double bun|chignon|updo|topknot|odango|hair bun|cone hair bun)\b", r"(丸子|发髻|盘发|团子|双丸子)")),
        ("麻花辫与编发", mp(r"\b(braid|braids|braided|dreadlocks|cornrows|french braid|crown braid|side braid|twin braids?)\b", r"(辫|编发|麻花辫|脏辫|侧辫|双辫)")),
        ("卷钻与侧扎发", lambda t, z: True),
    ],
    ("发型与眼睛", "眼型与瞳孔细节"): [
        ("瞳孔形状（竖瞳/星/心等）", mp(r"\b(pupils?|slit|vertical|ringed|spiral|star-shaped|heart-shaped|flower-shaped|diamond-shaped|x-shaped|symbol-shaped|cross-shaped|shaped|iris)\b", r"(瞳孔|竖瞳|星形|心形|花形|菱形|虹膜|瞳|螺旋)")),
        ("睫毛眉毛与眼妆", mp(r"\b(eyelash|eyelashes|eyebrow|eyebrows|eyeliner|eyeshadow|mascara|thick eyebrows|v-shaped)\b", r"(睫毛|眉毛|眼线|眼影|眼妆)")),
        ("眼型与眼睑", mp(r"\b(tareme|tsurime|sanpaku|jitome|eyelid|eyelids|narrow|wide|round|droopy|upturned|half-closed|closed|one eye|sclera)\b", r"(下垂眼|吊眼|三白眼|死鱼眼|眼睑|眼皮|眼型|闭眼|半闭|独眼|巩膜)")),
        ("空洞发光与其他眼部细节", lambda t, z: True),
    ],

    # ---------- 动作与姿势 ----------
    ("动作与姿势", "站姿与整体体态"): [
        ("弯腰弓背与鞠躬", mp(r"\b(bend|bending|bent over|bow|bowing|arch|arched|slouch|curtsy|lean|leaning)\b", r"(弯腰|鞠躬|弓背|俯身|倚靠|靠墙|倾身)")),
        ("站姿与倚靠", mp(r"\b(stand|standing|stance|contrapposto|upright|at attention|parade rest|balancing|straight)\b", r"(站|站姿|挺立|立正|平衡)")),
        ("经典与动感姿势", lambda t, z: True),
    ],
    ("动作与姿势", "手臂与手势"): [
        ("手势（比耶/比心/指向/敬礼）", mp(r"\b(peace|v sign|thumbs|salute|point|pointing|heart hands|finger heart|ok sign|middle finger|rock on|double v|paw pose|claw pose|shushing|beckon|gun gesture|wave|waving|gesture)\b", r"(比耶|比心|点赞|敬礼|指|指向|招手|挥手|手势|嘘|爪姿)")),
        ("举手抱臂与叉腰", mp(r"\b(arms? up|hands? up|raised|crossed arms|behind head|behind back|on hip|on hips|akimbo|stretch|stretching|reaching)\b", r"(举手|抱臂|抱胸|叉腰|背手|伸手|抬手|双臂)")),
        ("手触身体与托腮", mp(r"\b(on chest|on face|on cheek|on chin|on lap|on waist|on stomach|on thighs|on head|on neck|covering|cupping|touching|holding own)\b", r"(托腮|摸脸|捂|胸前|颈|扶|抚摸|贴脸)")),
        ("其他手部姿态", lambda t, z: True),
    ],
    ("动作与姿势", "腿部与脚部动作"): [
        ("走跑跳与舞蹈", mp(r"\b(walk|walking|run|running|sprint|jog|jump|jumping|leap|hop|skip|dance|dancing|step|stepping|stride)\b", r"(走|跑|跳|舞|跳舞|迈步|跨步)")),
        ("抬腿劈叉与跷腿", mp(r"\b(leg up|legs up|leg lift|split|splits|high kick|kick|kicking|crossed legs|spread legs|legs apart|stand on one leg)\b", r"(抬腿|劈叉|踢|跷二郎腿|翘腿|张开腿|分腿|单腿)")),
        ("脚部与膝部姿势", lambda t, z: True),
    ],
    ("动作与姿势", "手持物品动作"): [
        ("手持武器与工具", mp(r"\b(sword|katana|blade|dagger|knife|spear|lance|axe|scythe|hammer|bow|arrow|gun|pistol|rifle|shotgun|weapon|shield|staff|wand|rod|whip|tool|wrench|brush|broom|mop|scissors|key|torch|lantern|flashlight|umbrella|parasol|fan)\b", r"(剑|刀|枪|矛|斧|镰|锤|弓|箭|武器|盾|法杖|魔杖|工具|扫把|剪刀|钥匙|灯笼|伞|扇)")),
        ("手持食物与饮品", mp(r"\b(food|cake|bread|cookie|candy|chocolate|ice cream|apple|fruit|pizza|burger|ramen|noodle|rice|bento|sandwich|drink|cup|mug|glass|bottle|can|tea|coffee|beer|wine|sake|spoon|fork|chopsticks|plate|bowl|lollipop|pocky|cigarette|cigar|pipe)\b", r"(食|蛋糕|面包|饼干|糖|巧克力|冰淇淋|苹果|水果|披萨|汉堡|拉面|茶|咖啡|酒|杯|瓶|罐|勺|叉|筷|盘|碗|棒棒糖|烟|雪茄)")),
        ("手持设备书籍与乐器", mp(r"\b(phone|smartphone|camera|tablet|laptop|controller|gamepad|book|paper|letter|scroll|card|map|pen|pencil|brush|notebook|magazine|newspaper|guitar|violin|mic|microphone|instrument|flute|drum|money|cash|coin|ticket|mirror|photo|poster)\b", r"(手机|相机|手柄|书|纸|信|卷轴|卡|地图|笔|杂志|报纸|吉他|小提琴|麦克风|乐器|钱|票|镜|照片)")),
        ("手持衣物饰品与花朵", mp(r"\b(flower|rose|bouquet|petal|leaf|plant|plush|plushie|doll|toy|hat|cap|helmet|mask|glasses|bag|purse|box|gift|ribbon|bell|balloon|ball|clothes|dress|skirt|shirt|panties|bra|bikini|swimsuit|shoes?|boots?|towel|pillow|blanket|unworn|own)\b", r"(花|玫瑰|花束|叶|植物|毛绒|玩偶|娃娃|帽|面具|眼镜|包|盒|礼物|丝带|球|衣|裙|鞋|毛巾|枕)")),
        ("手持其他物品", lambda t, z: True),
    ],
    ("动作与姿势", "衣物拉扯与日常动作"): [
        ("掀裙拉衣与脱衣", mp(r"\b(lift|lifting|pull|pulling|tug|tugging|undress|undressing|untie|unzip|unbutton|adjust|adjusting|skirt|shirt|clothes|bikini|panties|bra|swimsuit|dress|strap|collar|sock|thighhigh)\b", r"(掀|撩|拉|拽|脱|解开|整理|调整|裙|衣|泳衣|内裤|胸罩|袜)")),
        ("吃喝与抽烟", mp(r"\b(eat|eating|drink|drinking|sip|sipping|chew|bite|biting|lick|licking|smoke|smoking|pour|pouring|cook|cooking|feed)\b", r"(吃|喝|饮|咬|舔|抽烟|倒|烹饪|喂)")),
        ("读写绘画与日常动作", mp(r"\b(read|reading|write|writing|typing|draw|drawing|paint|painting|brush|brushing|comb|combing|wipe|wiping|wash|cleaning|sweep|sleep|study|work)\b", r"(读|写|打字|画|涂|梳|擦|洗|扫|睡|学习|工作)")),
        ("抓捏揉拉与互动动作", lambda t, z: True),
    ],
    ("动作与姿势", "双人与群体互动"): [
        ("拥抱与牵手", mp(r"\b(hug|hugging|cuddle|embrace|hold hands|holding hands|interlocked|arm in arm)\b", r"(拥抱|抱|牵手|挽手|依偎)")),
        ("亲吻与贴近", mp(r"\b(kiss|kissing|licking|whisper|cheek|nuzzle|forehead|neck|imminent kiss)\b", r"(亲吻|吻|舔|耳语|贴脸|蹭)")),
        ("背抱公主抱与膝枕", mp(r"\b(carry|carrying|bridal|piggyback|shoulder ride|lap pillow|headpat|petting|patting|grooming|feeding|kabedon|leaning on)\b", r"(公主抱|背着|骑肩|膝枕|摸头|喂食|壁咚|倚靠)")),
        ("战斗打闹与其他互动", lambda t, z: True),
    ],

    # ---------- 表情与五官 ----------
    ("表情与五官", "嘴部牙齿与舌头"): [
        ("舌头与唾液", mp(r"\b(tongue|saliva|drool|lick|licking|blep|mlem|split tongue|long tongue)\b", r"(舌|口水|唾液|舔|吐舌)")),
        ("牙齿与虎牙", mp(r"\b(teeth|tooth|fang|fangs|snaggletooth|canine|buck teeth|shark teeth|braces|missing tooth|bite|biting|grin)\b", r"(牙|虎牙|尖牙|齿|咬|露齿)")),
        ("张嘴闭嘴与唇形", mp(r"\b(open mouth|closed mouth|parted lips|lips|lipstick|wide mouth|triangle mouth|cat mouth|omega|wavy mouth|dot mouth|sideways mouth|pucker|kiss|whistle|yawn|mouth)\b", r"(张嘴|闭嘴|嘴唇|唇|猫嘴|嘴型|口红|哈欠|嘟)")),
        ("脸颊鼓脸与嘴部动作", lambda t, z: True),
    ],
    ("表情与五官", "眉眼状态与面部细节"): [
        ("闭眼半闭眼与眨眼", mp(r"\b(closed eyes|half-closed|wink|winking|blink|blinking|squint|narrowed|one eye closed|sleeping)\b", r"(闭眼|半闭|眨眼|眯眼|单眼闭)")),
        ("眉毛与眼神", mp(r"\b(eyebrow|eyebrows|gaze|stare|glare|eye contact|rolling eyes|cross-eyed|wide-eyed|wide eyes|empty eyes|hollow)\b", r"(眉|眼神|凝视|瞪|翻白眼|斜眼|睁大|空洞)")),
        ("妆容口红与眼影", mp(r"\b(makeup|lipstick|eyeshadow|eyeliner|blush|mascara|foundation|cosmetic|glitter)\b", r"(妆|口红|眼影|眼线|腮红|睫毛膏)")),
        ("面部印记与遮面", lambda t, z: True),
    ],

    # ---------- 镜头与光影 ----------
    ("镜头与光影", "光影与色彩氛围"): [
        ("发光与辉光", mp(r"\b(glow|glowing|shine|shining|bright|radiance|bloom|flare|lens flare|aura|sparkle)\b", r"(发光|辉光|光晕|眩光|闪|亮)")),
        ("自然光与逆光", mp(r"\b(sunlight|sunbeam|god rays|daylight|moonlight|dappled|backlight|backlit|rim light|morning|golden hour|window light)\b", r"(日光|阳光|月光|逆光|轮廓光|光束|自然光)")),
        ("阴影与反光", mp(r"\b(shadow|shadows|dark|dim|chiaroscuro|shade|shaded|reflection|reflections|caustics|glossy|shiny)\b", r"(阴影|影|暗|明暗|反光|倒影|折射)")),
        ("霓虹与特殊光效", lambda t, z: True),
    ],

    # ---------- 场景与自然 ----------
    ("场景与自然", "室内空间与房间"): [
        ("卧室客厅与家居房间", mp(r"\b(bedroom|living room|dining room|kitchen|bathroom|shower|restroom|toilet|hallway|corridor|stairs|stairway|basement|attic|garage|closet|wardrobe|apartment|dorm|hotel|inn|motel|room|interior)\b", r"(卧室|客厅|餐厅|厨房|浴室|卫生间|厕所|走廊|楼梯|地下室|阁楼|衣帽间|公寓|宿舍|酒店|旅馆|房间)")),
        ("教室图书馆与校园", mp(r"\b(classroom|library|school|hall|gym|dojo|infirmary|laboratory|lab|office|studio|workshop)\b", r"(教室|图书馆|学校|体育馆|道场|医务室|实验室|办公室|工作室)")),
        ("店铺咖啡厅与酒吧", mp(r"\b(cafe|coffee|restaurant|diner|bar|pub|tavern|store|shop|mall|supermarket|market|bakery|bookstore|pharmacy|salon|club|nightclub|arcade|casino|bowling)\b", r"(咖啡|餐馆|酒吧|酒馆|商店|商场|超市|市场|面包店|书店|夜店|游戏厅|赌场)")),
        ("建筑构件（门窗墙地板）", mp(r"\b(wall|floor|door|window|curtain|ceiling|pillar|column|arch|tile|carpet|rug|tatami|shoji|fusuma|fireplace|chimney|gate|elevator|escalator)\b", r"(墙|地板|门|窗|窗帘|天花板|柱|瓷砖|地毯|榻榻米|障子|拉门|壁炉|电梯)")),
        ("教堂神社与公共场馆", lambda t, z: True),
    ],
    ("场景与自然", "室外街道与建筑"): [
        ("城市街道与广场", mp(r"\b(city|cityscape|metropolis|downtown|suburb|street|road|alley|sidewalk|crosswalk|intersection|highway|plaza|square|urban|skyline|market|station|airport)\b", r"(城市|都市|街道|马路|小巷|人行道|斑马线|路口|广场|天际线|车站|机场)")),
        ("城堡高塔与废墟", mp(r"\b(castle|fortress|citadel|palace|tower|spire|skyscraper|ruin|ruins|wreck|dungeon|mansion|villa)\b", r"(城堡|要塞|宫殿|高塔|摩天大楼|废墟|豪宅|别墅)")),
        ("房屋庭院与桥", mp(r"\b(house|home|cottage|cabin|hut|village|town|bridge|overpass|dam|pier|dock|harbor|port|lighthouse|windmill|fountain|courtyard|patio|terrace|balcony|rooftop|roof)\b", r"(房子|小屋|村|小镇|桥|码头|港口|灯塔|风车|喷泉|庭院|露台|阳台|屋顶|天台)")),
        ("神社鸟居与公园学校", lambda t, z: True),
    ],
    ("场景与自然", "自然地貌与水域"): [
        ("海洋海滩与波浪", mp(r"\b(ocean|sea|bay|gulf|lagoon|coast|coastline|shore|shoreline|beach|seaside|wave|waves|tide|surf|foam|underwater|seabed|reef|coral|kelp|island)\b", r"(海|海洋|海湾|海岸|海滩|浪|海浪|水下|珊瑚|岛)")),
        ("湖泊河流与瀑布", mp(r"\b(lake|pond|pool|puddle|marsh|swamp|wetland|river|stream|creek|brook|canal|waterfall|cascade|spring|hot spring|water|ripple|splash)\b", r"(湖|池塘|水坑|沼泽|河|溪|运河|瀑布|泉|温泉|水|波纹)")),
        ("山脉岩石与峡谷", mp(r"\b(mountain|mountains|hill|hills|peak|ridge|cliff|canyon|gorge|ravine|valley|rock|rocks|boulder|pebble|stone|gravel|cave|cavern|volcano|lava|magma|crater)\b", r"(山|丘陵|悬崖|峡谷|山谷|岩|石|洞穴|火山|岩浆)")),
        ("冰雪冰川与沙漠", mp(r"\b(ice|glacier|iceberg|frost|snow|snowfield|arctic|antarctic|desert|dune|oasis|sand|sandy)\b", r"(冰|冰川|霜|雪|沙漠|沙丘|绿洲|沙)")),
        ("森林草原与自然景观", lambda t, z: True),
    ],
    ("场景与自然", "天空天气与时间"): [
        ("月亮星空与银河", mp(r"\b(moon|crescent|full moon|eclipse|star|stars|starry|constellation|milky way|galaxy|nebula|cosmos|space|outer space|planet|earth|meteor|comet|aurora)\b", r"(月|新月|满月|月食|星|星空|银河|星云|宇宙|太空|星球|流星|彗星|极光)")),
        ("日出日落与早晚时间", mp(r"\b(sun|sunrise|sunset|dawn|dusk|twilight|evening|afternoon|morning|noon|midday|midnight|day|daytime|night|nighttime|golden hour|blue hour)\b", r"(太阳|日出|日落|黎明|黄昏|暮光|清晨|中午|傍晚|夜晚|深夜|白天)")),
        ("雨雪雷电与雾", mp(r"\b(rain|rainy|drizzle|downpour|storm|thunder|lightning|hail|sleet|snow|snowy|snowfall|blizzard|flurry|wind|windy|breeze|gust|tornado|hurricane|typhoon|fog|foggy|mist|misty|haze|hazy|smog|steam|dew|weather)\b", r"(雨|暴雨|雷|闪电|暴风|雪|暴雪|风|雾|薄雾|霾|露|天气)")),
        ("蓝天白云与晴空", lambda t, z: True),
    ],
    ("场景与自然", "花草树木与植物"): [
        ("玫瑰樱花与常见花朵", mp(r"\b(rose|roses|sakura|cherry blossom|lily|lilies|lotus|tulip|sunflower|daisy|dandelion|lavender|orchid|iris|peony|chrysanthemum|poppy|camellia|hibiscus|hydrangea|wisteria|plum blossom|peach blossom|jasmine|marigold|carnation|daffodil)\b", r"(玫瑰|樱花|百合|莲|荷花|郁金香|向日葵|雏菊|蒲公英|薰衣草|兰花|牡丹|菊花|山茶|绣球|紫藤|梅花|桃花|茉莉)")),
        ("花瓣花束与花纹", mp(r"\b(flower|flowers|floral|blossom|bloom|petal|petals|bouquet|garland|wreath|print|pattern)\b", r"(花|花瓣|花束|花环|印花|花纹)")),
        ("树木森林与树叶", mp(r"\b(tree|trees|pine|oak|maple|birch|willow|palm|bamboo|cypress|cedar|elm|forest|woods|woodland|jungle|rainforest|grove|orchard|branch|branches|bough|twig|trunk|bark|root|roots|leaf|leaves|foliage|canopy|stump|log)\b", r"(树|松|枫|柳|棕榈|竹|森林|树林|丛林|树枝|树干|树皮|树根|叶|落叶)")),
        ("草地藤蔓蘑菇与其他植物", lambda t, z: True),
    ],
    ("场景与自然", "徽章纹章与作品场景"): [
        ("徽章与纹章", mp(r"\b(emblem|crest|insignia|logo|flag|banner|coat of arms|sigil|monogram)\b", r"(徽章|纹章|标志|旗帜|校徽|军徽)")),
        ("季节节日与作品场景", lambda t, z: True),
    ],

    # ---------- 物品与道具 ----------
    ("物品与道具", "冷兵器与热武器"): [
        ("剑与刀", mp(r"\b(sword|katana|blade|saber|sabre|rapier|scimitar|claymore|greatsword|broadsword|longsword|shortsword|dagger|knife|kunai|dirk|stiletto|bayonet|lightsaber)\b", r"(剑|刀|太刀|武士刀|大剑|巨剑|短剑|匕首|苦无|光剑)")),
        ("长矛斧镰与钝器", mp(r"\b(axe|battleaxe|hatchet|tomahawk|halberd|spear|lance|pike|polearm|glaive|naginata|trident|scythe|sickle|hammer|warhammer|mace|flail|morningstar|club|bat|baseball bat|whip)\b", r"(斧|战斧|戟|长矛|枪矛|长柄|薙刀|三叉戟|镰|锤|战锤|狼牙棒|鞭)")),
        ("弓箭与法杖魔杖", mp(r"\b(bow|longbow|crossbow|arrow|quiver|boomerang|chakram|slingshot|staff|rod|wand|scepter|shuriken)\b", r"(弓|弩|箭|回旋镖|法杖|魔杖|权杖|手里剑)")),
        ("枪械（手枪/步枪/狙击）", mp(r"\b(gun|firearm|pistol|revolver|handgun|rifle|assault rifle|sniper|shotgun|smg|submachine|machine gun|minigun|gatling|blaster|laser|railgun)\b", r"(手枪|左轮|步枪|狙击|霰弹|冲锋枪|机枪|加特林|枪|激光)")),
        ("重武器炸弹与弹药", mp(r"\b(cannon|artillery|mortar|bazooka|rocket|launcher|grenade|bomb|mine|dynamite|c4|explosive|missile|torpedo|nuke|bullet|ammo|ammunition|magazine|cartridge|turret)\b", r"(炮|大炮|火炮|火箭筒|手雷|炸弹|地雷|导弹|鱼雷|子弹|弹药|弹匣)")),
        ("盾牌护具与武器配件", lambda t, z: True),
    ],
    ("物品与道具", "食物与饮品"): [
        ("甜点蛋糕与糖果", mp(r"\b(dessert|sweet|candy|chocolate|cake|cupcake|cheesecake|shortcake|pie|tart|pastry|croissant|muffin|donut|doughnut|cookie|biscuit|cracker|brownie|macaron|waffle|pancake|crepe|ice cream|gelato|sorbet|pudding|jelly|custard|parfait|sundae|popsicle|shaved ice|dango|mochi|taiyaki|dorayaki|pocky|marshmallow)\b", r"(甜点|糖|巧克力|蛋糕|派|挞|牛角包|甜甜圈|饼干|马卡龙|华夫|松饼|可丽饼|冰淇淋|布丁|果冻|圣代|雪糕|刨冰|团子|麻薯|百奇)")),
        ("水果与蔬菜", mp(r"\b(fruit|apple|banana|orange|lemon|lime|strawberry|blueberry|raspberry|blackberry|cherry|peach|plum|pear|grape|watermelon|melon|pineapple|mango|kiwi|coconut|avocado|fig|pomegranate|lychee|berry|vegetable|carrot|potato|tomato|onion|garlic|pepper|chili|corn|broccoli|cabbage|lettuce|cucumber|pumpkin|eggplant|mushroom|bean|pea)\b", r"(水果|苹果|香蕉|橙子|柠檬|草莓|蓝莓|樱桃|桃|梨|葡萄|西瓜|菠萝|芒果|椰子|浆果|蔬菜|萝卜|土豆|番茄|洋葱|辣椒|玉米|南瓜|茄子|蘑菇)")),
        ("主食与正餐", mp(r"\b(bread|toast|bun|bagel|baguette|sandwich|burger|hamburger|hotdog|pizza|pasta|spaghetti|noodle|ramen|udon|soba|pho|curry|rice|onigiri|sushi|sashimi|maki|tempura|bento|dumpling|gyoza|baozi|soup|stew|salad|steak|meat|beef|pork|chicken|bacon|sausage|ham|egg|cheese|fries|chips|popcorn|food|meal|dish)\b", r"(面包|吐司|三明治|汉堡|热狗|披萨|意面|面条|拉面|乌冬|咖喱|米饭|饭团|寿司|刺身|天妇罗|便当|饺子|包子|汤|沙拉|牛排|肉|培根|香肠|火腿|蛋|奶酪|芝士|薯条|主食|食物)")),
        ("茶咖啡与酒精饮品", mp(r"\b(drink|beverage|juice|milk|milkshake|smoothie|tea|matcha|boba|bubble tea|coffee|espresso|latte|cappuccino|cocoa|soda|cola|lemonade|beer|ale|wine|champagne|sake|whiskey|vodka|rum|gin|tequila|cocktail|martini|alcohol|booze)\b", r"(饮料|饮品|果汁|牛奶|奶昔|茶|抹茶|奶茶|咖啡|拿铁|可可|汽水|可乐|啤酒|红酒|香槟|清酒|威士忌|鸡尾酒|酒)")),
        ("杯瓶碗盘与餐具", lambda t, z: True),
    ],
    ("物品与道具", "家具与寝具"): [
        ("床枕头与被褥", mp(r"\b(bed|bunk bed|crib|cradle|cot|hammock|mattress|pillow|cushion|bolster|blanket|duvet|quilt|comforter|sheet|bedspread|futon|kotatsu)\b", r"(床|枕头|抱枕|靠垫|毯|被|床单|被炉|寝具)")),
        ("桌椅沙发与王座", mp(r"\b(sofa|couch|loveseat|armchair|chair|stool|bench|throne|recliner|beanbag|rocking chair|wheelchair|desk|table|counter|podium|pedestal)\b", r"(沙发|椅|凳|长椅|王座|轮椅|桌|吧台)")),
        ("灯具蜡烛与镜钟", mp(r"\b(lamp|chandelier|sconce|lantern|candle|candlestick|candelabra|clock|alarm clock|mirror|vanity)\b", r"(灯|吊灯|台灯|灯笼|蜡烛|烛台|钟|闹钟|镜|梳妆台)")),
        ("箱笼柜架与杂项家具", lambda t, z: True),
    ],
    ("物品与道具", "电子设备与书籍文具"): [
        ("手机电脑与屏幕", mp(r"\b(phone|smartphone|cellphone|iphone|android|tablet|ipad|laptop|computer|pc|desktop|monitor|screen|display|keyboard|mouse|mousepad|webcam|printer|scanner|router|usb|hard drive|ssd|cpu|gpu|chip|circuit|wire|cable|charger|battery)\b", r"(手机|平板|电脑|笔记本|显示器|屏幕|键盘|鼠标|打印机|U盘|硬盘|电路|电线|电池|充电)")),
        ("相机游戏机与影音", mp(r"\b(camera|dslr|lens|tripod|film|projector|remote|controller|gamepad|joystick|console|switch|playstation|xbox|arcade|vr|headphones|earphones|speaker|microphone|radio|cassette|cd|dvd|vinyl|record|turntable|mp3|ipod|drone|gadget|machine)\b", r"(相机|镜头|三脚架|投影|遥控|手柄|游戏机|耳机|音箱|麦克风|收音机|磁带|唱片|光盘|无人机|机器)")),
        ("书籍杂志与纸信", mp(r"\b(book|books|novel|manga|comic|magazine|newspaper|journal|diary|notepad|sketchbook|ledger|binder|folder|file|document|paper|letter|envelope|postcard|scroll|parchment|blueprint|map|atlas|menu|calendar)\b", r"(书|小说|杂志|报纸|日记|本子|文件|纸|信|信封|明信片|卷轴|地图|菜单|日历)")),
        ("卡片海报与照片", mp(r"\b(card|greeting card|business card|id|passport|ticket|receipt|poster|flyer|brochure|photo|sticker|stamp|cover)\b", r"(卡|卡片|护照|票|海报|传单|照片|贴纸|邮票|封面)")),
        ("文具钱币与其他", lambda t, z: True),
    ],
    ("物品与道具", "交通工具与机械"): [
        ("汽车摩托与自行车", mp(r"\b(car|cars|auto|sedan|coupe|suv|van|truck|pickup|lorry|bus|coach|taxi|cab|limo|ambulance|fire truck|police car|jeep|buggy|kart|race car|sports car|motorcycle|motorbike|scooter|moped|bicycle|bike|trike|tricycle|unicycle|carriage|wagon|cart|toyota|honda|nissan|mazda|subaru|ford|bmw|mercedes|audi|porsche|ferrari|lamborghini)\b", r"(汽车|车|轿车|跑车|货车|卡车|巴士|公交|出租车|救护车|消防车|警车|吉普|摩托|踏板车|自行车|单车|三轮车|马车|推车)")),
        ("坦克装甲与军用载具", mp(r"\b(tank|armored|apc|ifv|half-track|artillery|panzer|humvee)\b", r"(坦克|装甲车|军用|战车)")),
        ("船舰与潜艇", mp(r"\b(ship|boat|vessel|yacht|sailboat|canoe|kayak|rowboat|raft|ferry|liner|cruise|destroyer|cruiser|battleship|carrier|aircraft carrier|submarine|frigate|corvette|gunboat|hovercraft|jet ski|speedboat|dinghy|gondola|pirate ship)\b", r"(船|帆船|游艇|皮划艇|独木舟|渡轮|驱逐舰|巡洋舰|战列舰|航母|潜艇|快艇)")),
        ("飞机火箭与飞行器", mp(r"\b(airplane|plane|aircraft|jet|fighter|bomber|biplane|glider|helicopter|blimp|airship|zeppelin|hot air balloon|uav|rocket|spaceship|spacecraft|shuttle|satellite|probe|rover|ufo)\b", r"(飞机|客机|战斗机|轰炸机|直升机|滑翔机|飞艇|热气球|火箭|飞船|航天器|卫星|UFO)")),
        ("齿轮机械与机甲", lambda t, z: True),
    ],
    ("物品与道具", "日用器物与其他道具"): [
        ("旗帜与标语", mp(r"\b(flag|banner|pennant|standard)\b", r"(旗|旗帜|横幅)")),
        ("伞与雨具", mp(r"\b(umbrella|parasol|raincoat)\b", r"(伞|阳伞|雨具)")),
        ("绳链棒杆与工具", mp(r"\b(rope|cord|chain|wire|stick|rod|baton|pole|staff|hook|nail|screw|key|lock|switch|wrench|drill|saw|pliers|tongs|bucket|basket|jar|pot|pan|kettle)\b", r"(绳|链|线|棒|棍|杆|钩|钥匙|锁|开关|工具|钳|桶|篮|壶|锅)")),
        ("作品专属道具与其他", lambda t, z: True),
    ],

    # ---------- 动物与生物 ----------
    ("动物与生物", "猫狗与陆生动物"): [
        ("动物玩偶与动物花纹", mp(r"\b(stuffed|plush|plushie|toy|doll|print|pattern|cosplay|costume)\b", r"(玩偶|毛绒|公仔|印花|花纹|cosplay)")),
        ("猫科（猫/虎/狮）", mp(r"\b(cat|cats|kitten|kitty|feline|calico|tabby|siamese|persian|lion|tiger|leopard|jaguar|cheetah|panther|cougar|puma|lynx|bobcat|ocelot|caracal|serval)\b", r"(猫|狮|虎|豹|猞猁|猫科)")),
        ("犬科（狗/狼/狐）", mp(r"\b(dog|dogs|puppy|pup|canine|shiba|corgi|husky|retriever|shepherd|bulldog|poodle|beagle|dachshund|chihuahua|pug|pomeranian|samoyed|akita|hound|terrier|wolf|wolves|fox|foxes|kitsune|coyote|jackal|hyena)\b", r"(狗|犬|柴犬|柯基|哈士奇|金毛|牧羊犬|泰迪|狼|狐|豺|鬣狗)")),
        ("兔鼠与小型宠物", mp(r"\b(rabbit|bunny|hare|pika|mouse|mice|rat|hamster|gerbil|guinea pig|chinchilla|squirrel|chipmunk|beaver|hedgehog|raccoon|otter|ferret|weasel|mink|skunk|meerkat|koala|red panda)\b", r"(兔|鼠|仓鼠|豚鼠|龙猫|松鼠|花栗鼠|刺猬|浣熊|水獭|雪貂|小熊猫|考拉)")),
        ("马牛羊熊与大型动物", lambda t, z: True),
    ],
    ("动物与生物", "水生生物与昆虫"): [
        ("鱼类与海洋哺乳", mp(r"\b(fish|goldfish|koi|salmon|tuna|trout|carp|catfish|eel|angelfish|clownfish|pufferfish|shark|ray|manta|stingray|whale|orca|dolphin|porpoise|seal|sea lion|walrus|manatee|narwhal|beluga)\b", r"(鱼|金鱼|锦鲤|鲨|鳐|鲸|海豚|海豹|海狮|海象)")),
        ("章鱼水母与贝蟹", mp(r"\b(octopus|squid|cuttlefish|nautilus|jellyfish|medusa|anemone|coral|sponge|starfish|urchin|sea cucumber|crab|lobster|shrimp|prawn|crayfish|clam|oyster|mussel|scallop|snail|slug|conch|shell|seashell)\b", r"(章鱼|乌贼|鱿鱼|水母|珊瑚|海星|海胆|海参|蟹|龙虾|虾|贝|蜗牛|海螺)")),
        ("蛇蛙龟与爬行两栖", mp(r"\b(turtle|sea turtle|tortoise|frog|toad|tadpole|salamander|newt|axolotl|crocodile|alligator|snake|serpent|python|cobra|viper|boa|lizard|gecko|iguana|chameleon|komodo)\b", r"(龟|青蛙|蟾蜍|蝌蚪|蝾螈|鳄鱼|蛇|蜥蜴|变色龙|壁虎)")),
        ("蝴蝶蜜蜂与昆虫蜘蛛", lambda t, z: True),
    ],
    ("动物与生物", "幻想生物与宝可梦"): [
        ("龙与巨兽", mp(r"\b(dragon|drake|wyvern|wyrm|hydra|kaiju|godzilla|dinosaur|t-rex|raptor|behemoth|bahamut|leviathan)\b", r"(龙|飞龙|恐龙|巨兽|怪兽)")),
        ("宝可梦与数码宝贝", mp(r"\b(pokemon|digimon|pikachu|eevee|charizard|mewtwo|bulbasaur|squirtle|gengar|lucario|gardevoir|snorlax|meowth|psyduck|jigglypuff|ditto|poke ball|pokeball)\b", r"(宝可梦|口袋妖怪|数码宝贝|皮卡丘|精灵球)")),
        ("史莱姆妖怪与鬼怪", mp(r"\b(slime|ghost|phantom|specter|wraith|banshee|lich|skeleton|zombie|ghoul|mummy|vampire|werewolf|youkai|yokai|kami|kappa|oni|tengu|kitsune|mimic)\b", r"(史莱姆|幽灵|鬼|亡灵|骷髅|僵尸|木乃伊|吸血鬼|狼人|妖怪|河童)")),
        ("其他幻想生物", lambda t, z: True),
    ],

    # ---------- 成人与亲密 ----------
    ("成人与亲密", "私密部位与体液"): [
        ("男性私密部位", mp(r"\b(penis|dick|cock|phallus|penis shaft|glans|foreskin|testicle|testicles|ballsack|scrotum|erection|flaccid|bulge)\b", r"(阴茎|肉棒|龟头|包皮|睾丸|蛋蛋|勃起|鸡巴|阳具)")),
        ("女性私密部位与阴毛", mp(r"\b(pussy|vagina|vulva|labia|clitoris|clit|cunt|cameltoe|pubic|pubes|pubic hair|anus|asshole|butthole|rectum|perineum|genital|genitalia|crotchless)\b", r"(阴部|阴道|外阴|阴唇|阴蒂|小穴|私处|阴毛|肛门|后庭|屁眼|骆驼趾|生殖器)")),
        ("乳头与乳晕细节", mp(r"\b(nipple|nipples|areola|areolae|inverted nipple|puffy nipple|long nipple)\b", r"(乳头|乳晕|露点|凸点)")),
        ("避孕套与私密配件", mp(r"\b(condom|used condom|lubricant|lotion|crotch|dildo|plug)\b", r"(避孕套|安全套|润滑)")),
        ("体液与分泌物", lambda t, z: True),
    ],
    ("成人与亲密", "亲密行为与体位"): [
        ("捆绑束缚与SM", mp(r"\b(bondage|bdsm|shibari|kinbaku|tied up|ball gag|gag|spank|spanking|femdom|maledom|pet play|chastity|collar|leash|whip|restrained|handcuffs|blindfold|sexual abuse|rape|molest)\b", r"(束缚|捆绑|SM|调教|贞操|手铐|打屁股|项圈|鞭打|强奸|性虐待|猥亵)")),
        ("口交手交足交与乳交", mp(r"\b(oral sex|fellatio|irrumatio|cunnilingus|anilingus|rimjob|blowjob|deepthroat|handjob|footjob|titfuck|paizuri|thighjob|buttjob|breast sucking|nipple lick|nipple tweak|grabbing breasts|breast grab|squeezing breasts|groping|fondling|french kiss|tongue kiss)\b", r"(口交|深喉|手交|足交|乳交|腿交|素股|袭胸|揉胸|吸奶|舌吻|爱抚)")),
        ("自慰与指交", mp(r"\b(masturbat|jerk off|fingering|fisting|object insertion|dildo|vibrator|sex toy|butt plug|hitachi|fleshlight|onahole)\b", r"(自慰|手淫|指交|假阳具|跳蛋|振动棒|肛塞|情趣用品)")),
        ("射精与事后状态", mp(r"\b(cum|cumshot|creampie|bukkake|gokkun|facial cumshot|ejaculat|orgasm|ahegao|torogao|fucked silly|squirt|after sex|impregnat|breeding)\b", r"(射精|内射|颜射|口爆|吞精|高潮|潮吹|阿黑颜|事后|受孕)")),
        ("暗示即将与多人场景", mp(r"\b(implied|imminent|group sex|gangbang|threesome|foursome|orgy|double penetration|teamwork \(sexual\)|tentacle|bestiality|peeping|voyeur|exhibitionism)\b", r"(暗示|即将|群交|3P|轮奸|触手|偷窥|露出)")),
        ("正入后入与常见体位", lambda t, z: True),
    ],

    # ---------- 其他通用 ----------
    ("其他通用", "作品角色形态与再临"): [
        ("Fate / FGO 相关", mp(r"\b(fate|grand order|fgo|ascension)\b", r"(Fate|再临)")),
        ("明日方舟 / 原神 / 档案 / 碧蓝", mp(r"\b(arknights|genshin|blue archive|azur lane|nikke|honkai|kancolle|idolmaster|project sekai|splatoon|kirby)\b", r"(明日方舟|原神|蔚蓝档案|碧蓝航线|妮姬|崩坏|星穹铁道|舰队|偶像大师|喷射战士)")),
        ("其他游戏与动漫形态", lambda t, z: True),
    ],
}

# Add 6 balanced alpha buckets for 其他通用 generic fallback
GENERIC_ALPHA_RANGES = [
    ("通用词（A–C）", "a", "c"),
    ("通用词（D–G）", "d", "g"),
    ("通用词（H–K）", "h", "k"),
    ("通用词（L–O）", "l", "o"),
    ("通用词（P–S）", "p", "s"),
    ("通用词（T–Z与其他）", "t", "z"),
]
