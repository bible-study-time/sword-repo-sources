"""The UBSGreek and UBSHebrew modules, built from their pinned sources."""

import copy
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from modules import ubs
from swordtools.build import build_module, check_sources
from swordtools.tei import module_entries
from swordtools.zld import read_zld, resolve_links

MODULES = Path(__file__).resolve().parent.parent / "modules"


class UbsModule:
    """Shared checks; a subclass names the module."""

    name = None

    @classmethod
    def setUpClass(cls):
        cls.dir = MODULES / cls.name
        cls.config, cls.tei, cls.files, cls.stats = build_module(cls.dir)
        prefix = cls.config["module"]["data_path"]
        # stored: the module's records; entries: the same with links followed
        cls.stored = dict(read_zld({ext: cls.files[f"{prefix}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}))
        cls.entries = resolve_links(cls.stored)

    def text(self, key):
        return self.entries[key]

    def merge(self, config):
        return ubs.merge(self.lang, self.dir, dict(config, source_paths=check_sources(self.dir, config)), self.source)

    def test_every_stored_entry_is_well_formed(self):
        for key, text in self.stored.items():
            if not text.startswith("@LINK"):
                ET.fromstring(text)
            else:
                self.assertIn(text[6:], self.entries, key)

    def test_tei_is_the_modules_source(self):
        self.assertEqual(dict(module_entries(self.tei)), self.stored)

    def test_one_entry_per_line(self):
        lines = self.tei.split("\n")
        self.assertEqual(sum(l.startswith("<entryFree") for l in lines), len(lines) - 7)

    def test_every_link_target_is_a_key(self):
        targets = set(re.findall(r'<ref target="([^"]+)"', self.tei))
        self.assertTrue(targets)
        self.assertEqual(targets - set(self.entries), set())

    def test_every_entry_has_its_own_key(self):
        own = {k for k in self.entries if k.startswith(self.prefix)}
        self.assertEqual(len(own), self.stats["entries"])
        # stored under its Strong's number, an entry's own key links there
        self.assertEqual(self.stored[self.prefix + self.pointer[0]], "@LINK " + self.pointer[1])

    def test_no_code_or_note_placeholder_left(self):
        self.assertNotRegex(self.tei, r"\{[A-Z]:|\x00")

    def test_references_are_osis_verses(self):
        for ref in set(re.findall(r'osisRef="([^"]+)"', self.tei)):
            self.assertRegex(ref, r"^[1-3]?[A-Z][a-z]+\.\d+(\.\d+)?(-[1-3]?[A-Z][a-z]+\.\d+\.\d+)?$")

    def test_comments_are_notes_of_their_own(self):
        source = ubs.load(check_sources(self.dir, self.config)[self.source])
        comments = sum(bool((s.get("Comments") or "").strip()) for e in source for b in e["BaseForms"]
                       for m in b["LEXMeanings"] or [] for s in m["LEXSenses"] if s["LanguageCode"] == "en")
        own = [t for k, t in self.stored.items() if not t.startswith("@LINK") and "<hom " not in t]
        shared = {i: t for x in self.stored.values() for i, t in re.findall(r'<hom n="([^"]+)">(.*?)</hom>', x)}
        self.assertEqual(sum(t.count('<note type="comment">') for t in own), comments)
        self.assertNotRegex(self.tei, r"<def>[^/]*<note type=\"comment")
        self.assertTrue(shared)

    def test_each_meanings_references_are_its_occurrences(self):
        for key, text in self.stored.items():
            if text.startswith("@LINK"):
                continue
            for sense in ET.fromstring(text).iter("sense"):
                lists = [x for x in sense.findall("xr") if x.get("type") == "occurrences"]
                self.assertLessEqual(len(lists), 1, key)

    def test_homographs_under_a_shared_number_are_marked(self):
        for key, text in self.stored.items():
            if not text.startswith("@LINK"):
                homs = ET.fromstring(text).findall("hom")
                self.assertNotEqual(len(homs), 1, key)
                for h in homs:
                    self.assertIn(h.get("n"), self.entries, key)

    def test_no_empty_part_of_speech(self):
        self.assertNotRegex(self.tei, r'<pos norm="[^"]*\s"|,\s*</pos>')

    def test_an_alternate_is_another_spelling(self):
        for key, text in self.stored.items():
            if not text.startswith("@LINK") and "<hom " not in text:
                orths = [o.text for o in ET.fromstring(text).findall("orth") if o.get("type") in (None, "alt")]
                self.assertEqual(len(orths), len(set(orths)), key)

    def test_abbreviation_has_no_space(self):
        self.assertEqual(self.config["conf"]["Abbreviation"], self.config["module"]["name"])

    def test_unknown_part_of_speech_stops_the_build(self):
        config = copy.deepcopy(self.config)
        del config["part_of_speech"]["verb"]
        with self.assertRaisesRegex(KeyError, "part of speech 'verb'"):
            self.merge(config)

    def test_unused_link_target_stops_the_build(self):
        config = copy.deepcopy(self.config)
        config["link_target"]["אאא"] = ""
        with self.assertRaisesRegex(ValueError, r"\[link_target\] entries no link uses"):
            self.merge(config)

    def test_strong_codes_fix_that_no_longer_matches_stops_the_build(self):
        config = copy.deepcopy(self.config)
        key = next(iter(config["strong_codes"]))
        config["strong_codes"][key]["was"] = ["X"]
        with self.assertRaisesRegex(ValueError, r"\[strong_codes\] " + key):
            self.merge(config)

    def test_fix_that_no_longer_matches_stops_the_build(self):
        config = copy.deepcopy(self.config)
        config["fix"][0]["old"] += "nothing like this"
        with self.assertRaisesRegex(ValueError, "occurs 0 times"):
            self.merge(config)

    def test_fixes_md_lists_every_quirk(self):
        md = (self.dir / "FIXES.md").read_text("utf-8")
        self.assertIn(self.stats["quirks_md"].strip(), md)
        for fix in self.config["fix"]:
            self.assertIn(fix["why"], md)
        for key in self.config["strong_codes"]:
            self.assertIn(key, md)


class UbsGreekTest(UbsModule, unittest.TestCase):
    name, lang, prefix, source = "ubsgreek", "greek", "SDBG", "UBSGreekNTDic-v1.0-en.JSON"
    pointer = ("000025", "00025")

    def test_counts(self):
        self.assertEqual(self.stats["entries"], 5507)
        self.assertEqual(self.stats["meanings"], 9160)
        self.assertEqual(self.stats["entries_without_strongs"], 110)

    def test_meaning(self):
        t = self.text("G0025")
        self.assertIn('<orth>ἀγαπάω</orth> <pos norm="verb">verb</pos> · Strong\'s <idno type="strong">G0025</idno>', t)
        self.assertIn('<sense n="1"><hi rend="italic"><usg type="dom" n="025">Attitudes and Emotions</usg> › '
                      '<usg type="subdom" n="025003">Love, Affection, Compassion</usg></hi> '
                      '<usg type="ln" n="25.43">LN 25.43</usg> <gloss>to love</gloss>; <gloss>to regard with affection</gloss>', t)
        # compact references, each verse a link
        self.assertIn('<ref osisRef="Matt.5.43">Matt 5:43</ref>, <ref osisRef="Matt.5.44">44</ref>', t)
        # Louw and Nida's letter: in the link, and as n
        self.assertIn('<ref target="00026" n="a">ἀγάπη[a]</ref>', t)
        self.assertIn('<mentioned n="a">ἀγαπάω[a]</mentioned>', t)
        self.assertIn('(<xr type="ln" n="25.33">LN 25.33</xr>)', t)

    def test_inflection_and_forms(self):
        self.assertIn('<orth>ἀγάπη</orth>, <form type="inflected">-ης</form> <pos norm="noun.f">feminine noun</pos>',
                      self.text("G0026"))
        self.assertIn('<orth>α</orth> (<form type="inflected" n="indecl">indeclinable</form>) '
                      '<pos norm="name.n">neuter proper noun</pos>', self.text("SDBG000001"))
        t = self.text("G0683")
        self.assertIn('(also <orth type="alt">ἀπωθέομαι</orth>)', t)
        self.assertIn('(<gram type="form" n="b">ἀπωθέομαι[b]</gram>)', t)

    def test_unknown_inflection_comment_stops_the_build(self):
        config = copy.deepcopy(self.config)
        del config["inflection_comment"]["indeclinable"]
        with self.assertRaisesRegex(KeyError, "inflection comment 'indeclinable'"):
            self.merge(config)

    def test_lettered_numbers(self):
        # Ἀδμίν is G0095a, filed next to ἀδίκως G0095: the plain key has both,
        # the entry with exactly that number first.
        self.assertIn("<orth>Ἀδμίν</orth>", self.text("G0095A"))
        self.assertNotIn("ἀδίκως", self.text("G0095A"))
        both = self.text("G0095")
        self.assertLess(both.index("<orth>ἀδίκως</orth>"), both.index("<orth>Ἀδμίν</orth>"))
        # No entry is plain G0001: the plain key leads to ἄλφα (G0001a).
        self.assertIn("<orth>ἄλφα</orth>", self.text("G0001"))

    def test_shared_number_holds_all_its_entries(self):
        t = self.entries["G1653"]
        self.assertIn("<orth>ἐλεάω</orth>", t)
        self.assertIn("<orth>ἐλεέω</orth>", t)

    def test_homograph_letters_are_ubss_own(self):
        self.assertIn('<idno type="strong" subtype="ubs">G0095a</idno>', self.text("G0095A"))
        self.assertIn('<idno type="strong">G0095</idno>', self.text("G0095"))

    def test_strong_codes_corrected(self):
        self.assertIn("<orth>εἰμί</orth>", self.text("G1510"))
        self.assertEqual(self.text("G2258"), self.text("G1510"))
        self.assertIn("<orth>παρίημι</orth>", self.text("G3935"))
        self.assertNotIn("παρίημι", self.text("G3918"))
        self.assertIn("<orth>πλύνω</orth>", self.text("G4150"))
        self.assertIn("<orth>στάδιος</orth>", self.text("G4712"))
        self.assertNotIn("στάδιος", self.text("G4172"))

    def test_inflections_say_what_the_form_is(self):
        self.assertIn('<orth>ἄγω</orth>, <lbl>aor.</lbl> <form type="inflected">ἤγαγον</form>; <lbl>inf.</lbl> '
                      '<form type="inflected">ἀγαγεῖν</form>;', self.text("G0071"))
        # εὐθύς has a "gen." with no word and no form: left out
        self.assertNotIn("gen.", self.text("G2117").split("<sense")[0])
        self.assertNotIn('<orth type="base"></orth>', self.tei)

    def test_paragraph_bars(self):
        self.assertIn("the Devil’s servants.’<lb/>One cannot", self.tei)
        # a headword's own ("ἄχρι | ἄχρις") stays
        bars = {b for b in re.findall(r">([^<>]*\|[^<>]*)<", self.tei)}
        self.assertEqual(len(bars), 3, bars)
        with self.assertRaisesRegex(ValueError, "outside a comment"):
            ubs.Merge("greek", self.config, [], {}).text("one|two", "test")

    def test_verse_zero(self):
        # a letter's title, in α's reference list: text, not a link
        self.assertIn("1 Cor 1 (title)", self.text("SDBG000001"))
        # a chapter, in running text (καταπίνω: the list of unclean animals in Lev 11)
        self.assertIn('<ref osisRef="Lev.11">Lev 11</ref>', self.text("SDBG002675"))

    def test_reference_range(self):
        self.assertIn('<ref osisRef="Heb.5.11-Heb.6.12">Heb 5:11–6:12</ref>', self.tei)

    def test_missing_note_call_left_out(self):
        # SDBG001121 calls note 1, which the entry doesn't have
        self.assertNotIn("<note n", self.text("SDBG001121"))
        # κύριος: a call on its Louw-Nida number: the note is there
        self.assertIn('<usg type="ln" n="12.9">LN 12.9</usg><note n="1">Items ', self.text("G2962"))

    def test_unknown_inline_code_stops_the_build(self):
        m = ubs.Merge("greek", self.config, [], {})
        with self.assertRaisesRegex(ValueError, "inline code"):
            m.text("see {Q:1}", "test")
        with self.assertRaisesRegex(ValueError, "unconverted brace"):
            m.text("see {D:6.149).", "test")


class UbsHebrewTest(UbsModule, unittest.TestCase):
    name, lang, prefix, source = "ubshebrew", "hebrew", "SDBH", "UBSHebrewDic-v0.9.3-en.JSON"
    pointer = ("000372", "00398")

    def test_counts(self):
        self.assertEqual(self.stats["entries"], 7941)
        self.assertEqual(self.stats["meanings"], 16573)
        self.assertEqual(self.stats["entries_without_strongs"], 39)

    def test_aramaic_number_is_an_h_key(self):
        self.assertIn("<orth>אכל</orth>", self.text("H0399"))
        self.assertNotIn("A0399", self.entries)

    def test_shared_number_puts_single_number_entries_first(self):
        t = self.entries["H0001"]
        self.assertLess(t.index("<orth>אָב</orth>"), t.index("<orth>אֲבִיעַד</orth>"))

    def test_lettered_numbers(self):
        self.assertIn("<orth>זְכַרְיָה</orth>", self.text("H2148A"))
        self.assertIn("<orth>זְכַרְיָהוּ</orth>", self.text("H2148B"))
        both = self.text("H2148")
        self.assertIn("<orth>זְכַרְיָה</orth>", both)
        self.assertIn("<orth>זְכַרְיָהוּ</orth>", both)

    def test_compound_name_by_entry_key_only(self):
        self.assertIn("<orth>אֵל בְּרִית</orth>", self.text("SDBH000384"))
        self.assertNotIn("אֵל בְּרִית</orth>", self.text("H0410"))

    def test_hebrew_verse_numbers_kept(self):
        self.assertIn('osisRef="Joel.4.', self.tei)
        self.assertIn('osisRef="Mal.3.19"', self.tei)

    def test_notes_and_abbreviations(self):
        t = self.text("H0398")
        self.assertRegex(t, '<note n="\\d+"( xml:id="[^"]+")?><ref osisRef="Isa.37.30">Isa 37:30</ref>: MT-K ואכול')
        # an abbreviation the source marks ({A:}); many it leaves plain, as above
        self.assertIn('<ref osisRef="Prov.27.20">Prov 27:20</ref>: <abbr>MT-Q</abbr> וַאֲבַדֹּו', self.tei)
        self.assertIn('<bibl type="resp">Entry by <author>Enio R. Mueller</author>.</bibl>', t)

    def test_related_words_under_another_spelling(self):
        # one headword without points and accents: linked; several: listed
        words = {(w, to) for _, w, to in self.stats["related_by_other_spelling"]}
        self.assertTrue(words)
        for where, word, to in self.stats["related_ambiguous"]:
            self.assertIn(", ", to, word)
            self.assertIn(f"<term>{ubs.esc(word)}</term>", self.text(where.split(" ")[0].split(".")[0]))

    def test_unknown_abbreviation_stops_the_build(self):
        m = ubs.Merge("hebrew", self.config, [], {})
        with self.assertRaisesRegex(ValueError, "abbreviation 'XYZ'"):
            m.text("{A:XYZ}", "test")

    def test_sub_meanings_numbered(self):
        t = ET.fromstring(self.text("SDBH001806"))  # היה, an entryFree
        # a sub-meaning is a sense inside its meaning's sense
        self.assertIsNotNone(t.find("sense[@n='16']/sense[@n='16.12']"))
        self.assertIsNotNone(t.find("sense[@n='18']/sense[@n='18.21']/sense[@n='18.21.1']"))
        self.assertIsNone(t.find("sense[@n='16.12']"))

    def test_stems_and_related_words(self):
        t = self.text("H0398")
        self.assertIn('<usg type="dom" n="002001001025">Ingest</usg>', t)
        self.assertIn('(<gramGrp><pos norm="verb">verb</pos> <gram type="stem" norm="qal">qal</gram></gramGrp>, '
                      '<gramGrp><pos norm="verb">verb</pos> <gram type="stem" norm="niphal">nif</gram></gramGrp>)', t)
        self.assertIn('<xr type="syn"><lbl>Synonyms:</lbl> <ref target="02963">טרף</ref></xr>', t)
        self.assertIn('<idno type="strong">H0398</idno>, <idno type="strong">A0399</idno>', t)

    def test_unknown_form_stops_the_build(self):
        config = copy.deepcopy(self.config)
        del config["form_token"]["hif"]
        with self.assertRaisesRegex(KeyError, "form 'hif'"):
            self.merge(config)

    def test_repeated_note_call_points_to_the_note(self):
        for key, text in self.entries.items():
            for target in re.findall(r'<ptr type="note" target="#([^"]+)"/>', text):
                self.assertIn(f'xml:id="{target}"', text, key)
        self.assertIn("<ptr ", self.tei)

    def test_coordinates(self):
        self.assertIn("Location: <geo>27.088473, 34.771729</geo>", self.text("H5492"))
        self.assertNotIn("Location: Names", self.tei)


if __name__ == "__main__":
    unittest.main()
