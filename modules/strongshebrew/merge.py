"""Strong's Hebrew dictionary: the pinned source into the module's TEI entries.

HebrewStrong.xml (Open Scriptures Hebrew Bible Project): per number the
word with its part of speech, pronunciation and transliteration, then
<source> (the derivation), <meaning>, whose <def> elements are the
definitions, and <usage> (the KJV renderings). <note> records what the
editors corrected; it is left out.

The corrections are listed in module.toml, each with the text it replaces.
See MODULE.md. Anything the merge doesn't recognise stops the build.
"""

import html
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter

LANG = "{http://www.w3.org/XML/1998/namespace}lang"
LANGUAGES = {"heb": "he", "arc": "arc", "x-pn": None}  # x-pn: a proper name
FIELDS = ("source", "meaning", "usage")

# The source's codes in words, after its own key (PartsOfSpeech.xml).
PARTS_OF_SPEECH = {
    "n": "noun", "n-m": "noun, masculine", "n-f": "noun, feminine",
    "n-pr": "proper noun", "n-pr-m": "proper noun, masculine",
    "n-pr-f": "proper noun, feminine", "n-pr-loc": "proper noun, place",
    "v": "verb", "a": "adjective", "a-m": "adjective, masculine",
    "a-f": "adjective, feminine", "a-gent": "adjective, gentilic",
    "adv": "adverb", "prep": "preposition", "conj": "conjunction",
    "inj": "interjection", "prt": "particle", "p": "personal pronoun",
    "pron": "pronoun", "d": "demonstrative pronoun",
    "dp": "demonstrative particle", "np": "negative particle",
    "i": "interrogative pronoun", "r": "relative pronoun",
    "x": "indefinite pronoun",
}

BOOKS = {
    "Genesis": "Gen", "Exodus": "Exod", "Numbers": "Num", "Deuteronomy": "Deut",
    "Joshua": "Josh", "Judges": "Judg", "1 Samuel": "1Sam", "2 Samuel": "2Sam",
    "1 Kings": "1Kgs", "2 Kings": "2Kgs", "1 Chronicles": "1Chr",
    "2 Chronicles": "2Chr", "Ezra": "Ezra", "Nehemiah": "Neh", "Esther": "Esth",
    "Job": "Job", "Psalm": "Ps", "Proverbs": "Prov", "Ecclesiastes": "Eccl",
    "Song of Solomon": "Song", "Isaiah": "Isa", "Jeremiah": "Jer",
    "Lamentations": "Lam", "Ezekiel": "Ezek", "Daniel": "Dan", "Hosea": "Hos",
    "Joel": "Joel", "Amos": "Amos", "Jonah": "Jonah", "Micah": "Mic",
    "Zephaniah": "Zeph", "Zechariah": "Zech",
}
# "Hosea 13:10,14"; "Psalm 61:title" (its superscription).
REFERENCE = re.compile(rf"\b({'|'.join(BOOKS)}) (\d+):(title|\d+(?:, ?\d+)*)")
# A verse's number in the Hebrew text, after the English reference (a mark by
# then): "Psalm 4:6 [7]".
HEBREW_NUMBER = re.compile("(?<=\u27e7 )[\\[(]\\d+[\\])]")


def esc(s):
    return html.escape(s, quote=False)


# ------------------------------------------------------------------ reading


def read_entries(path):
    """number -> the entry's XML, without the editors' notes, its line
    breaks as spaces, its text in Unicode NFC. Spaces within a field stay:
    they show where a sign was lost (restore_plus)."""
    text = unicodedata.normalize("NFC", path.read_text("utf-8"))
    found = re.findall(r'<entry id="H(\d+)">(.*?)</entry>', text, re.S)
    if len(found) != text.count("<entry "):
        raise ValueError("an entry of the source wasn't read")
    entries = {n.zfill(5): re.sub(r"\s*[\r\n]\s*", " ", body).strip() for n, body in found}
    if len(entries) != len(found):
        raise ValueError("a number has two entries")
    return entries


