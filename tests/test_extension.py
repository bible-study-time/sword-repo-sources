"""Extension packs: carried files, ProvidesFont lines checked against the
pinned sources, and the computed InstallSize."""

import hashlib
import unittest

from swordtools.build import conf_fields
from swordtools.conf import render_conf
from swordtools.extension import extension_files, parse_provides_font

URL = "https://raw.githubusercontent.com/o/r/74f70358d4acfaf2f980bf2feb58ab7115cbbcbc/ofl/a/A-Regular.ttf"
CARRIED, FETCHED = b"carried font", b"fetched font bytes"


def config(**conf):
    sha = hashlib.sha256(FETCHED).hexdigest()
    base = {
        "ExtensionFormat": "1",
        "ExtensionType": "Fonts",
        "InstallSize": "computed",
        "ProvidesFont": ["B;fonts/B.ttf", f"A;{URL};sha256={sha}"],
        "ProvidesFontAxis": ["A;wght;100;900", "A;wdth;62.5;100", "B;wght;500;500"],
        "ProvidesFontRole": ["A;ara;primary", "B;hbo;auxiliary"],
    }
    base.update(conf)
    return {
        "module": {"name": "Pack", "conf_file": "pack.conf", "driver": "RawGenBook", "data_path": "modules/extensions/Pack/", "kind": "extension"},
        "conf": base,
        "sources": [
            {"file": "B.ttf", "url": "https://example.org/B.ttf", "sha256": hashlib.sha256(CARRIED).hexdigest()},
            {"file": "A-Regular.ttf", "url": URL, "sha256": sha, "fetch": True},
        ],
        "carry": [{"source": "B.ttf", "path": "fonts/B.ttf"}],
    }


BYTES = {"B.ttf": CARRIED, "A-Regular.ttf": FETCHED}


class ExtensionTest(unittest.TestCase):
    def test_carried_files_and_install_size(self):
        files, size, stats = extension_files(config(), BYTES)
        self.assertEqual(files, {"modules/extensions/Pack/fonts/B.ttf": CARRIED})
        # The downloaded font counts, though the zip doesn't hold it.
        self.assertEqual(size, len(CARRIED) + len(FETCHED))
        self.assertEqual(stats, {"fonts_carried": 1, "fonts_downloaded": 1, "carried_files": 1, "install_size": size})

    def test_computed_install_size_in_the_conf(self):
        c = config()
        conf = render_conf("Pack", conf_fields(c, 30)).decode()
        self.assertIn("\nInstallSize=30\n", conf)
        self.assertIn("\nDataPath=./modules/extensions/Pack/\nModDrv=RawGenBook\n", conf)
        self.assertIn("\nProvidesFont=B;fonts/B.ttf\nProvidesFont=A;", conf)
        with self.assertRaisesRegex(ValueError, "computed only"):
            conf_fields(c)

    def test_parse_provides_font(self):
        self.assertEqual(parse_provides_font("B;fonts/B.ttf"), ("B", "fonts/B.ttf", None))
        self.assertEqual(parse_provides_font(f"A;{URL};sha256=ab"), ("A", URL, "ab"))
        with self.assertRaises(ValueError):
            parse_provides_font("A;x;md5=ab")

    def test_mismatches_stop_the_build(self):
        cases = {
            "isn't carried": {"ProvidesFont": ["B;fonts/C.ttf"], "ProvidesFontRole": []},
            "isn't a pinned source": {"ProvidesFont": ["A;https://example.org/other.ttf;sha256=00"], "ProvidesFontRole": []},
            "differs": {"ProvidesFont": [f"A;{URL};sha256=00"], "ProvidesFontRole": []},
            "takes no sha256": {"ProvidesFont": ["B;fonts/B.ttf;sha256=00"], "ProvidesFontRole": []},
            "ProvidesFontRole": {"ProvidesFontRole": ["Z;ara;primary"]},
            "ProvidesFontAxis=Z": {"ProvidesFontAxis": ["Z;wght;100;900"]},
            "ProvidesFontAxis=B;opsz": {"ProvidesFontAxis": ["B;opsz;8;144"]},
            "ProvidesFontAxis=B;wght;900": {"ProvidesFontAxis": ["B;wght;900;100"]},
            "ProvidesFontAxis=B;wdth;75": {"ProvidesFontAxis": ["B;wdth;75"]},
        }
        for message, conf in cases.items():
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                extension_files(config(**conf), BYTES)
        c = config()
        del c["conf"]["ExtensionType"]
        with self.assertRaisesRegex(ValueError, "needs ExtensionType"):
            extension_files(c, BYTES)
