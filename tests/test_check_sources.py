"""The upstream source check, with fetches stubbed."""

import tempfile
import tomllib
import unittest
from pathlib import Path

from unittest import mock

from swordtools import check_sources
from swordtools.check_sources import check, latest_url, report

DODSON = Path(__file__).resolve().parent.parent / "modules/dodson"


class CheckSourcesTest(unittest.TestCase):
    def test_latest_url(self):
        pinned = "https://raw.githubusercontent.com/o/r/74f70358d4acfaf2f980bf2feb58ab7115cbbcbc/dir/a.csv"
        self.assertEqual(latest_url({"url": pinned}), "https://raw.githubusercontent.com/o/r/HEAD/dir/a.csv")
        self.assertEqual(latest_url({"url": "https://example.org/Dodson.zip"}), "https://example.org/Dodson.zip")
        self.assertEqual(latest_url({"url": pinned, "latest": "https://example.org/x"}), "https://example.org/x")

    def test_unchanged_changed_and_error(self):
        local = {s["file"]: (DODSON / "sources" / s["file"]).read_bytes()
                 for s in tomllib.loads((DODSON / "module.toml").read_text("utf-8"))["sources"]}

        def fake_fetch(url):
            name = url.rsplit("/", 1)[1]
            if name == "dodson.csv":
                return b"new contents"
            if name == "Dodson.zip":
                raise OSError("timed out")
            return local[name]

        status = {file: s for module, file, url, s in check(fake_fetch) if module == "dodson"}
        self.assertEqual(status["dodson.xml"], "unchanged")
        self.assertEqual(status["dodson.csv"], "changed")
        self.assertEqual(status["crosswire-Dodson.zip"], "error: timed out")
        text = report(check(fake_fetch))
        self.assertIn("`sources/dodson.csv`: changed", text)
        self.assertNotIn("dodson.xml", text)


    def test_unchecked_source_is_reported_not_flagged(self):
        source = {"file": "a.ttf", "url": "https://example.org/a.ttf", "sha256": "00", "check": False, "note": "the publisher refuses scripted downloads"}
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "m").mkdir()
            (Path(tmp) / "m" / "module.toml").write_text("")
            with mock.patch.object(check_sources, "load_config", lambda d: {"sources": [source]}), \
                 mock.patch.object(check_sources, "MODULES", Path(tmp)):
                results = check(lambda url: self.fail("fetched an unchecked source"))
        self.assertEqual(results, [("m", "a.ttf", "https://example.org/a.ttf", "not checked: the publisher refuses scripted downloads")])
        self.assertNotIn("a.ttf", report(results))
