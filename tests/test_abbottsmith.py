"""The AbbottSmithSTEP module, built from its pinned sources, and its
merge's rules on made-up rows."""

import importlib.util
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from swordtools.build import build_module, documents, load_config
from swordtools.tei import module_entries
from swordtools.zld import read_zld, resolve_links

DIR = Path(__file__).resolve().parent.parent / "modules/abbottsmith"
spec = importlib.util.spec_from_file_location("abbottsmith_merge", DIR / "merge.py")
abbott = importlib.util.module_from_spec(spec)
spec.loader.exec_module(abbott)


def row(number, meaning, code=None, relation="", ustrong=None, greek="λόγος", gloss="word", morph="G:N-M"):
    return {"eStrong": number, "dStrong": f"{code or number} ={relation and ' ' + relation}", "uStrong": ustrong or number, "Greek": greek,
            "Transliteration": "logos", "Morph": morph, "Gloss": gloss, "Meaning": meaning}


class RulesTest(unittest.TestCase):
    """The merge on rows written for the test."""

    def setUp(self):
        self.config = dict(load_config(DIR), fixes=[])

    def build(self, rows, marks=None):
        self.m = abbott.Merge(self.config)
        return {k[0]: inner for k, inner in self.m.merge(rows, marks or {})}

    def ref(self, value, text):
        return abbott.References(self.config, abbott.Merge(self.config).q).tei(value, text, "test")

    def test_each_verse_is_a_reference(self):
        self.assertEqual(
            self.ref("Heb.5.4; 7.11, 12", "Heb.5:4, 7:11, 12;"),
            '<ref osisRef="Heb.5.4">Heb 5:4</ref>, <ref osisRef="Heb.7.11">7:11</ref>, <ref osisRef="Heb.7.12">12</ref>;')
        self.assertEqual(self.ref("Jude.3,5", "Ju 3,5"), '<ref osisRef="Jude.1.3">Jude 3</ref>,<ref osisRef="Jude.1.5">5</ref>')
        self.assertEqual(self.ref("Rev.1.20-2:1", "Rev.1:20-2:1"), '<ref osisRef="Rev.1.20-Rev.2.1">Rev 1:20-2:1</ref>')
        self.assertEqual(self.ref("Psa.45.15", "Ps 44(45):15"), '<ref osisRef="Ps.45.15">Ps 44(45):15</ref>')
        self.assertEqual(self.ref("3Ki.14.1", "3Ki.14:1"), '<bibl type="septuagint">3Kgdms 14:1</bibl>'.replace("3Kgdms", "3 Kgdms"))

    def test_reference_that_disagrees_with_its_text_stops_the_build(self):
        for value, text in (("Heb.5.4", "Heb.5:5"), ("Heb.5.4; 7.11", "Heb.5:4"), ("Xyz.1.1", "Xyz.1:1"), ("Luk.5.12; 38", "Luk.5:12; 38")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.ref(value, text)

    def test_only_what_the_public_domain_edition_marks_is_a_gloss(self):
        marks = {"G3056": [(["a", "word", "or", "saying", "of", "speech"], [(0, 1), (3, 3)])]}
        got = self.build([row("G3056", "<b>λόγος</b>, -ου, ὁ, <BR /><b>a word or saying</b>; <BR />__1. <b>Of speech</b>. (AS)")], marks)["G3056"]
        self.assertIn("<form><orth>λόγος</orth>, <foreign xml:lang=\"grc\">-ου, ὁ</foreign></form>", got)
        self.assertIn("<sense><gloss>a word</gloss> or <gloss>saying</gloss>;", got)
        self.assertIn('<sense n="1"><hi rend="bold">Of speech</hi>.</sense>', got)
        self.assertIn("<bibl>(Abbott-Smith)</bibl>", got)

    def test_the_meaning_of_the_root_word_is_no_gloss(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "as.xml"
            path.write_text('<entry n="κόσμος|G2889"><etym><seg type="derivation">(&lt; <foreign>κομέω</foreign>, <gloss>to tend</gloss>)</seg></etym>'
                            '<sense><gloss>order</gloss></sense></entry>', "utf-8")
            (words, spans), = abbott.read_marks(path)["G2889"]
        self.assertEqual([words[a:b + 1] for a, b in spans], [["order"]])

    def test_middle_liddell_bold_is_its_translation(self):
        got = self.build([row("G9000", "1. <b>a wedge </b>, (Herdotus Historicus):—; so <br>2. <b>a peg </b> (ML)")])["G9000"]
        self.assertIn('<sense n="1"><gloss>a wedge</gloss>, (Herodotus Historicus):—so</sense> <lb/><sense n="2"><gloss>a peg</gloss></sense>', got)

    def test_sense_label_the_source_expanded(self):
        got = self.build([row("G3056", "__(a) one; <BR />__(b) two; <BR />__(with) three (AS)")])["G3056"]
        self.assertEqual(re.findall(r'<sense n="([^"]+)"', got), ["(a)", "(b)", "(c)"])

    def test_rows_sharing_an_article_are_one_entry(self):
        article = "<b>λόγος</b>, <BR />text (AS)"
        got = self.build([row("G3056", article, "G3056G"), row("G3056", article, "G3056H", "a Meaning of", "G3056G", gloss="word: thing")])["G3056"]
        self.assertEqual(got.count("<sense>"), 1)
        self.assertIn('<idno type="strong">G3056G</idno> · <gloss>word</gloss> <lb/>Strong\'s <idno type="strong">G3056H</idno> · '
                      '<gloss>word: thing</gloss> (a meaning of <ref target="G3056">λόγος</ref> G3056G)', got)
        self.assertNotIn("<hom>", got)
        two = self.build([row("G3056", article, "G3056G"), row("G3056", "another (AS)", "G3056H")])["G3056"]
        self.assertEqual(two.count("<hom>"), 2)

    def test_article_that_repeats_the_gloss_is_left_out(self):
        self.assertNotIn("<def>", self.build([row("G20077", "word ")])["G20077"])
        self.assertIn("<def>word; speech</def>", self.build([row("G20077", "word; speech")])["G20077"])

    def test_unknown_data_stops_the_build(self):
        for bad in (row("G3056", "a <u>b</u> (AS)"), row("G3056", "a <b>b (AS)"), row("G3056", "x", morph="G:ZZ"),
                    row("G3056", "x", relation="a Friend of"), row("G3056", "__2. x (AS)", code="3056")):
            with self.subTest(bad=bad), self.assertRaises((ValueError, KeyError)):
                self.build([bad])


class ModuleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config, cls.tei, cls.files, cls.stats = build_module(DIR)
        prefix = cls.config["module"]["data_path"]
        cls.stored = dict(read_zld({ext: cls.files[f"{prefix}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}))
        cls.entries = resolve_links(cls.stored)

    def test_committed_files_are_up_to_date(self):
        self.assertTrue(self.tei == (DIR / "abbottsmith.tei.xml").read_text("utf-8"), "abbottsmith.tei.xml is stale")
        for path, text in documents(DIR, self.stats).items():
            self.assertEqual(text, path.read_text("utf-8"))

    def test_every_stored_entry_is_well_formed(self):
        self.assertEqual(dict(module_entries(self.tei)), self.stored)
        for text in self.stored.values():
            if not text.startswith("@LINK"):
                ET.fromstring(text)

    def test_keys(self):
        self.assertEqual(self.stats["entries"], 10847)
        for key, stored in (("G0025", "00025"), ("G20077", "20077"), ("G2424H", "02424"), ("G2491K", "02495")):
            self.assertEqual(self.stored[key], "@LINK " + stored)
        self.assertEqual(sum(bool(re.fullmatch(r"\d{5}", k)) for k in self.stored), 10847)

    def test_no_source_markup_left(self):
        for left in ("__", "&lt;", "\u00ad", "variant dates", "—;", "javascript"):
            self.assertNotIn(left, self.tei, left)
        self.assertEqual(set(re.findall(r"<([a-zA-Z]+)", self.tei.split("<body>")[1])),
                         set("entryFree hom form orth pron pos idno gloss sense lb foreign ref bibl author hi re note def corr".split()))

    def test_every_reference_names_a_verse(self):
        books = set(self.config["books"].values())
        for osis in set(re.findall(r'osisRef="([^"]*)"', self.tei)):
            for end in osis.split("-"):
                m = re.fullmatch(r"([1-4]?[A-Za-z]+)\.\d+\.\d+", end)
                self.assertTrue(m and m[1] in books, osis)

    def test_corrected_articles(self):
        self.assertIn('<ref osisRef="2Tim.4.8">2 Tim 4:8</ref>, <ref osisRef="2Tim.4.10">10</ref>', self.entries["G0025"])
        self.assertIn('<ref osisRef="Luke.15.25">Luke 15:25</ref>', self.entries["G5525"])
        self.assertIn('<ref osisRef="John.8.7">John 8:[7]</ref>, <ref osisRef="John.20.4">20:4</ref>', self.entries["G4413"])
        self.assertEqual(self.entries["G0001"].count("<hom>"), 2)


if __name__ == "__main__":
    unittest.main()