def replace_once(entries, strong, was, now, whole_word=False):
    rx = rf"(?<!\w){re.escape(was)}(?!\w)" if whole_word else re.escape(was)
    body, n = re.subn(rx, lambda _: now, entries[strong])
    if n != 1:
        raise ValueError(f"{strong}: {was!r} is there {n} times, not once")
    entries[strong] = body


def restore_plus(body, stats):
    """Strong's + before a rendering ("+ not escape"): the source lost most
    of them, leaving the spaces around. The number restored is the number the
    older e-text has."""
    def usage(m):
        text, n = re.subn(r"(?<!\+) {2,}(?!\+)", " + ", m[1])
        text, k = re.subn(r"^ +(?!\+)", "+ ", text)
        text, j = re.subn(r"\( (?=\))", "(+", text)
        text, i = re.subn(r"\( (?!\+)", "(+ ", text)
        stats["+ signs put back"] += n + k + j + i
        return f"<usage>{text}</usage>"
    return re.sub(r"<usage>(.*?)</usage>", usage, body)


def apply_corrections(entries, config, stats):
    stats["corrections listed in fixes"] = len(config["fixes"])
    for fix in config["fixes"]:
        replace_once(entries, fix["strong"], fix["was"], fix["now"])
    for strong, letters in config["stray_endings"].items():
        body, n = re.subn(rf"(?:(?<=\.)| ){letters}</usage>", "</usage>", entries[strong])
        if n != 1:
            raise ValueError(f"{strong}: the KJV renderings don't end in {letters!r}")
        entries[strong] = body
        stats["stray letters taken out"] += 1
    for strong in config["part_not_participle"]:
        replace_once(entries, strong, "participle</usage>", "part</usage>")
        stats["participle corrected to part"] += 1
    for strong, words in config["misspellings"].items():
        for was, now in words.items():
            replace_once(entries, strong, was, now, whole_word=True)
            stats["misspellings corrected"] += 1
    for strong, word in config["hyphens"].items():
        rx = rf"(?<!\w){word.replace('-', '')}(?!\w)"
        body, n = re.subn(rx, word, entries[strong], flags=re.I)
        if not n:
            raise ValueError(f"{strong}: {word} without its hyphen isn't there")
        if word[0].isupper():
            entries[strong] = body
        else:  # keeps a capital
            entries[strong] = re.sub(rx, lambda m: m[0][0] + word[1:], entries[strong], flags=re.I)
        stats["words with their hyphen back"] += 1


# ----------------------------------------------------------------- the text

SPACING = [
    (re.compile(r" {2,}"), " "),
    (re.compile(r"\( "), "("),
    (re.compile(r" (?=[,;.?)](?:\s|$|[,)]))"), ""),
]
# Elements stand between these while the text around them is tidied.
MARK = re.compile("\u27e6(\\d+)\u27e7")


