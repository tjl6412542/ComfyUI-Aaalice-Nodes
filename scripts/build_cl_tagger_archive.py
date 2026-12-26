"""Build a portable Aaalice v2 archive without accessing a running ComfyUI or database."""

import argparse
import csv
import json
import re
import uuid
import zipfile
from pathlib import Path

COLORS = {
    "镜头与光影": "#2563EB",
    "动作与姿势": "#0D9488",
    "发型与眼睛": "#9333EA",
    "服装与穿搭": "#DB2777",
    "配饰与细节": "#D97706",
    "人物与数量": "#0891B2",
    "表情与五官": "#D97706",
    "场景与自然": "#059669",
    "画风与媒介": "#7C3AED",
    "动物与生物": "#65A30D",
    "物品与道具": "#0284C7",
    "文字与符号": "#4F46E5",
    "造型与特征": "#DB2777",
    "其他通用": "#0D9488",
    "角色": "#9333EA",
    "作品与系列": "#2563EB",
    "图像信息": "#0891B2",
    "画质": "#D97706",
    "内容分级": "#EA580C",
}
LETTERS = ["A–C", "D–F", "G–I", "J–L", "M–O", "P–R", "S–U", "V–Z", "数字与符号"]
RULES = [
    (
        "人物与数量",
        (
            "^(?:[0-9]+\\+?(?:girls?|boys?|others?|people)|solo|solo focus|multiple girls|multiple boys|no "
            "humans|group|crowd|family|couple|twins|siblings|mother and daughter|father and daughter|father and "
            "son|mother and son|portrait of a person|everyone|male focus|female focus)$"
        ),
    ),
    (
        "镜头与光影",
        (
            "\\b(?:angle|view|lighting|light|lights|glow|glowing|shadow|shadows|flare|backlighting|bokeh|composition|camera|shot|perspective|foreground|background|focus|blurry|blur|reflection|silhouette|close-up|close "
            "up|pov|framing|panorama|panoramic|portrait|full body|upper body|lower body|depth of "
            "field|fisheye|cropped|from (?:above|below|side|behind)|looking at viewer|wide "
            "angle|sunlight|sunbeam|lens|rimlight|spotlight|foreshortening)\\b"
        ),
    ),
    (
        "动作与姿势",
        (
            "\\b(?:holding|grabbing|hugging|standing|sitting|lying|walking|waving|kneeling|squatting|crouching|leaning|jumping|swimming|dancing|singing|running|smoking|floating|flying|looking|turning|facing|stretching|carrying|lifting|reaching|reclining|resting|crossed|pose|pointing|eating|drinking|sleeping|reading|writing|riding|pulling|salute|bent "
            "over|bending|playing|taking|touching|hand on|hands on|hand up|arm up|arms up|raised|leg up|peace "
            "sign|v sign|gesturing|fighting|casting|kicking|punching|balancing)\\b"
        ),
    ),
    (
        "配饰与细节",
        (
            "\\b(?:hair ornament|hairclip|hair ribbon|hair flower|hair "
            "bow|hairband|headband|hat|capelet|earrings?|jewelry|pendant|necklace|ring|ribbon|bowtie|necktie|tie|choker|glasses|sunglasses|eyewear|bracelet|belt|bag|handbag|backpack|watch|scarf|mask|hairpin|crown|headdress|brooch|veil|cap|beret|goggles|nails|fingernails|piercing|headphones|earphones|bandana|armband|detached "
            "collar)\\b"
        ),
    ),
    (
        "发型与眼睛",
        (
            "\\b(?:hair|hairstyle|bangs|braids?|ponytails?|twintails?|bun|buns|locks|bob "
            "cut|ahoge|sidelocks|eyes?|iris|irises|pupils?|eyelashes|eyebrows|heterochromia|eyeliner|eyepatch|haircut|highlights|eyesight)\\b"
        ),
    ),
    (
        "服装与穿搭",
        (
            "\\b(?:dress|skirt|uniform|outfit|costume|shirt|sweater|coat|gloves?|boots?|socks?|stockings?|tights|pantyhose|thighhighs|footwear|shoes?|heels|jacket|clothing|suit|sleeves?|sleeveless|pants|trousers|shorts|jeans|top|apron|gown|hoodie|kimono|swimsuit|armor|cape|cloak|fabric|robe|sash|jumpsuit|shawl|scarf|hood|pantsuit|blouse|collar|underwear|latex|leather|bikini|pajamas|corset|yukata|leotard|serafuku|sailor "
            "collar|frills|lace|tank "
            "top|t-shirt|cardigan|shoes|overalls|sandals|turtleneck|masked|sneakers|bowtie|waistcoat|garter|glove|sweatshirt|vest|maid|bodysuit)\\b"
        ),
    ),
    (
        "表情与五官",
        (
            "\\b(?:smile|smiling|grin|blush|blushing|facial "
            "expression|surprised|angry|crying|tears|teeth|fangs?|mouth|lip|lips|lipstick|makeup|nose|eyelids?|face|facial|cheeks?|tongue|wink|winking|expressionless|frown|happy|sad|serious|laughing|smirk|pout|embarrassed|nervous|confused|scared|sleepy|shy|yawning|disgust|freckles|sweatdrop|drooling|eyeshadow|pouting)\\b"
        ),
    ),
    (
        "场景与自然",
        (
            "\\b(?:indoors|outdoors|room|bedroom|office|classroom|house|building|architecture|city|town|street|road|window|garden|park|sky|clouds?|sun|moon|sunset|sunrise|dawn|twilight|dusk|evening|night|day|rain|rainy|snow|snowing|scenery|landscape|ocean|sea|waves?|beach|pool|water|flower|flowers|rose|roses|tree|trees|grass|forest|mountain|mountains|river|lake|rock|rocks|leaves|petals?|plant|plants|starry|stars|outdoor|indoor|wall|floor|door|shrine|nature|bridge|castle|sand|desert|autumn|spring|summer|winter|skyline|field|horizon|hills?|island|cherry "
            "blossoms|fireworks|bamboo|ruins|cafe|shop|restaurant|train "
            "station|space|cityscape|fire|underwater|balcony|alley|kitchen|bathroom|school|hallway|waterfall|rainbow)\\b"
        ),
    ),
    (
        "画风与媒介",
        (
            "\\b(?:style|illustration|watercolor|drawing|pixel "
            "art|realistic|painting|sketch|lineart|greyscale|monochrome|gradient|colorful|3d|comic|manga|anime|chibi|artwork|render|traditional "
            "media|medium|marker|ink|pixelated|photorealistic|line "
            "art|brush|sketchbook|crosshatching|screentones|silkscreen|limited palette|flat color|pastel "
            "colors|sepia|cartoon|color palette)\\b"
        ),
    ),
    (
        "动物与生物",
        "\\b(?:cat|dog|tiger|rabbit|bunny|fox|wolf|puppy|kitten|horse|lion|bear|bird|fish|penguin|whale|dolphin|snake|dragon|insect|butterfly|monster|creature|animals?|deer|mouse|owl|spider|bat|duck|panda|frog|shark|monkey|pig|crab|dinosaur|lizard|squirrel|eagle|beetle|otter|chicken)\\b",
    ),
    (
        "造型与特征",
        (
            "\\b(?:ears?|wings?|horns?|tail|tails|halo|skin|fur|body|tattoo|scar|hands?|legs?|arm|arms|feet|foot|claws?|muscular|scales|paws?|elf|demon|angel|fairy|android|cyborg|robot|cosplay|kemonomimi|monster "
            "girl|cat girl|maid|giant|height|facepaint|genderbend|mask|character|species|elf ears|freckles)\\b"
        ),
    ),
    (
        "文字与符号",
        (
            "\\b(?:text|signature|name|letter|logo|speech bubble|symbol|writing|message|heart|question "
            "mark|exclamation "
            "mark|watermark|number|emoticon|meme|commentary|kanji|english|japanese|chinese|font|subtitle|sign|caption|sound "
            "effects|artist name)\\b|^[^a-z0-9]+$"
        ),
    ),
    (
        "物品与道具",
        "\\b(?:weapon|sword|knife|gun|rifle|pistol|bow|arrow|shield|staff|spear|umbrella|phone|smartphone|computer|laptop|book|pen|pencil|toy|plushie|doll|food|cup|drink|bottle|tea|coffee|chair|table|bed|sofa|mirror|vehicle|car|train|airplane|bicycle|motorcycle|ship|boat|mecha|fruit|apple|bread|cake|guitar|camera|piano|instrument|paper|flag|lamp|card|candle|key|lantern|pillow|chocolate|candy|ball|plate|gaming|suitcase|chest|monitor|glass|basket|vase|clock|headset|bag|box|tank|machine|fruit|tea|tool|scooter|aircraft|truck)\\b",
    ),
]


