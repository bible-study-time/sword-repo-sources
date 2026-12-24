"""The OSIS text of a Bible module, and what a SWORD module stores of it.

A Bible's merge.py returns its verses as (osisID, before, text): ``before``
is what stands ahead of the verse's own text (a psalm's superscription),
``text`` its marked-up words. render_osis writes them as an OSIS document
(osis2mod's input), one verse per line; module_entries reads that document
back into the entries of the module, the same osis2mod makes of it
(tests/test_ztext.py compares the two). It reads only documents of this
shape; osis2mod's handling of paragraphs, quotes and the rest isn't
rebuilt here.

A commentary's merge.py returns (osisID, text), the osisID a book's, a
chapter's or a verse's. render_commentary writes each as an OSIS section
about that place, one per line; the module stores what is in the section.
"""

import re
import unicodedata
from xml.sax.saxutils import escape

IMPORTER = '<milestone type="x-importer" subType="study-app-data" n="1"/>'


def attr(value):
    return escape(value, {'"': "&quot;"})


def element(name, text, **attrs):
    """One element, its attributes in alphabetical order, as osis2mod
    stores them; an empty or missing one is left out. A trailing "_" in an
    attribute's name is dropped (type_)."""
    given = sorted((k.rstrip("_"), v) for k, v in attrs.items() if v)
    start = name + "".join(f' {k}="{attr(v)}"' for k, v in given)
    return f"<{start}/>" if text is None else f"<{start}>{text}</{name}>"


def header_lines(name, title, lang, versification):
    return [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<osis xmlns="http://www.bibletechnologies.net/2003/OSIS/namespace" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
        'xsi:schemaLocation="http://www.bibletechnologies.net/2003/OSIS/namespace http://www.bibletechnologies.net/osisCore.2.1.1.xsd">',
        f'<osisText osisIDWork="{attr(name)}" osisRefWork="Bible" xml:lang="{lang}">',
        f'<header><work osisWork="{attr(name)}"><title>{escape(title)}</title><identifier type="OSIS">Bible.{attr(name)}</identifier>'
        f"<refSystem>Bible.{versification}</refSystem></work></header>",
    ]


def render_osis(verses, name, title, lang, versification="KJV"):
    lines = header_lines(name, title, lang, versification)
    book = chapter = None
    for osis_id, before, text in verses:
        b, c, _ = osis_id.split(".")
        if (b, c) != (book, chapter):
            if chapter:
                lines.append("</chapter>")
            if b != book:
                if book:
                    lines.append("</div>")
                lines.append(f'<div osisID="{b}" type="book">')
            lines.append(f'<chapter osisID="{b}.{c}">')
            book, chapter = b, c
        if before:
            lines.append(unicodedata.normalize("NFC", before))
        if "\n" in before + text or text != text.strip():
            raise ValueError(f"{osis_id}: a verse is one line, without spaces at its ends")
        lines.append(f'<verse osisID="{osis_id}">{unicodedata.normalize("NFC", text)}</verse>')
    lines += ["</chapter>", "</div>", "</osisText>", "</osis>"]
    return "\n".join(lines) + "\n"


VERSE_RE = re.compile(r'<verse osisID="([^"]+)">(.*)</verse>')
BOOK_RE = re.compile(r'<div osisID="([^"]+)" type="book">')
CHAPTER_RE = re.compile(r'<chapter osisID="([^"]+)">')


def module_entries(osis_text, nt_books=()):
    """[(key, text)] for swordtools.ztext, from render_osis's document.
    ``nt_books``: the New Testament's books, whose first gets the
    testament's own mark of what built the module, as the Old's does."""
    entries, seen = [], set()
    last = book = chapter = book_sid = chapter_sid = None
    before, number, preverse = [], 0, 0

    def add_to_last(text):
        entries[last] = (entries[last][0], entries[last][1] + text)

    for line in osis_text.split("</header>\n", 1)[1].splitlines():
        if m := VERSE_RE.fullmatch(line):
            text, number = m[2], number + 1  # osis2mod counts verses too
            if before:
                preverse += 1
                text = (f'<div type="x-milestone" subType="x-preverse" sID="pv{preverse}"/>' + " ".join(before)
                        + f' <div type="x-milestone" subType="x-preverse" eID="pv{preverse}"/>' + text)
                before = []
            entries.append((m[1], text))
            last = len(entries) - 1
        elif m := BOOK_RE.fullmatch(line):
            book, number = m[1], number + 1
            book_sid = f"gen{number}"
            testament = "nt:" if book in nt_books else "ot:"
            if testament not in seen:
                seen.add(testament)
                entries.append((testament, IMPORTER))
            entries.append((book, f'<div osisID="{book}" sID="{book_sid}" type="book"/> '))
        elif m := CHAPTER_RE.fullmatch(line):
            chapter, number = m[1], number + 1
            chapter_sid = f"gen{number}"
            entries.append((chapter, f'<chapter osisID="{chapter}" sID="{chapter_sid}"/> '))
        elif line == "</chapter>":
            add_to_last(f' <chapter eID="{chapter_sid}" osisID="{chapter}"/>')
        elif line == "</div>":
            add_to_last(f' <div eID="{book_sid}" osisID="{book}" type="book"/>')
        elif line in ("</osisText>", "</osis>"):
            break
        else:
            before.append(line)
    return entries


def render_commentary(entries, name, title, lang, versification="KJV"):
    lines = [*header_lines(name, title, lang, versification), '<div type="commentary">']
    for osis_id, text in entries:
        if "\n" in text or text != text.strip():
            raise ValueError(f"{osis_id}: an entry is one line, without spaces at its ends")
        lines.append(f'<div type="section" annotateType="commentary" annotateRef="{osis_id}">{unicodedata.normalize("NFC", text)}</div>')
    lines += ["</div>", "</osisText>", "</osis>"]
    return "\n".join(lines) + "\n"


SECTION_RE = re.compile(r'<div type="section" annotateType="commentary" annotateRef="([^"]+)">(.*)</div>')


def commentary_entries(osis_text):
    """[(key, text)] for swordtools.ztext, from render_commentary's document."""
    return [m.groups() for m in map(SECTION_RE.fullmatch, osis_text.splitlines()) if m]
