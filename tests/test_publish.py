import tomllib
import unittest

from swordtools.publish import ROOT, branch_files


class PublishTest(unittest.TestCase):
    lists = tomllib.loads((ROOT / "publish.toml").read_text(encoding="utf-8"))

    def test_beta_holds_everything_stable_has(self):
        self.assertLessEqual(set(self.lists["stable"]), set(self.lists["beta"]))

    def test_modules_held_back_are_on_no_branch(self):
        self.assertFalse({"BDB", "UBSGreek", "UBSHebrew"} & {*self.lists["stable"], *self.lists["beta"]})

    def test_a_branch_lists_and_holds_its_modules(self):
        files = branch_files(["Dodson"])
        self.assertEqual(set(files), {"zip/Dodson.zip", "mods.d.tar.gz", "README.md"})
        self.assertIn("| Dodson | Dodson Greek-English Lexicon | 1.0.2 | Public Domain |", files["README.md"].decode())


if __name__ == "__main__":
    unittest.main()