class Entry:
    """One entry's text on its way to TEI."""

    def __init__(self, strong, config, stats):
        self.strong, self.config, self.stats = strong, config, stats
        self.elements = []

    def fail(self, why):
        raise ValueError(f"{self.strong}: {why}")

    def mark(self, xml):
        self.elements.append(xml)
        return f"\u27e6{len(self.elements) - 1}\u27e7"

    def field(self, element):
        """A field's running text as TEI."""
        out = [element.text or ""]
        for child in element:
            out += [self.child(child), child.tail or ""]
        return self.finish(self.tidy("".join(out)))

    def child(self, el):
        if len(el):
            self.fail(f"<{el.tag}> holds an element")
        text = el.text or ""
        if el.tag == "def":
            # A bracket or space at the edge belongs to the text around.
            before, word, after = re.fullmatch(r"(\s*)(.*?)(\s*)", text).groups()
            if word.count(")") == word.count("(") + 1 and word.endswith(")"):
                word, after = word[:-1], ")" + after
            if not word:
                return before + after
            if word.count("(") != word.count(")"):
                self.fail(f"uneven brackets in the definition {word!r}")
            self.stats["definitions marked"] += 1
            return before + self.mark(f'<def><hi rend="bold">{esc(word)}</hi></def>') + after
        if el.tag == "w" and el.get("src"):
            if not re.fullmatch(r"\d+a?", text):
                self.fail(f"a link reads {text!r}")
            target = el.get("src")[1:].zfill(5)
            if target.lstrip("0") != text.rstrip("a"):
                self.fail(f"the link {text} leads to {target}")
            self.stats["links to other entries"] += 1
            self.stats.setdefault("_targets", {}).setdefault(target, self.strong)
            if target == self.strong:
                self.stats.setdefault("_self", []).append(self.strong)
                return f"H{text}"
            return self.mark(f'<ref target="H{target[1:]}">H{text}</ref>')
        if el.tag == "w":
            self.stats["other Hebrew forms"] += 1
            return self.mark(f'<foreign xml:lang="he">{esc(text)}</foreign>{self.sound(el)}')
        self.fail(f"<{el.tag}> isn't known here")

    def sound(self, w):
        xlit, pron = w.get("xlit"), w.get("pron")
        return (f" <pron>{esc(xlit)}</pron>" if xlit else "") + (f" (<pron>{esc(pron)}</pron>)" if pron else "")

    def tidy(self, text):
        for rx, now in SPACING:
            text = rx.sub(now, text)
        text, n = re.subn(r"\bi\.e(?![.\w])", "i.e.", text)
        self.stats["full stops added after i.e"] += n
        return text.strip()

    def finish(self, text):
        for a, b in ("()", "[]"):
            level = 0
            for c in text:
                level += (c == a) - (c == b)
                if level < 0:
                    break
            if level:
                self.fail(f"uneven brackets: {MARK.sub(lambda m: re.sub('<[^>]*>', '', self.elements[int(m[1])]), text)}")
        for sign in "{}<>\u2014":
            if sign in text:
                self.fail(f"the sign {sign!r} in the text")
        text = REFERENCE.sub(self.verse, text)
        plain = MARK.sub("", HEBREW_NUMBER.sub("", text))
        plain = re.sub(r"\bH\d+\b", "", plain)
        allowed = self.config["plain_numbers"].get(self.strong, [])
        for number in re.findall(r"\d+", plain):
            if number not in allowed:
                self.fail(f"the number {number} is no link and no reference; if it shall stay so, add it to [plain_numbers]: {plain}")
        out, pos = [], 0
        for m in MARK.finditer(text):
            out += [esc(text[pos:m.start()]), self.elements[int(m[1])]]
            pos = m.end()
        return "".join(out + [esc(text[pos:])])

    def verse(self, m):
        self.stats["Bible references"] += 1
        book, chapter, verses = m.groups()
        osis = self.config["hebrew_verse_numbers"].get(m[0])
        if osis:
            self.stats.setdefault("_hebrew", set()).add(m[0])
        elif verses == "title":
            osis = f"{BOOKS[book]}.{chapter}"
        else:
            osis = " ".join(f"{BOOKS[book]}.{chapter}.{v.strip()}" for v in verses.split(","))
        return self.mark(f'<ref osisRef="{osis}">{m[0]}</ref>')

    def heading(self, w):
        codes = w.get("pos").split()
        for code in codes:
            if code not in PARTS_OF_SPEECH:
                self.fail(f"part of speech {code!r}")
        lang = LANGUAGES[w.get(LANG)]
        attribute = f' xml:lang="{lang}"' if lang else ""
        words = "; ".join(PARTS_OF_SPEECH[c] for c in codes)
        return f'<form><orth{attribute}>{esc(w.text)}</orth>{self.sound(w)}</form> · <pos norm="{" ".join(codes)}">{words}</pos>'


