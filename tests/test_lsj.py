"""The complete LSJ's rules, on a few made-up source entries (a whole build
takes minutes), and module.toml's lists."""

import importlib.util
import tempfile
import tomllib
import unittest
from pathlib import Path

LSJ = Path(__file__).resolve().parent.parent / "modules/lsjfull"
SPEC = importlib.util.spec_from_file_location("lsj_merge", LSJ / "merge.py")
lsj = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lsj)
CONFIG = tomllib.loads((LSJ / "module.toml").read_text("utf-8"))

SOURCE = """<body>
<entryFree key="a)sqe/neia"><orth lang="greek">a)sqe/neia</orth>, <gen lang="greek">h(</gen>,
  <sense n="A" level="1"><tr>weakness</tr>. <foreign lang="greek">-e/w,</foreign> <tr>to be weak</tr>.</sense>
  <sense n="2" level="3"><tr>to be needy</tr>.</sense></entryFree>
<entryFree key="fulakeu/s"><orth lang="greek">fulakeu/s</orth> guard. <foreign lang="greek">-h/, <gen>h(</gen>,</foreign>
  <sense n="A" level="1"><tr>watching</tr>.</sense></entryFree>
<entryFree key="e)cagora/cw"><orth lang="greek">e)cago^ra/cw</orth>, <sense n="A" level="1"><tr>buy from</tr>.</sense></entryFree>
<entryFree key="xristo/s"><orth lang="greek">xristo/s</orth>, <sense n="A" level="1"><tr>anointed</tr>, v. <ref lang="greek">a)sqene/w</ref>.</sense></entryFree>
<entryFree key="bu/blos"><orth lang="greek">bu/blos</orth>, <sense n="A" level="1"><tr>papyrus</tr>.</sense></entryFree>
<entryFree key="xa/rths"><orth lang="greek">xa/rths</orth>, <sense n="A" level="1">v. <ref lang="greek">bi/blos</ref>.</sense></entryFree>
</body>"""

LISTS = {
    "also": {"βίβλος": "βύβλος"},
    "headword": {"ἐξαγοράξω": "ἐξαγοράζω"},
    "names": {"χριστός": "Χριστός"},
    "parted": [
        {"entry": "ἀσθένεια", "word": "ἀσθενέω", "at": "-έω,"},
        {"entry": "φυλακεύς", "word": "φυλακή", "at": "-ή,"},
    ],
}


def build(lists):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "lsj1.xml"
        path.write_text(SOURCE, "utf-8")
        entries, stats = lsj.merge(LSJ, {"module": {}, "source_paths": {"lsj1.xml": path}, **lists})
    return {k: inner for keys, inner in entries for k in keys}, stats


class LsjTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries, cls.stats = build(LISTS)

    def test_a_word_run_on_inside_a_sense_is_its_own_entry(self):
        self.assertTrue(self.entries["ἈΣΘΈΝΕΙΑ"].endswith("<gloss>weakness</gloss>.</sense>"), self.entries["ἈΣΘΈΝΕΙΑ"])
        self.assertEqual(self.entries["ἈΣΘΕΝΈΩ"], '<orth>ἀσθενέω</orth>, <sense n="A" level="1"> <gloss>to be weak</gloss>.</sense> '
                         '<sense n="2" level="3"><gloss>to be needy</gloss>.</sense>')

    def test_a_word_run_on_before_the_senses(self):
        self.assertTrue(self.entries["ΦΥΛΑΚΕΎΣ"].endswith("guard."))
        self.assertEqual(self.entries["ΦΥΛΑΚΉ"], '<orth>φυλακή</orth>, <gen>ἡ</gen>, <sense n="A" level="1"><gloss>watching</gloss>.</sense>')
        self.assertEqual(self.stats["words parted from another entry"], 2)
        self.assertEqual(self.stats["entries"], len(self.entries) - 1)

    def test_a_misprinted_headword_is_corrected_with_its_length_marks(self):
        self.assertNotIn("ἘΞΑΓΟΡΆΞΩ", self.entries)
        self.assertTrue(self.entries["ἘΞΑΓΟΡΆΖΩ"].startswith("<orth>ἐξαγοράζω</orth> <pron>[ἐξαγο\u0306ράζω]</pron>"), self.entries["ἘΞΑΓΟΡΆΖΩ"])

    def test_a_name_stands_beside_its_word(self):
        self.assertTrue(self.entries["ΧΡΙΣΤΌΣ"].startswith("<orth>χριστός</orth> (<orth>Χριστός</orth>), "))

    def test_a_link_leads_to_a_parted_word_and_a_second_headword(self):
        self.assertIn('<ref target="ἈΣΘΕΝΈΩ">', self.entries["ΧΡΙΣΤΌΣ"])
        self.assertIn('<ref target="ΒΎΒΛΟΣ">', self.entries["ΧΆΡΤΗΣ"])
        self.assertEqual(self.entries["ΒΊΒΛΟΣ"], self.entries["ΒΎΒΛΟΣ"])

    def test_a_list_naming_no_entry_stops_the_build(self):
        for wrong in ({"also": {"α": "ωω"}}, {"headword": {"ωω": "ωα"}}, {"names": {"ωω": "Ωω"}},
                      {"parted": [{"entry": "ωω", "word": "α", "at": "-α,"}]},
                      {"parted": [{"entry": "ἀσθένεια", "word": "ἀσθενής", "at": "-ής,"}]}):
            with self.assertRaises(ValueError, msg=str(wrong)):
                build(wrong)

    def test_the_lists_hold_together(self):
        wrong = [w for w in CONFIG["headword"].values() if w in CONFIG["also"]]
        self.assertEqual(wrong, [])
        # A second headword leads to the entry itself, not to another one.
        self.assertEqual([w for w, target in CONFIG["also"].items() if target in CONFIG["also"]], [])


if __name__ == "__main__":
    unittest.main()
