"""Each module's documents: MODULE.md opens with why the module exists;
FIXES.md, where there is one, holds the generated list of corrections."""

import unittest

from swordtools.build import COUNTS_START, MODULES, QUIRKS_START


class DocumentsTest(unittest.TestCase):
    def test_module_md_opens_with_a_paragraph_and_links_to_the_corrections(self):
        for d in sorted(p.parent for p in MODULES.glob("*/module.toml")):
            with self.subTest(d.name):
                text = (d / "MODULE.md").read_text("utf-8")
                title, opening = text.split("\n\n")[:2]
                self.assertRegex(title, r"\A# [^\n]+\Z")
                self.assertRegex(opening, r"\A[A-Z]")
                self.assertIn(COUNTS_START, text)
                self.assertNotIn(QUIRKS_START, text)
                fixes = d / "FIXES.md"
                self.assertEqual("(FIXES.md)" in opening, fixes.exists())
                if fixes.exists():
                    self.assertIn("(MODULE.md)", fixes.read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
