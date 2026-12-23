"""zLD writer: round trip, and CrossWire's own Dodson 1.0 rebuilt byte for
byte (index, key records, block contents) from its own entries."""

import struct
import unittest
import zipfile
import zlib
from pathlib import Path

from swordtools.zld import build_zld, read_zld

CROSSWIRE = Path(__file__).resolve().parent.parent / "modules/dodson/sources/crosswire-Dodson.zip"


def crosswire_files():
    z = zipfile.ZipFile(CROSSWIRE)
    return {ext: z.read(f"modules/lexdict/zld/dodson/dodson.{ext}") for ext in ("idx", "dat", "zdx", "zdt")}


def blocks(files):
    out = []
    for i in range(0, len(files["zdx"]), 8):
        off, size = struct.unpack_from("<II", files["zdx"], i)
        out.append(zlib.decompress(files["zdt"][off:off + size]))
    return out


class ZldTest(unittest.TestCase):
    def test_round_trip_sorted_upper_case(self):
        entries = [("b", "second"), ("A", "first"), ("GK0001", "@LINK A"), ("ζ", "Greek key")]
        got = read_zld(build_zld(entries, entries_per_block=2))
        self.assertEqual(got, [("A", "first"), ("B", "second"), ("GK0001", "@LINK A"), ("Ζ", "Greek key")])

    def test_duplicate_key_rejected(self):
        with self.assertRaises(ValueError):
            build_zld([("a", "1"), ("A", "2")])

    def test_rebuilds_crosswire_dodson_byte_for_byte(self):
        original = crosswire_files()
        rebuilt = build_zld(read_zld(original))
        self.assertEqual(rebuilt["idx"], original["idx"])
        self.assertEqual(rebuilt["dat"], original["dat"])
        self.assertEqual(blocks(rebuilt), blocks(original))
        self.assertEqual(len(rebuilt["zdx"]), len(original["zdx"]))


if __name__ == "__main__":
    unittest.main()
