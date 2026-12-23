"""Strong's Hebrew dictionary, built from its pinned source."""

import copy
import re
import unicodedata
import unittest
from pathlib import Path

from swordtools.build import build_module, check_sources, run_merge
from swordtools.zld import read_zld, resolve_links

STRONGS = Path(__file__).resolve().parent.parent / "modules/strongshebrew"


def text(xml):
    return re.sub(r"<[^>]*>", "", xml)


class StrongsHebrewTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config, cls.tei, cls.files, cls.stats = build_module(STRONGS)
        prefix = cls.config["module"]["data_path"]
        cls.stored = dict(read_zld({ext: cls.files[f"{prefix}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}))
        cls.entries = resolve_links(cls.stored)

    def part(self, key, element):
        return text(re.search(rf"<{element}\b[^>]*>(.*?)</{element}>", self.entries[key])[1])

    def merge_with(self, change):
        config = copy.deepcopy(self.config)
        change(config)
        return run_merge(STRONGS, config, check_sources(STRONGS, config))

    def test_every_number(self):
        self.assertEqual(self.stats["entries"], 8674)
        self.assertEqual(sorted(k for k in self.stored if k.isdigit()), [f"{n:05}" for n in range(1, 8675)])
        self.assertEqual(self.stored["H0025"], "@LINK 00025")

    def test_whole_entry(self):
        self.assertEqual(
            self.entries["H0003"],
            '<entryFree n="00003"><form><orth xml:lang="he">אֵב</orth> <pron>ʼêb</pron> (<pron>abe</pron>)</form>'
            ' · <pos norm="n-m">noun, masculine</pos>'
            '<lb/><sense>a <def><hi rend="bold">green</hi></def> plant</sense>'
            '<lb/><hi rend="italic">Derivation:</hi> <etym>from the same as <ref target="00024">H24</ref></etym>'
            '<lb/><hi rend="italic">KJV:</hi> <cit type="translation">greenness, fruit.</cit></entryFree>',
        )

    def test_every_entry_has_a_word_and_a_part_of_speech(self):
        for key, entry in self.entries.items():
            self.assertRegex(entry, r'^<entryFree n="\d{5}"><form><orth[^>]*>[^<]+</orth> <pron>[^<]+</pron> \(<pron>[^<]+</pron>\)</form> · <pos norm="[^"]+">[a-z,; ]+</pos><lb/>', key)
            self.assertNotIn("<gloss", entry, key)
            self.assertNotIn("  ", entry, key)

    def test_text_is_nfc(self):
        self.assertEqual(self.tei, unicodedata.normalize("NFC", self.tei))

    def test_an_entry_without_a_meaning(self):
        self.assertEqual(self.stats["without a meaning"], 239)
        self.assertNotIn("<sense>", self.entries["H0002"])
        self.assertIn('<orth xml:lang="arc">', self.entries["H0002"])
        self.assertIn("(Aramaic) corresponding to H1", text(self.entries["H0002"]))

    def test_the_plus_sign_is_back(self):
        self.assertTrue(self.part("H0006", "cit").startswith("break, destroy(-uction), + not escape, fail"))
        self.assertIn("(+) man", self.part("H1121", "cit"))
        self.assertIn("forasmuch (+ as)", self.part("H3282", "cit"))
        self.assertTrue(self.part("H7651", "cit").startswith("(+ by) seven(-fold, -s,"))
        self.assertEqual(sum(self.part(k, "cit").count("+") for k in self.stored if k.isdigit() and "<cit" in self.entries[k]), 544)

    def test_renderings_put_right(self):
        self.assertEqual(self.part("H2569", "cit"), "fifth part.")
        self.assertEqual(self.part("H2823", "cit"), "mean.")
        self.assertEqual(self.part("H2060", "cit"), "Vashti.")

    def test_other_forms_keep_their_sound(self):
        self.assertIn('or (fully) <foreign xml:lang="he">אֱדוֹם</foreign> <pron>ʼĔdôwm</pron> (<pron>ed-ome\'</pron>)', self.entries["H0123"])

    def test_links(self):
        for target in set(re.findall(r'<ref target="(\w+)"', self.tei)):
            self.assertIn(target, self.stored)
        self.assertIn('<ref osisRef="Hos.13.10 Hos.13.14">Hosea 13:10,14</ref>', self.entries["H0165"])
        self.assertIn('<ref osisRef="Dan.4.35">Daniel 4:32</ref>', self.entries["H3809"])
        self.assertIn('<ref target="07200">H7200a</ref>', self.entries["H7212"])
        self.assertNotIn('<ref target="02421">', self.entries["H2421"])

    def test_a_meaning_cut_in_two_is_joined(self):
        self.assertEqual(self.part("H1942", "sense"), "desire; also ruin")
        self.assertIn("(for H1187) a deity worshipped there", self.part("H6465", "sense"))

    def test_stops_at_what_it_does_not_know(self):
        with self.assertRaisesRegex(ValueError, "no link and no reference"):
            self.merge_with(lambda c: c["plain_numbers"].pop("00143"))
        with self.assertRaisesRegex(ValueError, "uneven brackets"):
            self.merge_with(lambda c: c.update(fixes=[f for f in c["fixes"] if f["strong"] != "03283"]))
        with self.assertRaisesRegex(ValueError, "not once"):
            self.merge_with(lambda c: c["misspellings"]["00331"].update(Nothing="x"))


if __name__ == "__main__":
    unittest.main()
