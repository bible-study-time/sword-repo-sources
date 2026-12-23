"""Strong's Greek dictionary, built from its pinned source."""

import copy
import re
import unittest
from pathlib import Path

from swordtools.build import build_module, check_sources, run_merge
from swordtools.zld import read_zld, resolve_links

STRONGS = Path(__file__).resolve().parent.parent / "modules/strongsgreek"


def text(xml):
    return re.sub(r"<[^>]*>", "", xml)


class StrongsGreekTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config, cls.tei, cls.files, cls.stats = build_module(STRONGS)
        prefix = cls.config["module"]["data_path"]
        cls.stored = dict(read_zld({ext: cls.files[f"{prefix}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}))
        cls.entries = resolve_links(cls.stored)

    def definition(self, key):
        return text(re.search(r"<def>(.*?)</def>", self.entries[key])[1])

    def merge_with(self, change):
        config = copy.deepcopy(self.config)
        change(config)
        return run_merge(STRONGS, config, check_sources(STRONGS, config))

    def test_every_number_with_a_word(self):
        self.assertEqual(self.stats["entries"], 5523)
        self.assertEqual(self.stats["numbers not used"], 101)
        self.assertEqual(len(self.stored), 2 * 5523)
        self.assertEqual(self.stored["G0025"], "@LINK 00025")
        self.assertNotIn("G2717", self.stored)

    def test_whole_entry(self):
        self.assertEqual(
            self.entries["G0025"],
            '<entryFree n="00025"><form><orth>ἀγαπάω</orth> <pron>agapáō</pron> (<pron>ag-ap-ah\'-o</pron>)</form>'
            "<lb/><def>to love (in a social or moral sense)</def>"
            '<lb/><hi rend="italic">Derivation:</hi> <etym>perhaps from <foreign xml:lang="grc">ἄγαν</foreign> <pron>ágan</pron> (much)'
            ' (or compare <ref target="StrongsHebrew:05689">H5689</ref>)</etym>'
            '<lb/><hi rend="italic">KJV:</hi> <cit type="translation">(be-)love(-ed).</cit>'
            '<lb/>Compare <ref target="05368">G5368</ref>.</entryFree>',
        )

    def test_every_entry_has_a_word_and_a_definition(self):
        for key, entry in self.entries.items():
            self.assertRegex(entry, r'^<entryFree n="\d{5}"><form><orth>[^<]+</orth>', key)
            self.assertRegex(entry, r"</form><lb/><def>[^:;,]", key)
            self.assertNotIn("<gloss", entry, key)
            self.assertNotIn("--", entry, key)

    def test_a_bracket_cut_in_two_is_joined(self):
        self.assertEqual(self.definition("G4428"), "to fold, i.e. furl a scroll")
        self.assertIn("through that of flattening; compare", text(self.entries["G4428"]))

    def test_definitions_that_stood_in_the_derivation(self):
        self.assertTrue(self.definition("G2316").startswith("a deity, especially (with G3588) the supreme Divinity; figuratively"))
        self.assertEqual(self.definition("G2063"), "red, i.e. (with G2281) the Red Sea")
        self.assertEqual(self.definition("G2022"), "to pour upon")

    def test_other_spellings_belong_to_the_heading(self):
        self.assertIn(
            "<form><orth>μεθίστημι</orth> <pron>methístēmi</pron> (<pron>meth-is'-tay-mee</pron>), or"
            ' (<ref osisRef="1Cor.13.2">1 Cor. 13:2</ref>) <orth>μεθιστάνω</orth> <pron>methistánō</pron> (<pron>meth-is-tan\'-o</pron>)</form>',
            self.entries["G3179"],
        )

    def test_signs_and_spacing(self):
        self.assertNotRegex(self.tei, r"[ (]X[ ).,]")
        self.assertIn("× exceeding, God, god(-ly, -ward).", self.entries["G2316"])
        self.assertIn("(him-, my-, thy-)self", self.entries["G0846"])
        self.assertIn("en- (re-)quire", self.entries["G1567"])

    def test_links_lead_to_an_entry(self):
        for target in set(re.findall(r'<ref target="(\d+)"', self.tei)):
            self.assertIn(target, self.stored)
        self.assertIn('<ref target="StrongsHebrew:07343">H7343</ref>', self.entries["G4460"])

    def test_stops_at_what_it_does_not_know(self):
        with self.assertRaisesRegex(ValueError, "no link"):
            self.merge_with(lambda c: c["unmarked_numbers"].pop("01548"))
        with self.assertRaisesRegex(ValueError, r"\[definition_starts\]"):
            self.merge_with(lambda c: c["definition_starts"].pop("00032"))
        with self.assertRaisesRegex(ValueError, "uneven brackets|cut inside|never closed"):
            self.merge_with(lambda c: c.update(fixes=[f for f in c["fixes"] if f["strong"] != "00123"]))
        with self.assertRaisesRegex(ValueError, "isn't there once"):
            self.merge_with(lambda c: c["misspellings"]["00107"].update(Nothing="x"))


if __name__ == "__main__":
    unittest.main()
