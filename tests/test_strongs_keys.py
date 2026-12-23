"""The Strong's key layout of every published Strong's lexicon
(Feature=GreekDef or HebrewDef): each entry stored under the five-digit
number, the G/H key and every other extra key a link straight to a stored
entry, links between entries pointing at stored keys (or naming another
Strong's dictionary's). See the README's
note on linked keys and swordtools/tei.py's strongs_number_keys."""

import re
import unittest

from swordtools.build import MODULES, committed_files, load_config
from swordtools.tei import strongs_number_keys
from swordtools.zld import read_zld, resolve_links


def strongs_lexicons():
    for d in sorted(p.parent for p in MODULES.glob("*/module.toml")):
        config = load_config(d)
        if {"GreekDef", "HebrewDef"} & set(config["conf"].get("Feature", [])):
            if not config["module"].get("draft"):  # its text isn't committed
                yield d, config["module"]


class StrongsKeysTest(unittest.TestCase):
    def test_strongs_number_keys(self):
        entries = [(["G0025", "SDBG000025"], 'see <ref target="G0026">x</ref>, <ref target="G0095A">y</ref>'),
                   (["G0095A"], "lettered"), (["SDBG000001"], "no number"), (["G20077"], 'five digits, <ref target="G21478">z</ref>')]
        self.assertEqual(strongs_number_keys(entries), [
            (["00025", "G0025", "SDBG000025"], 'see <ref target="00026">x</ref>, <ref target="G0095A">y</ref>'),
            (["20077", "G20077"], 'five digits, <ref target="21478">z</ref>'),
            (["G0095A"], "lettered"), (["SDBG000001"], "no number")])
        with self.assertRaisesRegex(ValueError, "key used twice"):
            strongs_number_keys([(["G0025"], "a"), (["00025"], "b")])

    def test_published_layout(self):
        modules = list(strongs_lexicons())
        self.assertGreater(len(modules), 0)
        for d, m in modules:
            with self.subTest(module=m["name"]):
                files = committed_files(d)
                stored = dict(read_zld({ext: files[f"{m['data_path']}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}))
                entries = resolve_links(stored)  # every link leads straight to a stored entry
                plain = [k for k in stored if re.fullmatch(r"[GH]\d{4}", k)]
                self.assertGreater(len(plain), 1000)
                for k in plain:
                    # a link to a five-digit key (the entry's first number,
                    # for an entry with several), the same entry as 0dddd
                    self.assertRegex(stored[k], r"^@LINK \d{5}$")
                    self.assertEqual(entries[k], entries["0" + k[1:]])
                for text in stored.values():
                    for t in re.findall(r'<ref target="([^"]+)"', text):
                        if ":" in t:  # another Strong's dictionary's entry, by its first number
                            self.assertRegex(t, r"^Strongs(Greek|Hebrew):\d{5}$")
                            continue
                        self.assertIn(t, stored)
                        self.assertNotRegex(t, r"^[GH]\d{4}$")
