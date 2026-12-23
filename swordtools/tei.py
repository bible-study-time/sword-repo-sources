"""The committed TEI file a dictionary module is built from.

It is the module in plain text, so every change to the module shows as a
readable diff. One entry per line, in key order:

    <entryFree n="G0680|GK0721">...</entryFree>

``n`` holds the entry's key, then any extra keys separated by ``|``; each
extra key becomes an ``@LINK`` entry pointing at the first. The entry is
stored in the module as written, except that ``n`` keeps only its own key.

In a Strong's lexicon (Feature=GreekDef or HebrewDef) an entry is stored
under the bare five-digit number, CrossWire's StrongsGreek/StrongsHebrew
form (``00025``), and its ``G0025`` key links there (see
``strongs_number_keys``).
"""

import html
import re
import xml.etree.ElementTree as ET

TEI_NS = "http://www.crosswire.org/2013/TEIOSIS/namespace"
ENTRY_RE = re.compile(r'<entryFree n="([^"]+)"(.*?)</entryFree>', re.S)
STRONGS_KEY = re.compile(r"[GH](\d{4,5})")
STRONGS_TARGET = re.compile(r'<ref target="[GH](\d{4,5})"')


def strongs_number_keys(entries):
    """A Strong's lexicon's entries with each plain Strong's key (G0025,
    H0001, or an extended lexicon's G20077) joined by its five-digit
    number (00025, 20077), which comes first, so the entry is stored there
    and every other key links to it; a link to another entry
    (<ref target="G0026">) goes to the number too.

    JSword guesses how to spell a Strong's key from the first key its
    binary search reads (about the middle of the index): ``G0025`` if that
    key looks like one, else ``00025``. It applies the same guess to a
    link's target, so an entry stored under ``G0025`` with ``00025``
    linking to it loops forever when the guess is ``00025``. A five-digit
    key is never rewritten, so storing entries there finds them either
    way. SWORD pads a request to the same two forms (``G25`` to ``G0025``,
    ``25`` to ``00025``)."""
    out, seen = [], set()
    for keys, inner in entries:
        numbers = [m[1].zfill(5) for m in map(STRONGS_KEY.fullmatch, keys) if m]
        keys = numbers + list(keys)
        clash = seen.intersection(keys)
        if clash or len(set(keys)) != len(keys):
            raise ValueError(f"key used twice: {sorted(clash) or keys}")
        seen.update(keys)
        out.append((keys, STRONGS_TARGET.sub(lambda m: f'<ref target="{m[1].zfill(5)}"', inner)))
    out.sort(key=lambda e: e[0][0])
    return out


def render_tei(entries, title):
    """entries: [(keys, inner)] -- keys a list (main key first), inner the
    XML between the entryFree tags. Returns the file's text."""
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<TEI xmlns="{TEI_NS}">',
        f"<teiHeader><fileDesc><titleStmt><title>{html.escape(title, quote=False)}</title></titleStmt></fileDesc></teiHeader>",
        "<text><body>",
    ]
    for keys, inner in entries:
        lines.append(f'<entryFree n="{"|".join(keys)}">{inner}</entryFree>')
    lines += ["</body></text>", "</TEI>", ""]
    return "\n".join(lines)


def module_entries(tei_text):
    """The (key, text) pairs to store: each entry under its main key, and
    an @LINK entry per extra key. Raises on malformed XML."""
    ET.fromstring(tei_text.encode("utf-8"))
    out = []
    for m in ENTRY_RE.finditer(tei_text):
        main, *extra = m.group(1).split("|")
        out.append((main, f'<entryFree n="{main}"{m.group(2)}</entryFree>'))
        out.extend((k, f"@LINK {main}") for k in extra)
    return out
