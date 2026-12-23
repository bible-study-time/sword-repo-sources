"""The Dodson module, built from its pinned sources."""

import re
import unittest
from pathlib import Path

from swordtools.build import build_module, main
from swordtools.tei import module_entries
from swordtools.zld import read_zld, resolve_links

DODSON = Path(__file__).resolve().parent.parent / "modules/dodson"


class DodsonTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config, cls.tei, cls.files, cls.stats = build_module(DODSON)
        prefix = cls.config["module"]["data_path"]
        # stored: the module's records; entries: the same with links followed
        cls.stored = dict(read_zld({ext: cls.files[f"{prefix}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}))
        cls.entries = resolve_links(cls.stored)

    def test_counts(self):
        self.assertEqual(self.stats["entries"], 5408)
        self.assertEqual(self.stats["gk_keys"], 5867)
        self.assertEqual(self.stats["shared_gk_numbers"], 35)
        stored = [t for t in self.stored.values() if not t.startswith("@LINK ")]
        self.assertEqual(len(stored), 5408)
        # each entry under 00001, with G0001 and the G-K numbers linking there
        self.assertEqual(len(self.stored), 5408 + 5408 + 5867)
        self.assertEqual(self.stored["G2206"], "@LINK 02206")

    def test_full_entry(self):
        self.assertEqual(
            self.entries["G2206"],
            '<entryFree n="02206"><orth>ζηλόω</orth><lb/><pos>verb</pos><lb/><gloss>I am jealous, eager for</gloss><lb/>'
            "<def>(a) intrans: I am jealous, (b) trans: I am jealous of, with acc. of a person; I am eager for, am eager to possess, with acc. of a thing.</def></entryFree>",
        )

    def test_full_definition_left_out_when_it_repeats_the_gloss(self):
        self.assertEqual(self.entries["G1154"], '<entryFree n="01154"><orth>Δαμασκός, οῦ, ἡ</orth><lb/><pos>feminine noun</pos><lb/><gloss>Damascus</gloss></entryFree>')
        self.assertIn("<def>a rock, ledge, cliff, cave, stony ground.</def>", self.entries["G4073"])

    def test_parts_of_speech_spelled_out(self):
        pos = lambda k: re.search(r"<pos>(.*?)</pos>", self.entries[k]).group(1)
        self.assertEqual(pos("G3056"), "masculine noun")
        self.assertEqual(pos("G0002"), "proper noun")
        spelled = {pos(k) for k in self.entries if k.startswith("G0") or k.startswith("G1")}
        self.assertTrue(all(re.fullmatch(r"[a-zA-Z ,()]+", p) for p in spelled), spelled)
        combined = [pos(k) for k in self.entries if "@LINK" not in self.entries[k] and " or " in pos(k)]
        self.assertIn("feminine or masculine noun", combined)

    def test_gk_keys_link_to_their_entry(self):
        self.assertEqual(self.stored["GK2418"], "@LINK 02206")
        self.assertEqual(self.stored["GK2420"], "@LINK 02206")
        # Shared G-K numbers lead to their dictionary word, module.toml's
        # [gk_owner], not to the lowest Strong's number.
        self.assertEqual(self.stored["GK0721"], "@LINK 00681")  # ἅπτω
        self.assertEqual(self.stored["GK3306"], "@LINK 03004")  # λέγω
        self.assertEqual(self.stored["GK4498"], "@LINK 04183")  # πολύς
        self.assertEqual(self.stored["GK3590"], "@LINK 03361")  # μή
        self.assertEqual(self.stored["GK1623"], "@LINK 01487")  # εἰ
        self.assertEqual(self.stored["GK4597"], "@LINK 04302")  # προεῖπον, aorist of προλέγω
        self.assertEqual(self.stored["GK0595"], "@LINK 00561")  # ἀπέναντι's own number

    def test_gk_owner_table_must_cover_every_shared_number(self):
        import copy
        from modules.dodson.merge import merge
        config = copy.deepcopy(self.config)
        del config["gk_owner"]["3306"]
        with self.assertRaisesRegex(KeyError, "3306"):
            merge(DODSON, config)
        config = copy.deepcopy(self.config)
        config["gk_owner"]["3306"] = "3005"
        with self.assertRaisesRegex(ValueError, "GK3306"):
            merge(DODSON, config)

    def test_doubled_xml_entry_uses_crosswire_headword(self):
        self.assertIn("<orth>ἀγγεῖον, ου, τό</orth>", self.entries["G0030"])
        self.assertIn("<orth>ἀπαγγέλλω</orth>", self.entries["G0518"])

    def test_every_stored_entry_is_well_formed(self):
        import xml.etree.ElementTree as ET
        for key, text in self.entries.items():
            if not text.startswith("@LINK"):
                ET.fromstring(text)

    def test_tei_is_the_modules_source(self):
        self.assertEqual(dict(module_entries(self.tei)), self.stored)

    def test_module_md_lists_every_shared_gk_number(self):
        md = (DODSON / "MODULE.md").read_text("utf-8")
        for g in {g for g, _, _ in self.stats["shared_gk"]}:
            self.assertIn(f"| {g} |", md)
        for strong, head, _ in self.stats["headword_differs"]:
            self.assertIn(f"{strong} {head}", md)

    def test_committed_files_up_to_date(self):
        main(["--check"])


if __name__ == "__main__":
    unittest.main()
