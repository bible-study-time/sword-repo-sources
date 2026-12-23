"""The BDB module, built from its pinned sources."""

import importlib.util
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from swordtools.build import build_module
from swordtools.tei import module_entries
from swordtools.versification import LENINGRAD, in_leningrad
from swordtools.zld import read_zld, resolve_links

BDB = Path(__file__).resolve().parent.parent / "modules/bdb"


def load_merge():
    spec = importlib.util.spec_from_file_location("bdb_merge", BDB / "merge.py")
    merge = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(merge)
    return merge


class BdbTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config, cls.tei, cls.files, cls.stats = build_module(BDB)
        prefix = cls.config["module"]["data_path"]
        # stored: the module's records; entries: the same with links followed
        cls.stored = dict(read_zld({ext: cls.files[f"{prefix}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}))
        cls.entries = resolve_links(cls.stored)

    def test_counts(self):
        self.assertEqual(self.stats["sub_entries"], 11511)
        self.assertEqual(self.stats["strongs_keys"], 8674)
        self.assertEqual(self.stats["lettered_keys"], 1130)
        self.assertEqual(self.stats["article_keys"], 2613)
        self.assertEqual(sum(not t.startswith("@LINK ") for t in self.stored.values()), self.stats["entries"])
        self.assertEqual(self.stored["H0001"], "@LINK 00001")

    def test_strongs_key_holds_every_sub_entry_with_that_number(self):
        h1 = self.entries["H0001"]
        self.assertTrue(h1.startswith('<entryFree n="00001"><hom n="BDB00018.1"><hi rend="bold"><idno type="strong">H1</idno></hi>'))
        self.assertIn('<hi rend="bold"><idno type="strong">H1</idno></hi> <pron>ʾāb</pron> · <gloss>father</gloss> · '
                      'TWOT <idno type="twot">4a</idno> · '
                      '<xr type="article">under <ref target="BDB00018">אבה</ref></xr><lb/>'
                      '<orth><foreign xml:lang="he">אָב</foreign></orth>', h1)
        self.assertIn("</hom><lb/><lb/><hom ", h1)

    def test_lettered_key_holds_only_its_word(self):
        a = self.entries["H1254A"]
        self.assertTrue(a.startswith('<entryFree n="H1254A"><hom n="BDB01431.0"><hi rend="bold">'
                                     '<idno type="strong" subtype="openscriptures">H1254a</idno></hi> '
                                     '<pron>bārāʾ</pron> · <gloss>shape</gloss> · TWOT <idno type="twot">278</idno><lb/>'))
        self.assertNotIn("H1254b", a)
        self.assertIn("H1254b", self.entries["H1254"])
        self.assertIn("H1254B", self.entries)

    def test_article_key_links_to_its_words(self):
        art = self.entries["BDB00001"]
        self.assertIn("first letter", art)
        self.assertIn('<foreign xml:lang="he">אָב</foreign> → <ref target="00001">H1</ref>', art)

    def test_every_link_target_is_a_key(self):
        targets = {t for text in self.entries.values() for t in re.findall(r'<ref target="([^"]+)"', text)}
        self.assertFalse(targets - set(self.entries))

    def test_bible_references_are_osis(self):
        self.assertIn('<ref osisRef="Gen.44.19">Gn 44:19</ref>', self.entries["H0001"])

    def test_misread_ranges_corrected(self):
        # Aquifer's "1192–7418" (two numbers) would give this sub-entry 6,227 keys.
        def keys(uid):
            return {k for k, t in self.stored.items() if len(k) == 5 and f'<hom n="{uid}">' in t}
        self.assertEqual(keys("BDB08962.9"), {"01192", "07418", "07434", "07437"})
        self.assertEqual(keys("BDB08510.1"), {"06984", "07029"})
        self.assertEqual(keys("BDB09871.7"), {"00063", "07851"})
        self.assertEqual(keys("BDB05735.5"), {"04889", "04892", "04893"})
        self.assertEqual(keys("BDB10584.4"), {"08575", "08576"})

    def test_the_most_frequent_word_of_a_number_comes_first(self):
        homs = re.findall(r'<hom n="[^"]+">.*?</hom>', self.entries["H1004"])
        self.assertIn('quantity="2034"', homs[0])
        self.assertIn("<gloss>house</gloss>", homs[0].split("<lb/>")[0])

    def test_entries_and_numbers_added(self):
        for key, head in (("H0747", "Arisai"), ("H8340", "Sheshbazzar"), ("H3210", "Jalon")):
            self.assertIn(f"<gloss>{head}</gloss>", self.entries[key])
        zilpah = self.entries["H2153"]
        self.assertEqual(zilpah.count("<hom "), 1)
        self.assertIn('<pron>zilpâ</pron> · <gloss>Zilpah</gloss>', zilpah)

    def test_words_of_equal_count_go_by_openscriptures_letter(self):
        self.assertTrue(self.entries["H5921"].startswith('<entryFree n="05921"><hom n="BDB07084.17">'))

    def test_article_cut_in_two_is_joined(self):
        homs = "".join(self.entries[k] for k in ("H5921", "H5437"))
        for gone in ("BDB07084.18", "BDB06430.1", "BDB06430.2"):
            self.assertNotIn(f'<hom n="{gone}">', homs)
        self.assertIn("II. As prep.", re.sub("<[^>]+>", "", self.entries["H5921"]))

    def test_verb_stems_the_text_lacked(self):
        for key, stem, gloss in (("H3615", "piel", "bring to an end"), ("H5375", "niphal", "be borne"),
                                 ("H2013", "hiphil", "stilled")):
            section = self.entries[key].split(f'<sense><hi rend="bold"><gram type="stem" norm="{stem}">')[1]
            self.assertIn(f"<gloss>{gloss}</gloss>", section.split('type="stem"')[0])

    def test_hand_pairing(self):
        self.assertIn("<pron>rāʾâ</pron> · <gloss>see</gloss>", self.entries["H7200"].split("<lb/>")[0])

    def test_references_are_the_hebrew_bibles(self):
        listed = {f"{r[1]}" for r in self.misfits()}
        wrong = set()
        for text in self.entries.values():
            for ref in re.findall(r'osisRef="([^"]+)"', text):
                for end in ref.split("-"):
                    book, chapter, verse = (end.split(".") + ["1", "1"])[:3]
                    if book not in LENINGRAD:
                        continue  # the New Testament
                    if not in_leningrad(book, int(chapter), int(verse)) and ref not in listed:
                        wrong.add(ref)
        self.assertEqual(wrong, set())
        self.assertIn('osisRef="Joel.4.14"', "".join(self.entries.values()))

    def misfits(self):
        section = self.stats["quirks_md"].split("### References to verses the Hebrew Bible doesn't have")[1].split("###")[0]
        return re.findall(r"^\| (BDB\S+) \| (\S+) \|", section, re.M)

    def test_more_occurrences(self):
        self.assertIn('Gn 1:1</ref> <measure type="more-occurrences" quantity="19">+ 19 t.</measure>', self.entries["H1254A"])

    def test_links_of_openscriptures(self):
        merge = load_merge()
        he = lambda w: f'<foreign xml:lang="he">{w}</foreign>'
        found = {k: [] for k in ("links_added", "links_misread", "links_not_found")}
        add = lambda tei, *link: merge.add_links(tei, [link], "X.0", found)
        self.assertEqual(add(f"cf. {he('חרר')}", "H1", "BDB1", "חרר"), f'cf. <ref target="H1">חרר</ref>')
        self.assertEqual(add(f"v. {he('חדר')}", "H1", "BDB1", "חרר"), f'v. <ref target="H1">חדר</ref>')
        self.assertEqual(found["links_misread"], [("X.0", "חדר", "חרר", "H1")])
        self.assertEqual(add("n.f. id.", "H1", "BDB1", "חרר"), 'n.f. <ref target="H1">id.</ref>')
        linked = 'v. <ref target="BDB1">חרר</ref>'
        self.assertEqual(add(linked, "H1", "BDB1", "חרר"), linked)
        self.assertEqual(add("a word", "H1", "BDB1", "חרר"), "a word")
        self.assertEqual(len(found["links_not_found"]), 1)

    def test_link_correction_that_no_longer_matches_stops_the_build(self):
        fix = {"unit": "X.0", "word": "חרר", "root": "צרר", "to": "H2"}
        with self.assertRaisesRegex(KeyError, "0 such links"):
            load_merge().correct_links("text", [fix], {"links_corrected": []})

    def test_long_range_stops_the_build(self):
        merge = load_merge()
        unit = {"id": "X.0", "html": '<span class="strongs-number">1192–7418</span>'}
        with self.assertRaisesRegex(ValueError, "longer than"):
            merge.strongs_numbers(unit)
        unit["html"] = '<span class="strongs-number">1785–89</span>'
        self.assertEqual(merge.strongs_numbers(unit), [1785, 1786, 1787, 1788, 1789])

    def test_fix_that_no_longer_matches_stops_the_build(self):
        merge = load_merge()
        units = [{"id": "BDB00001.0", "html": "abc"}]
        with self.assertRaisesRegex(ValueError, "BDB00001.0"):
            merge.apply_fixes(units, [{"unit": "BDB00001.0", "find": "xyz", "replace": ""}])
        with self.assertRaisesRegex(KeyError, "BDB00002.0"):
            merge.apply_fixes(units, [{"unit": "BDB00002.0", "find": "a", "replace": ""}])

    def test_unknown_tag_stops_the_build(self):
        merge = load_merge()
        with self.assertRaisesRegex(ValueError, "<blink"):
            merge.to_tei({"id": "X.0", "html": "<blink>a</blink>"})

    def test_opening_tagged(self):
        self.assertIn('<lb/><lbl type="allCited">†</lbl> <lbl type="homograph" n="1">I.</lbl> '
                      '<orth><foreign xml:lang="he">בָּרָא</foreign></orth>'
                      '<measure type="occurrences" quantity="53">:53</measure> '
                      '<hi rend="bold"><pos norm="verb">vb.</pos></hi> <gloss>shape</gloss>, <gloss>create</gloss>',
                      self.entries["H1254A"])
        self.assertIn('<hi rend="bold"><gram type="stem" norm="qal">Qal</gram></hi>', self.entries["H1254A"])

    def test_misread_homograph_numeral(self):
        merge = load_merge()
        found = {k: [] for k in ("untagged_openings", "misread_homographs", "homograph_dots", "homograph_differs")}
        unit = {"id": "X.0", "tei": '† 11. [<foreign xml:lang="he">שָׁלִישׁ</foreign>] n.', "mod": "II"}
        self.assertEqual(merge.tag_opening(unit, found),
                         '<lbl type="allCited">†</lbl> <lbl type="homograph" n="2">II.</lbl> '
                         '[<orth><foreign xml:lang="he">שָׁלִישׁ</foreign></orth>] n.')
        self.assertEqual(found["misread_homographs"], [("X.0", "11.", "II.")])
        unit["mod"] = None  # a sense number: left alone
        self.assertEqual(merge.tag_opening(unit, found), unit["tei"])

    def test_bold_labels(self):
        merge = load_merge()
        table, pattern = merge.label_table(self.config, "heb")
        found = {"label_typos": [], "bold_text": []}
        c = lambda s: merge.classify(s, table, pattern, "X.0", found)
        self.assertEqual(c("n.pr.m. 1."), '<pos norm="name.m">n.pr.m.</pos> <lbl type="sense" n="1">1.</lbl>')
        self.assertEqual(c("n.[m.] pl."), '<pos norm="noun.m.pl">n.[m.] pl.</pos>')
        self.assertEqual(c("n.pr.m"), '<pos norm="name.m">n.pr.m</pos>')
        self.assertEqual(c("vb. denom. Hiph."),
                         '<pos norm="verb.denom">vb. denom.</pos> <gram type="stem" norm="hiphil">Hiph.</gram>')
        self.assertEqual(c("Qal 2 b"), '<gram type="stem" norm="qal">Qal</gram> <lbl type="sense" n="2.b">2 b</lbl>')
        self.assertEqual(c("pron. 3 pl. masc."), '<pos norm="pron.3.m.pl">pron. 3 pl. masc.</pos>')
        self.assertEqual(c("n.f. a cutting, hewing"),
                         '<pos norm="noun.f">n.f.</pos> <gloss>a cutting</gloss>, <gloss>hewing</gloss>')
        self.assertEqual(c("Pie1"), '<gram type="stem" norm="piel">Pie1</gram>')
        self.assertEqual(found["label_typos"], [("X.0", "Pie1", "Pi.")])
        with self.assertRaisesRegex(ValueError, "'Xyz.'"):
            c("n. Xyz.")

    def test_glosses_from_openscriptures(self):
        merge = load_merge()
        found = {"glosses_not_found": []}
        tei = 'n.m. <hi rend="bold"><gloss>spark</gloss></hi> father (As. abu) a father; <ref osisRef="Gen.1.1">Gn 1:1</ref>'
        self.assertEqual(merge.tag_glosses(tei, ["spark", "Father", "Gn", "mother"], "X.0", found),
                         'n.m. <hi rend="bold"><gloss>spark</gloss></hi> <gloss>father</gloss> (As. abu) a father; '
                         '<ref osisRef="Gen.1.1">Gn 1:1</ref>')
        self.assertEqual(found["glosses_not_found"], [("X.0", "Gn"), ("X.0", "mother")])

    def test_senses_nested(self):
        merge = load_merge()
        found = {"senses_not_nested": []}
        b = lambda x: f'<hi rend="bold">{x}</hi>'
        stem = b('<gram type="stem" norm="qal">Qal</gram>')
        s = lambda n, t: b(f'<lbl type="sense" n="{n}">{t}</lbl>')
        tei = f"vb.—{stem} x;—{s('1', '1.')} y. {s('a', 'a.')} z. {s('b', 'b.')} w (cf. {s('2.b', '2 b')}). {s('2', '2.')} v."
        self.assertEqual(merge.nest_senses(tei, found),
                         f"vb.—<sense>{stem} x;—<sense>{s('1', '1.')} y. <sense>{s('a', 'a.')} z. </sense>"
                         f"<sense>{s('b', 'b.')} w (cf. {s('2.b', '2 b')}). </sense></sense>"
                         f"<sense>{s('2', '2.')} v.</sense></sense>")
        self.assertEqual(len(found["senses_not_nested"]), 1)

    def test_bold_f_after_e_is_a_sense(self):
        merge = load_merge()
        e, f = '<lbl type="sense" n="e">e.</lbl>', '<hi rend="bold"><gen norm="f">f.</gen></hi>'
        self.assertEqual(merge.letters_not_genders(f"{e} x. {f} y"),
                         f'{e} x. <hi rend="bold"><lbl type="sense" n="f">f.</lbl></hi> y')
        self.assertEqual(merge.letters_not_genders(f"n. {f} y"), f"n. {f} y")

    def test_label_heads_a_sense_or_refers_to_one(self):
        merge = load_merge()
        b = lambda x: f'<hi rend="bold">{x}</hi>'
        stem = lambda n, t: f'<gram type="stem" norm="{n}">{t}</gram>'
        num = lambda n: f'<lbl type="sense" n="{n}">{n}.</lbl>'
        sections = lambda tei: [re.sub("<[^>]+>", "", x)[:9] for x in
                                merge.nest_senses(tei, {"senses_not_nested": []}).split("<sense>")[1:]]
        self.assertEqual(sections(b('<pos norm="name.m">n.pr.m.</pos> ' + num(1)) + " x. " + b(num(2)) + " y."),
                         ["1. x. ", "2. y."])
        self.assertEqual(sections(b(stem("hiphil", "Hiph.") + " " + num(1)) + " x."), ["Hiph. ", "1. x."])
        self.assertEqual(sections("vb. only " + b(stem("niphal", "Niph.")) + " " + b(stem("hiphil", "Hiph.")) + " x."),
                         ["Hiph. x."])
        self.assertEqual(sections("x, cf. " + b(stem("qal", "Qal")) + " y"), [])
        self.assertEqual(sections("x, v. Qal. " + b(stem("pual", "Pu.")) + " Pt. y"), ["Pu. Pt. y"])

    def test_paren_runs_read_in_order(self):
        merge = load_merge()
        unit = {"html": '<span class="hebrew">רַשְׁתִּי</span>(<span class="hebrew">וֺ</span>)<span class="hebrew">מ</span>'}
        merge.fix_paren_runs(unit)
        self.assertEqual(unit["html"], '<span class="hebrew">מ(וֺ)רַשְׁתִּי</span>')

    def test_every_stored_entry_is_well_formed(self):
        for key, text in self.entries.items():
            if not text.startswith("@LINK"):
                ET.fromstring(text)

    def test_tei_is_the_modules_source(self):
        self.assertEqual(dict(module_entries(self.tei)), self.stored)

    def test_fixes_md_lists_every_quirk(self):
        md = (BDB / "FIXES.md").read_text("utf-8")
        for f in load_merge().fixes(BDB, self.config):
            self.assertIn(f"| {f['unit']} | {f['why'].replace('|', chr(92) + '|')} |", md)
        for unit, stored, read in self.stats["paren_runs"]:
            self.assertIn(f"| {unit} | {stored} | {read} |", md)
        for unit, _ in self.stats["unresolved"]:
            self.assertIn(f"| {unit} | ", md)
        for unit, tag, _ in self.stats["stray"]:
            self.assertIn(f"| {unit} | `{tag}` |", md)
        for unit, head in self.stats["unpaired"]:
            self.assertIn(f"| {unit} | {head} |", md)
        self.assertIn(f"Corrections (`[[fix]]`, {self.stats['fixes']})", md)
        self.assertIn(self.stats["quirks_md"].strip(), md)


if __name__ == "__main__":
    unittest.main()
