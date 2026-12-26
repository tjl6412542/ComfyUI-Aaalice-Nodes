"""Build an offline category tree. No database access or changes to entry IDs."""
import uuid

from .detail import L2_V3, classify_v3
from .primary import SUBCATEGORIES
from .secondary import GENERIC_ALPHA_RANGES

NS = uuid.UUID("a3f92c1e-7d4b-4e8a-9c52-1b6d8e0f4a21")


def refine(manifest, normalize):
    categories = manifest["categories"]
    roots = {c["name"]: c for c in categories if c["parentId"] is None}
    extra = "成人与亲密"
    roots[extra] = dict(id=str(uuid.uuid5(NS, "root:" + extra)), name=extra,
                        position=len(roots), color="#B76D87", parentId=None)
    categories.append(roots[extra])
    targets = {}
    for root, names in SUBCATEGORIES.items():
        parent = roots[root]
        if root == "其他通用":
            names = [n for n in names if n not in ("通用词（A–K）", "通用词（L–Z与其他）")]
            names.extend(label for label, _, _ in GENERIC_ALPHA_RANGES)
        for i, name in enumerate(names):
            item_id = str(uuid.uuid5(NS, f"sub:{root}/{name}"))
            categories.append(dict(id=item_id, name=name, position=i, parentId=parent["id"], color=parent["color"]))
            targets[root, name, None] = item_id
            for j, (leaf, _) in enumerate(L2_V3.get((root, name), [])):
                leaf_id = str(uuid.uuid5(NS, f"sub3:{root}/{name}/{leaf}"))
                categories.append(dict(id=leaf_id, name=leaf, position=j, parentId=item_id, color=parent["color"]))
                targets[root, name, leaf] = leaf_id
    original = {item["id"]: name for name, item in roots.items() if name in SUBCATEGORIES}
    for entry in manifest["entries"]:
        root = original.get(entry["categoryId"])
        if root:
            route = classify_v3(root, normalize(entry["text"]), entry["title"])
            entry["categoryId"] = targets[route]
    return manifest
