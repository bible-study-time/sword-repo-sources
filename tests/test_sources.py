"""Pinned sources: committed ones are checked, fetched ones are downloaded
once into the cache and checked, with the download stubbed."""

import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from swordtools import sources


def pinned(data, **extra):
    return dict(file="a.json", url="https://example.org/a.json", sha256=hashlib.sha256(data).hexdigest(), **extra)


class SourcesTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.module = self.root / "modules" / "m"
        (self.module / "sources").mkdir(parents=True)
        patcher = mock.patch.object(sources, "CACHE", self.root / ".cache" / "sources")
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_committed_source_is_checked(self):
        (self.module / "sources" / "a.json").write_bytes(b"pinned")
        self.assertEqual(sources.source_path(self.module, pinned(b"pinned")), self.module / "sources" / "a.json")
        with self.assertRaisesRegex(ValueError, "sha256"):
            sources.source_path(self.module, pinned(b"other"))

    def test_fetched_source_is_downloaded_once(self):
        calls = []

        def fetch(url):
            calls.append(url)
            return b"pinned"

        s = pinned(b"pinned", fetch=True)
        path = sources.source_path(self.module, s, fetch)
        self.assertEqual(path, self.root / ".cache" / "sources" / "m" / "a.json")
        self.assertEqual(path.read_bytes(), b"pinned")
        self.assertEqual(sources.source_path(self.module, s, fetch), path)
        self.assertEqual(calls, ["https://example.org/a.json"])

    def test_fetched_source_with_other_bytes_is_refused_and_not_cached(self):
        with self.assertRaisesRegex(ValueError, "sha256"):
            sources.source_path(self.module, pinned(b"pinned", fetch=True), lambda url: b"changed upstream")
        self.assertFalse((self.root / ".cache" / "sources" / "m" / "a.json").exists())


if __name__ == "__main__":
    unittest.main()
