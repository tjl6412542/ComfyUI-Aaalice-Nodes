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
