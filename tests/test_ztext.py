"""zText writer: round trip, and the same module osis2mod makes of the same
document (made-up text), slot for slot and block for block."""

import re
import shutil
import struct
import subprocess
import tempfile
import unittest
import zlib
from pathlib import Path

from swordtools.osis import IMPORTER, element, module_entries, render_osis
from swordtools.versification import KJV_NT, KJV_OT
from swordtools.ztext import build_ztext, read_ztext, slots

W = element("w", "בְּ", src="01", lemma="strong:H9003 lemma.STEP:ב", morph="TOS:HR", gloss="in") + element("w", "רֵאשִׁ֖ית", lemma="strong:H7225!g", gloss='the "start" <of>', src="01")
VERSES = [
    ("Gen.1.1", "", W + " " + element("w", "ab", lemma="strong:H1") + "׃"),
    ("Gen.1.2", "", 'two<note type="variant">Ketiv: <rdg type="x-ketiv"><w lemma="strong:H2">c</w></rdg></note> more'),
    ("Gen.2.4", "", "a verse after a gap"),
    ("Ps.3.1", element("title", W + "׃", type_="psalm", canonical="true"), '<milestone n="Ps.3.2" type="x-hebrew-verse"/>first'),
    ("Ps.3.2", "", "second"),
    ("Mal.4.6", "", "the last"),
    ("Matt.1.1", "", '<seg subType="x-1" type="x-variant"><w lemma="strong:G1">ἄ</w></seg><seg subType="x-2" type="x-variant"> <w lemma="strong:G2">ᾧ</w></seg>, b'),
    ("Rev.22.21", "", "end"),
]


def blocks(files, testament):
    s = files[f"{testament}.czs"]
    z = files[f"{testament}.czz"]
    return [zlib.decompressobj().decompress(z[at:at + size]) for at, size, _ in struct.iter_unpack("<III", s)]


class ZText(unittest.TestCase):
    def setUp(self):
        self.document = render_osis(VERSES, "Test", "A test", "hbo")
        self.entries = module_entries(self.document, KJV_NT)

    def test_round_trip(self):
        for block_type in ("CHAPTER", "BOOK"):
            self.assertEqual(read_ztext(build_ztext(self.entries, block_type=block_type)), dict(self.entries))

    def test_slots(self):
        ot, nt = slots("KJV", "ot"), slots("KJV", "nt")
        self.assertEqual((ot[""], ot["Gen"], ot["Gen.1"], ot["Gen.1.1"], ot["Mal.4.6"]), (1, 2, 3, 4, 24114))
        self.assertEqual((nt["Matt.1.1"], nt["Rev.22.21"]), (4, 8245))
        self.assertEqual((sum(map(sum, KJV_OT.values())), sum(map(sum, KJV_NT.values()))), (23145, 7957))

    def test_refuses_what_it_cannot_hold(self):
        with self.assertRaisesRegex(ValueError, "Gen.1.32 is not in the KJV"):
            build_ztext([("Gen.1.32", "x")])
        with self.assertRaisesRegex(ValueError, "more than a zText entry holds"):
            build_ztext([("Gen.1.1", "x" * 70000)])
        with self.assertRaisesRegex(ValueError, "duplicate entry"):
            build_ztext([("Gen.1.1", "x"), ("Gen.1.1", "y")])

    def test_a_testament_without_text_has_no_files(self):
        self.assertEqual(sorted(build_ztext([("Matt.1.1", "x")])), ["nt.czs", "nt.czv", "nt.czz"])

    @unittest.skipUnless(shutil.which("osis2mod"), "osis2mod isn't installed")
    def test_same_as_osis2mod(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "t.xml").write_text(self.document, "utf-8")
            (Path(d) / "m").mkdir()
            subprocess.run(["osis2mod", d + "/m", d + "/t.xml", "-z", "z", "-b", "3"], check=True, capture_output=True)
            theirs = {p.name: p.read_bytes() for p in (Path(d) / "m").iterdir()}
        importer = re.search(r"<milestone type=\"x-importer\"[^>]*>", blocks(theirs, "ot")[0].decode())[0]
        ours = build_ztext([(k, importer if t == IMPORTER else t) for k, t in self.entries])
        for t in ("ot", "nt"):
            self.assertEqual(blocks(ours, t), blocks(theirs, t))
            self.assertEqual(ours[f"{t}.czv"], theirs[f"{t}.czv"])


if __name__ == "__main__":
    unittest.main()