def closed(text):
    """The text without the punctuation that led on to the next field."""
    text = text.rstrip(" ;,")
    return text if re.search(r"\b(etc|i\.e)\.$", text) else text.removesuffix(".")


def quirks(config, stats):
    """FIXES.md's list of what the build puts right, every instance."""
    short = lambda n: str(int(n))
    several = lambda name: "; ".join(f"{short(n)} {v}" for n, v in config[name].items())
    return "\n".join([
        f"- **Stray letters after the KJV renderings** ({len(config['stray_endings'])}), most of them the letter that heads the next section of Strong's book: {several('stray_endings')}.",
        f"- **\"part\" written out as \"participle\"** ({len(config['part_not_participle'])}), as in \"fifth part\": " + ", ".join(map(short, config["part_not_participle"])) + ".",
        "- **Misprints**: " + "; ".join(f"{short(n)} {was} → {now}" for n, words in config["misspellings"].items() for was, now in words.items()) + ".",
        f"- **Hyphens lost at a line end** ({len(config['hyphens'])}): {several('hyphens')}.",
        "- **An entry linked to itself**, the number left as text: " + ", ".join(map(short, stats["_self"])) + ".",
        "- **Verses numbered as in the Hebrew text**, linked to the King James Version's: " + "; ".join(f"{k} → {v}" for k, v in config["hebrew_verse_numbers"].items()) + ".",
        "- **Other corrections** (`[[fixes]]`, with the text before and after): " + "; ".join(f"{short(f['strong'])} {f['why']}" for f in config["fixes"]) + ".",
    ])


def merge(module_dir, config):
    stats = Counter()
    entries = read_entries(config["source_paths"]["HebrewStrong.xml"])
    for strong, body in entries.items():
        body, n = re.subn(r"\s*<note>[^<]*</note>", "", body)
        stats["editors' notes left out"] += n
        entries[strong] = restore_plus(body, stats)
    apply_corrections(entries, config, stats)

    out = []
    for strong, body in sorted(entries.items()):
        entry = Entry(strong, config, stats)
        root = ET.fromstring(f"<entry>{body}</entry>")
        tags = [c.tag for c in root]
        if tags != [t for t in ("w", *FIELDS) if t in tags] or tags[0] != "w":
            entry.fail(f"its parts are {tags}")
        if any((c.tail or "").strip() for c in root):
            entry.fail("text between its parts")
        found = {c.tag: c for c in root}
        text = {tag: entry.field(found[tag]) if tag in found else "" for tag in FIELDS}
        derivation, meaning = (closed(text[f]) for f in ("source", "meaning"))
        kjv = text["usage"].rstrip(" ,")
        if kjv and kjv[-1] not in ".?)]":
            kjv += "."
        parts = [entry.heading(found["w"])]
        if meaning:
            parts.append(f"<sense>{meaning}</sense>")
        else:
            stats["without a meaning"] += 1
        if derivation:
            parts.append(f'<hi rend="italic">Derivation:</hi> <etym>{derivation}</etym>')
        else:
            stats["without a derivation"] += 1
        if kjv:
            parts.append(f'<hi rend="italic">KJV:</hi> <cit type="translation">{kjv}</cit>')
        else:
            stats["without KJV renderings"] += 1
        out.append((["H" + strong[1:]], "<lb/>".join(parts)))
    missing = {t: s for t, s in stats["_targets"].items() if t not in entries}
    if missing:
        raise ValueError(f"links to numbers without an entry (number: linked from): {missing}")
    unused = set(config["hebrew_verse_numbers"]) - stats["_hebrew"]
    if unused:
        raise ValueError(f"[hebrew_verse_numbers] names references that aren't there: {unused}")
    counts = {k: v for k, v in sorted(stats.items()) if not k.startswith("_")}
    return out, {"entries": len(out), **counts, "quirks_md": quirks(config, stats)}
