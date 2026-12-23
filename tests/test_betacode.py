import unittest

from swordtools.betacode import bare, from_betacode, without_length


class BetaCode(unittest.TestCase):
    def test_words(self):
        for beta, greek in {
            "a)ga/ph": "ἀγάπη",
            "*)abraa/m": "Ἀβραάμ",
            "*(ierousalh/m": "Ἱερουσαλήμ",
            "w(=|": "ᾧ",
            "prau+/s": "πραΰς",
            "o(/t' h)ga/pa nekrou/s": "ὅτ’ ἠγάπα νεκρούς",
            "a)ga/p-hs": "ἀγάπ-ης",
        }.items():
            self.assertEqual(from_betacode(beta), greek)

    def test_brackets_are_not_breathings(self):
        self.assertEqual(from_betacode("(baqu/s)"), "(βαθύς)")

    def test_length_marks(self):
        self.assertEqual(without_length(from_betacode("a)/la^los")), "ἄλαλος")
        self.assertEqual(from_betacode("[a^]"), "[ᾰ]")

    def test_bare(self):
        self.assertEqual(bare("Λόγ-ος"), "λογοσ")


if __name__ == "__main__":
    unittest.main()