def normalized(tag):
    return " ".join(tag.casefold().replace("_", " ").split())


def read_titles(paths):
    titles = {}
    for path in paths:
        with path.open(encoding="utf-8-sig", newline="") as source:
            for row in csv.reader(source):
                if len(row) >= 2 and row[0].strip() and row[1].strip():
                    titles[normalized(row[0])] = row[1].strip()
    return titles


def identifier(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "comfy/aaalice/cltagger/1/" + key))


def category_for(text, kind, rules):
    if kind in ("Character", "Copyright"):
        parent = "角色" if kind == "Character" else "作品与系列"
        initial = ord(text[0]) - ord("a")
        group = min(initial // 3, 7) if 0 <= initial < 26 else 8
        return parent + "/" + LETTERS[group]
    if kind == "General":
        for name, pattern in rules:
            if pattern.search(text):
                return name
    return {"Meta": "图像信息", "Quality": "画质", "Rating": "内容分级"}.get(
        kind, "其他通用"
    )


def make_manifest(tags, titles):
    categories, entries = [], []
    rules = [(name, re.compile(pattern)) for name, pattern in RULES]
    for i, (name, color) in enumerate(COLORS.items()):
        parent = identifier("category/" + name)
        categories.append(
            {
                "id": parent,
                "name": name,
                "color": color,
                "parentId": None,
                "position": i,
            }
        )
        if name in ("角色", "作品与系列"):
            for j, group in enumerate(LETTERS):
                child = identifier("category/" + name + "/" + group)
                categories.append(
                    {
                        "id": child,
                        "name": group,
                        "color": color,
                        "parentId": parent,
                        "position": j,
                    }
                )
    for i, (tag, kind) in enumerate(tags.items()):
        text = normalized(tag)
        if not text or not isinstance(kind, str):
            raise ValueError("Invalid tag_to_category entry")
        category = category_for(text, kind, rules)
        entries.append(
            {
                "id": identifier("tag/" + tag),
                "categoryId": identifier("category/" + category),
                "position": i,
                "title": titles.get(text, tag),
                "text": tag,
            }
        )
    return {
        "format": "aaalice-prompt-library",
        "version": 2,
        "categories": categories,
        "collections": [],
        "tags": [],
        "entries": entries,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "vocabulary", type=Path, help="model_vocabulary.json with tag_to_category"
    )
    parser.add_argument("output", type=Path, help="New archive filename (.zip)")
    parser.add_argument(
        "--csv",
        action="append",
        default=[],
        type=Path,
        help="UTF-8 tag,title CSV. Later files take precedence.",
    )
    parser.add_argument("--detailed", action="store_true", help="Add Chinese subcategories and leaf groups")
    args = parser.parse_args()
    tags = json.loads(args.vocabulary.read_text(encoding="utf-8-sig"))[
        "tag_to_category"
    ]
    if not isinstance(tags, dict) or not tags:
        parser.error("Expected a nonempty tag_to_category object")
    manifest = make_manifest(tags, read_titles(args.csv))
    if args.detailed:
        if __package__:
            from .tag_categories import refine
        else:
            from tag_categories import refine
        refine(manifest, normalized)
    with zipfile.ZipFile(args.output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "manifest.json",
            json.dumps(manifest, ensure_ascii=False, separators=(",", ":")),
        )
    print(f"{len(tags)} entries written to {args.output}")


if __name__ == "__main__":
    main()
