"""Beta Code (Greek written in ASCII, as Perseus' texts have it) to Unicode.

    a)ga/ph  -> ἀγάπη        *)abraa/m -> Ἀβραάμ        a)/la^los -> ἄλᾰλος
"""

import re
import unicodedata

LETTERS = dict(zip("abgdezhqiklmncoprstufxywv", "αβγδεζηθικλμνξοπρστυφχψωϝ"))
# In the order they are written after the letter, so that composing keeps a
# vowel with its breathing and accent and leaves a length mark apart.
MARKS = {"+": "\u0308", ")": "\u0313", "(": "\u0314", "/": "\u0301", "\\": "\u0300", "=": "\u0342", "|": "\u0345", "^": "\u0306", "_": "\u0304", "?": "\u0323"}
ORDER = "".join(MARKS)
LENGTH = "^_"
WORD = re.compile(r"(\*?)([)(/\\=+|^_?]*)([A-Za-z])([)(/\\=+|^_?]*)")


def from_betacode(text):
    out, pos = [], 0
    while pos < len(text):
        m = WORD.match(text, pos)
        # Marks before a letter belong to it only after a capital's "*".
        if not m or (m[2] and not m[1]) or m[3].lower() not in LETTERS:
            out.append({"'": "’", ":": "·"}.get(text[pos], text[pos]))
            pos += 1
            continue
        capital, before, letter, after = m.groups()
        # A closing bracket that is no breathing: "(ba/qos)", "a(b)".
        while after.endswith(")") and (letter.lower() not in "aehiouwr" or set("()") & set(before + after[:-1])):
            after = after[:-1]
        end = pos + len(capital + before + letter + after)
        greek = LETTERS[letter.lower()]
        if capital or letter.isupper():
            greek = greek.upper()
        elif greek == "σ" and not re.match(r"-?[A-Za-z*]|'[a-z]", text[end:end + 2]):
            greek = "ς"
        out.append(greek + "".join(MARKS[c] for c in sorted(set(before + after), key=ORDER.index)))
        pos = end
    return unicodedata.normalize("NFC", "".join(out))


def without_length(text):
    """A headword without the marks for long and short vowels."""
    return unicodedata.normalize("NFC", re.sub("[\u0304\u0306]", "", unicodedata.normalize("NFD", text)))


def bare(text):
    """The letters alone: no accents, breathings, hyphens or case."""
    return "".join(c for c in unicodedata.normalize("NFD", text) if c.isalpha()).lower().replace("ς", "σ")
