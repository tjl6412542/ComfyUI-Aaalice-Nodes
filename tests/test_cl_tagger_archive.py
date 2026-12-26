import tempfile
import unittest
from pathlib import Path

from nodes._lib.prompt_library import PromptLibrary
from scripts.build_cl_tagger_archive import make_manifest, read_titles


class TagArchiveTests(unittest.TestCase):
    def test_names_and_native_import(self):
        tags = {
            "blue_sky": "General",
            "reading": "General",
            "Zed": "Character",
            "sunlight": "General",
        }
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "titles.csv"
            path.write_text("blue sky,蓝天\nsunlight,阳光\n", encoding="utf-8-sig")
            manifest = make_manifest(tags, read_titles([path]))
            lib = PromptLibrary(folder)
            lib.preflight_import(manifest)
            lib.apply_import(manifest, {})
            entries = {
                item["text"]: item["title"] for item in lib.snapshot()["entries"]
            }
            self.assertEqual(
                entries,
                {
                    "blue_sky": "蓝天",
                    "reading": "reading",
                    "Zed": "Zed",
                    "sunlight": "阳光",
                },
            )
            self.assertEqual(
                [e["id"] for e in manifest["entries"]],
                [e["id"] for e in make_manifest(tags, {})["entries"]],
            )

    def test_detailed_categories(self):
        from scripts.tag_categories import refine
        from scripts.build_cl_tagger_archive import normalized

        tags = {"red_eyes": "General", "blue_sky": "General", "Zed": "Character"}
        manifest = make_manifest(tags, {})
        before = [e.copy() for e in manifest["entries"]]
        refine(manifest, normalized)
        self.assertEqual([e["id"] for e in before], [e["id"] for e in manifest["entries"]])
        self.assertEqual(before[-1], manifest["entries"][-1])
        self.assertNotEqual(before[0]["categoryId"], manifest["entries"][0]["categoryId"])
        with tempfile.TemporaryDirectory() as folder:
            lib = PromptLibrary(folder)
            lib.preflight_import(manifest)
            lib.apply_import(manifest, {})
            self.assertEqual(len(lib.snapshot()["entries"]), len(tags))
