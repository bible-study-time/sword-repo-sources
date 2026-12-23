"""Abbott-Smith (STEPBible's edition): merge the pinned sources into the
module's TEI entries.

- TBESG.txt (STEPBible, Tyndale House): the text -- one row per extended
  Strong's number, with the word, its transliteration, part of speech, a
  short gloss and an article in an HTML-like markup of its own.
- abbott-smith.tei.xml (translatable-exegetical-tools): the public-domain
  TEI of the same lexicon. Only its marks are used: which words of an
  Abbott-Smith article are glosses, which STEPBible's file shows as bold
  text along with headings and quoted phrases.

See MODULE.md for the rules. Anything the merge doesn't recognise stops the
build.
"""

import html
import re
import unicodedata
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

COLUMNS = ["eStrong", "dStrong", "uStrong", "Greek", "Transliteration", "Morph", "Gloss"]
GREEK = "\u0370-\u03ff\u1f00-\u1fff"
HEBREW = "\u0590-\u05ff\ufb1d-\ufb4f"
GREEK_CHAR = re.compile(f"[{GREEK}]")
MARKS = "\u0300-\u036f\u2019\u02bc"
SCRIPT_RUN = re.compile(
    f"(?P<grc>(?<![^\\W\\d_])-?[{GREEK}][{GREEK}{MARKS}]*(?:(?:[ ,.]+-?|-)[{GREEK}][{GREEK}{MARKS}]*)*-?)"
    f"|(?P<he>[{HEBREW}]+(?:[ ,]+[{HEBREW}]+)*)")
TAG = re.compile(r"<(/?)([A-Za-z]+)([^<>]*)>")
WORD = re.compile(r"[^\W_]+(?:['\u2019-][^\W_]+)*", re.U)
SOURCES = {"AS": "Abbott-Smith", "ML": "Middle Liddell"}


def esc(s):
    return html.escape(s, quote=False)


def nfc(s):
    return unicodedata.normalize("NFC", s)


def plain(greek):
    """A headword to compare by: "ἀνα-φέρω " is "ἀναφέρω"."""
    return nfc(greek).replace("-", "").strip()


def by_number(code):
    """Sorts G2424G by number, then letter."""
    m = re.fullmatch(r"([GH])(\d+)([A-Z]?)", code)
    return int(m[2]), m[3]


# ------------------------------------------------------------------ sources


def read_rows(path):
    """The table's rows, each a dict of its columns plus Meaning."""
    lines = Path(path).read_text("utf-8-sig").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("eStrong\tdStrong\t"))
    rows = []
    for n, line in enumerate(lines[start + 1:], start + 2):
        cells = line.split("\t")
        if not cells[0].strip() or set(line.strip()) == {"="}:
            continue
        if len(cells) < 8 or any(c.strip() for c in cells[8:]) or not re.fullmatch(r"G\d{4,5}", cells[0]):
            raise ValueError(f"TBESG line {n}: not a row of 8 columns: {line[:80]!r}")
        rows.append({**{c: nfc(v.strip()) for c, v in zip(COLUMNS, cells)}, "Meaning": nfc(cells[7])})
    return rows


def read_marks(path):
    """The TEI's words and glosses: {Strong's number or headword: [(words,
    gloss spans)]}, a span being (first word, last word). A gloss in the
    <etym> is the meaning of another word, the root or the compound's part
    ("(< στέφω, to encircle)"), and is left out."""
    text = re.sub(r"<!--.*?-->", "", Path(path).read_text("utf-8"), flags=re.S)
    out = defaultdict(list)
    for m in re.finditer(r'<entry\b[^>]*?\bn="([^"]*)"[^>]*>(.*?)</entry>', text, re.S):
        body = re.sub(r'<note type="occurrencesNT">.*?</note>|<ref osisRef.*?</ref>', " ", m[2], flags=re.S)
        words, spans, open_at, etym = [], [], None, False
        for part in re.split(r"(<[^>]+>)", body):
            if part in ("<etym>", "</etym>"):
                etym = part == "<etym>"
            elif part.startswith("<gloss"):
                open_at = len(words)
            elif part == "</gloss>":
                if len(words) > open_at and not etym:
                    spans.append((open_at, len(words) - 1))
            elif not part.startswith("<"):
                words += [w.lower() for w in WORD.findall(nfc(html.unescape(part)))]
        head, *numbers = m[1].split("|")
        entry = (words, spans)
        for k in {plain(head), *("G%04d" % int(d) for n in numbers for d in re.findall(r"G(\d+)", n))}:
            out[k].append(entry)
    return out


# ------------------------------------------------------------- references


VERSE = re.compile(
    r"(?:(?P<ch>\d+)\s*[:.]\s*)?\[?(?P<v>\d+)\]?(?P<ff>(?:ff?\.?|[a-e])(?![a-z]))?"
    r"(?:-(?:(?P<ch2>\d+)[:.])?(?P<v2>\d+))?")
# "44(45):15": the Septuagint's chapter, then the English Bible's, which
# the tag's value has.
DOUBLE_CHAPTER = re.compile(r"(\d+) ?\((\d+)\):(\d+)")
BOOK = re.compile(r"([1-4]?[A-Z][A-Za-z]+)\.")
KEPT_LEAD = re.compile(r"LXX|TH|[Ii]b\.")


def verses(text, one_chapter):
    """[(match, (chapter, verse, end chapter, end verse))], a verse without
    a chapter taking the one before it."""
    out, chapter = [], 1 if one_chapter else None
    for m in VERSE.finditer(text):
        chapter = int(m["ch"]) if m["ch"] else chapter
        first = (chapter, int(m["v"]))
        if m["ch2"]:
            chapter = int(m["ch2"])
        out.append((m, first + ((chapter, int(m["v2"])) if m["v2"] else (None, None))))
    return out


class References:
    """STEPBible's <ref='Heb.5.4; 7.11'>Heb.5:4, 7:11</ref> as one TEI
    reference per verse. The verses of the value and of the printed text
    must agree."""

    def __init__(self, config, q):
        self.books = config["books"]
        self.septuagint = config["septuagint_books"]
        self.one_chapter = set(config["one_chapter_books"])
        self.q = q

    def label(self, osis):
        return "Pss. Sol." if osis == "PssSol" else re.sub(r"^(\d)", r"\1 ", osis)

    def value(self, raw, where):
        out, book = [], None
        for segment in raw.split(";"):
            segment = segment.strip()
            if not segment:
                continue
            m = BOOK.match(segment)
            if m:
                code = m[1]
                if code not in self.books and code not in self.septuagint:
                    raise ValueError(f"{where}: book {code!r} not in module.toml [books]")
                book = self.books.get(code) or self.septuagint[code]
                segment = segment[m.end():]
            if not book:
                raise ValueError(f"{where}: no book in {raw!r}")
            for i, (_, v) in enumerate(verses(segment, book in self.one_chapter)):
                if not v[0]:
                    raise ValueError(f"{where}: no chapter in {raw!r}")
                out.append((book, bool(m) and i == 0, *v))
        return out

    def link(self, ref, text):
        book, _, ch, v, ch2, v2 = ref
        if book in self.septuagint.values():
            self.q["septuagint"] += 1
            return f'<bibl type="septuagint">{esc(text)}</bibl>'
        self.q["verse_references"] += 1
        end = f"-{book}.{ch2}.{v2}" if v2 else ""
        return f'<ref osisRef="{book}.{ch}.{v}{end}">{esc(text)}</ref>'

    def tei(self, raw, text, where):
        refs = self.value(raw, where)
        text = " ".join(text.split())
        first_digit = re.match(r"\s*(?:[1-4](?= ?[A-Z]))?\D*", text).end()
        lead, rest = text[:first_digit], text[first_digit:]
        keep = lead if KEPT_LEAD.search(lead) else None
        m = DOUBLE_CHAPTER.match(rest)
        if m and len(refs) == 1:
            if refs[0][2:4] != (int(m[2]), int(m[3])):
                raise ValueError(f"{where}: {raw!r} is printed {text!r}")
            return self.link(refs[0], f"{self.label(refs[0][0])} {m[0]}") + esc(rest[m.end():])
        printed = verses(rest, refs[0][0] in self.one_chapter)
        if [r[2:] for r in refs] != [v for _, v in printed]:
            raise ValueError(f"{where}: {raw!r} is printed {text!r}")
        out, last = [], 0
        for i, (ref, (m, _)) in enumerate(zip(refs, printed)):
            between = rest[last:m.start()]
            shown = re.sub(r"\s*[:.]\s*(?=\d)", ":", m[0])
            if i == 0:
                shown = (keep if keep else self.label(ref[0]) + " ") + shown
            else:
                if ref[1]:  # a further book named in the value
                    between = re.sub(r"[1-4]?[A-Z][A-Za-z]*\.?\s*$", "", between)
                    shown = f"{self.label(ref[0])} {shown}"
                if re.search(r"[^\W\d]", between):
                    raise ValueError(f"{where}: words between references in {text!r}")
                between = between or ", "
            # a full stop or bracket the source left inside
            out += [esc(between), self.link(ref, shown)]
            last = m.end()
        return "".join(out) + esc(rest[last:])


# ---------------------------------------------------------------- articles


class Text:
    """A run of text with its styles; bold is the run's own number, so
    pieces of one bold phrase are known to belong together."""

    def __init__(self, s, bold=None, italic=False):
        self.s, self.bold, self.italic = s, bold, italic


class Mark:
    """Anything else: a line break, a sense, a reference or an element's
    start or end. `xml` is what is written for it."""

    def __init__(self, kind, xml="", label=None):
        self.kind, self.xml, self.label = kind, xml, label


SENSE_LABEL = re.compile(r"__(\((?:with|[a-z]{1,3}|\d+|[α-ω])\)|[IVX]+\.|\d+\.?|[α-ω](?![α-ω]))?\s*")
ML_LABEL = re.compile(r"(\d+)\.(?:\s+|$)")
LABEL_STYLES = [
    re.compile(p) for p in
    (r"[IVX]+\.", r"\d+\.?", r"\((?:i|ii|iii|iv|v)\)", r"\([a-z]\)", r"\(\d+\)", r"\(?[α-ω]\)?")]


def label_style(label, where):
    for i, style in enumerate(LABEL_STYLES):
        if style.fullmatch(label):
            return i
    raise ValueError(f"{where}: sense label {label!r}")


class Article:
    """One row's Meaning, read into Text and Mark items."""

    def __init__(self, meaning, where, merge):
        self.where, self.merge, self.q = where, merge, merge.q
        m = re.search(r"\((AS|ML)\)\s*$", meaning)
        self.source = m[1] if m else None
        self.items = self.parse(meaning[:m.start()] if m else meaning)
        self.split_senses()

    def parse(self, s):
        items, stack, bold, italic, pos, runs = [], [], None, 0, 0, 0
        out = lambda t: t and items.append(Text(t, bold, italic > 0))
        text = lambda t: self.merge.clean(html.unescape(re.sub(r"\s+", " ", t)), self.where)
        while pos < len(s):
            m = TAG.search(s, pos)
            if not m:
                out(text(s[pos:]))
                break
            out(text(s[pos:m.start()]))
            pos, closing, tag, attrs = m.end(), bool(m[1]), m[2].lower(), m[3].strip()
            if tag in ("br", "lb"):
                items.append(Mark("break"))
                continue
            if tag == "ref":
                value = re.fullmatch(r"='([^']*)'", attrs)
                end = s.find("</ref>", pos)
                if closing or not value or end < 0 or "<" in s[pos:end]:
                    raise ValueError(f"{self.where}: reference {s[m.start():m.start() + 80]!r}")
                items.append(Mark("ref", self.merge.refs.tei(value[1], s[pos:end], self.where)))
                pos = end + len("</ref>")
                continue
            if tag == "a":
                cite = re.fullmatch(r'href="javascript:void\(0\)" title="([^"]*)"', attrs)
                end = s.find("</a>", pos)
                date = re.sub(r"^Refs ", "", s[pos:end]).strip()
                if not cite or "<" in date:
                    raise ValueError(f"{self.where}: link {s[m.start():m.start() + 80]!r}")
                items.append(Mark("bibl", self.author(cite[1], date)))
                self.q["classical_citations"] += 1
                pos = end + len("</a>")
                continue
            if tag == "date":
                end = s.find("</date>", pos)
                inner = re.fullmatch(r"(?:<i>variant</i> dates|Refs ([^<]*))<author>([^<]*)</author>", s[pos:end])
                if not inner:
                    raise ValueError(f"{self.where}: date {s[pos:end]!r}")
                items.append(Mark("bibl", self.author(inner[2], inner[1])))
                if inner[1]:
                    self.q["classical_citations"] += 1
                else:
                    self.q["undated"].append(self.where)
                pos = end + len("</date>")
                continue
            if closing:
                if not stack or stack.pop() != tag:
                    raise ValueError(f"{self.where}: </{tag}> closes nothing")
            else:
                stack.append(tag)
            if tag == "b":
                runs += not closing
                bold = None if closing else runs
            elif tag == "i":
                italic += -1 if closing else 1
            elif tag in ("re", "note", "author", "def", "corr"):
                name = "bibl" if tag == "author" else tag
                items.append(Mark("end" if closing else "start", f"</{name}>" if closing else f"<{name}>"))
            elif tag != "greek":  # its Greek is marked like any other
                raise ValueError(f"{self.where}: unknown tag <{tag}>")
        if stack:
            raise ValueError(f"{self.where}: <{stack[-1]}> not closed")
        return items

    def author(self, name, date):
        name = self.merge.clean(name.strip(), self.where)
        return f"<bibl><author>{esc(name)}</author>{', ' + esc(date) if date else ''}</bibl>"

    def split_senses(self):
        """Sense labels, "__1." in Abbott-Smith's articles and "1. " at the
        start of a line in the others, become sense marks."""
        out, line_start, expected = [], True, 1
        for it in self.items:
            if isinstance(it, Mark):
                line_start = it.kind == "break" or (line_start and it.kind == "start")
                out.append(it)
                continue
            s = it.s
            m = ML_LABEL.match(s.lstrip()) if line_start and it.bold is None and self.source else None
            if m and int(m[1]) < expected:
                raise ValueError(f"{self.where}: sense {m[1]} after sense {expected - 1}")
            if m:
                out.append(Mark("sense", label=m[1] + "."))
                if int(m[1]) > expected:
                    self.q["number_missing"].append((self.where, expected, int(m[1]) - 1))
                expected = int(m[1]) + 1
                s = s.lstrip()[m.end():]
                if self.source == "AS":
                    self.q["plain_labels"].append(self.where)
            last = 0
            for m in SENSE_LABEL.finditer(s):
                if m.start() > last:
                    out.append(Text(s[last:m.start()], it.bold, it.italic))
                last, label = m.end(), m[1]
                if not label:
                    self.q["empty_label"].append(self.where)
                    continue
                if label == "(with)":
                    label = "(c)"
                    self.q["with_labels"].append(self.where)
                out.append(Mark("sense", label=label))
            if s[last:]:
                out.append(Text(s[last:], it.bold, it.italic))
            line_start = line_start and not s.strip()
        self.items = out

    # ---- glosses

    def words(self):
        """[(word, item index, start, end)] of the article's own text."""
        return [(m[0].lower(), i, m.start(), m.end())
                for i, it in enumerate(self.items) if isinstance(it, Text) for m in WORD.finditer(it.s)]

    def mark_glosses(self, entries):
        """Finds the source's glosses in this article: {item index: [(start,
        end, gloss number)]}. `entries` are the TEI's entries for the word;
        None for a Middle Liddell article, whose bold runs are its
        translations."""
        spans, n = defaultdict(list), 0
        if self.source == "ML":
            for i, it in enumerate(self.items):
                if isinstance(it, Text) and it.bold and not GREEK_CHAR.search(it.s) and WORD.search(it.s):
                    lead = len(it.s) - len(it.s.lstrip(" ,;:."))
                    spans[i].append((lead, len(it.s.rstrip(" ,;:.")), n))
                    n += 1
            self.q["glosses"] += n
            return spans
        mine = self.words()
        if not mine:
            return spans
        compare = lambda entry: SequenceMatcher(None, [w[0] for w in mine], entry[0], autojunk=False)
        compared = [(m.ratio(), m, *e[::-1]) for e in entries for m in [compare(e)]]
        if max((c[0] for c in compared), default=0) < 0.25:
            # only a "see ..." under this word: the entry with most words in common
            entry = self.merge.closest({w[0] for w in mine})
            if entry:
                m = compare(entry)
                compared.append((m.ratio(), m, *entry[::-1]))
        best = max(compared, key=lambda c: c[0], default=None)
        if not best:
            self.q["no_tei_entry"].append(self.where)
            return spans
        at = {b + k: a + k for a, b, size in best[1].get_matching_blocks() for k in range(size)}
        used = -1
        for first, last in best[2]:
            a, b = at.get(first), at.get(last)
            if a is None or b is None or a <= used or abs((b - a) - (last - first)) > 2 or not self.unbroken(mine[a][1], mine[b][1]):
                self.q["glosses_not_found"].append((self.where, " ".join(best[3][first:last + 1])))
                continue
            used = b
            for i in range(mine[a][1], mine[b][1] + 1):
                start = mine[a][2] if i == mine[a][1] else 0
                end = mine[b][3] if i == mine[b][1] else len(self.items[i].s)
                spans[i].append((start, end, n))
            n += 1
        self.q["glosses"] += n
        return spans

    def unbroken(self, i, j):
        return all(isinstance(it, Text) for it in self.items[i:j + 1])

    # ---- output

    def headword(self, greek):
        """Takes the article's opening line, "ἀγαπάω, -ῶ,", as the entry's
        form when it opens with the row's own headword; else None."""
        i = 0
        while i < len(self.items) and (isinstance(self.items[i], Text) and not self.items[i].s.strip()):
            i += 1
        if i == len(self.items) or not isinstance(self.items[i], Text) or not self.items[i].bold or self.items[i].s.strip() != greek:
            return None
        end = i + 1
        while end < len(self.items) and not (isinstance(self.items[end], Mark) and self.items[end].kind in ("break", "sense")):
            end += 1
        rest = Article.__new__(Article)
        rest.items, rest.source, rest.where, rest.merge, rest.q = self.items[i + 1:end], None, self.where, self.merge, self.q
        space = " " if self.items[i].s.endswith(" ") else ""
        self.items = self.items[end:]
        tail = rest.render({}, count_bold=False)
        return re.sub(r"[\s,;]+$", "", f"<orth>{esc(greek)}</orth>{'' if tail[:1] in ',;.:' else space}{tail}")

    def render(self, spans, count_bold=True):
        glossed = {self.items[i].bold for i, s in spans.items() if s and self.items[i].bold}
        out, gloss = [], None

        def switch(to):
            nonlocal gloss
            if gloss is not None and to != gloss:
                out.append("</gloss>")
            if to is not None and to != gloss:
                out.append("<gloss>")
            gloss = to

        senses, ranks = [], {}
        for i, it in enumerate(self.items):
            if isinstance(it, Mark):
                switch(None)
                if it.kind == "sense":
                    style = label_style(it.label, self.where)
                    level = ranks.setdefault(style, len(ranks))
                    while senses and senses[-1] >= level:
                        senses.pop()
                        out.append("</sense>")
                    senses.append(level)
                    # SWORD and the reader write the full stop themselves
                    out.append(f'<lb/><sense n="{it.label.rstrip(".")}">')
                    self.q["senses"] += 1
                else:
                    out.append("<lb/>" if it.kind == "break" else it.xml)
                continue
            pos = 0
            for start, end, n in spans.get(i, []) + [(len(it.s), len(it.s), None)]:
                if start > pos:
                    switch(None)
                    out.append(self.styled(it.s[pos:start], it, it.bold in glossed, False, count_bold))
                if end > start:
                    switch(n)
                    out.append(self.styled(it.s[start:end], it, True, True, count_bold))
                pos = end
        switch(None)
        out += ["</sense>"] * len(senses)
        return tidy("".join(out))

    def styled(self, s, it, plain, in_gloss, count_bold):
        """A piece of text: Greek and Hebrew marked, italics kept, and bold
        kept only where it marks no gloss."""
        core = s.strip()
        if not core:
            return s
        lead, tail = s[:len(s) - len(s.lstrip())], s[len(s.rstrip()):]
        xml, last = "", 0
        for m in SCRIPT_RUN.finditer(core):
            lang = m.lastgroup
            xml += esc(core[last:m.start()]) + f'<foreign xml:lang="{lang}">{esc(m[0])}</foreign>'
            last = m.end()
        xml += esc(core[last:])
        if it.italic:
            xml = f'<hi rend="italic">{xml}</hi>'
        if it.bold and not plain and WORD.search(core):
            xml = f'<hi rend="bold">{xml}</hi>'
            if count_bold and not GREEK_CHAR.search(core):
                self.q["bold_not_gloss"].append((self.where, self.source, core))
        return lead + xml + tail


def tidy(xml):
    """Line breaks single and only between lines, spaces single."""
    xml = re.sub(r"\s+", " ", xml)
    xml = re.sub(r"\s*(?:<lb/>\s*)+", "<lb/>", xml)
    # a break at a sense's very start or end belongs outside it
    xml = re.sub(r"<lb/>((?:</sense>)+)", r"\1<lb/>", xml)
    xml = re.sub(r"(?:<lb/>)+", "<lb/>", xml)
    xml = re.sub(r'(<sense n="[^"]*">)(?:<lb/>|\s)+(?!<sense)', r"\1", xml)
    xml = re.sub(r"\s+(</sense>|</re>|</note>)", r"\1", xml)
    xml = re.sub(r"(</(?:gloss|hi)>)\s+(?=[,;:.)])", r"\1", xml)
    return re.sub(r"^(?:<lb/>|\s)+|(?:<lb/>|\s)+$", "", xml)


# ------------------------------------------------------------------- merge


DSTRONG = re.compile(r"(G\d{4,5})([A-Z]?) =(?: (.+))?")
USTRONG = re.compile(r"([GH]\d{4,5}[A-Za-z]?)(?: \(([GH0-9A-Z+]+)(?:#;)?\))?")


class Merge:
    def __init__(self, config):
        self.config = config
        self.q = defaultdict(int)
        for k in ("bold_not_gloss", "glosses_not_found", "with_labels", "plain_labels", "number_missing",
                  "empty_label", "unknown_target", "no_tei_entry", "renumbered",
                  "undated", "soft_hyphens_in"):
            self.q[k] = []
        self.q["corrected_text"] = defaultdict(list)
        self.refs = References(config, self.q)
        self.words = {}  # extended Strong's number -> its Greek word

    def clean(self, s, where):
        """module.toml's [text] corrections."""
        if "\u00ad" in s:
            s = s.replace("\u00ad", "")
            self.q["soft_hyphens_in"].append(where)
        for wrong, right in self.config["text"].items():
            if wrong in s:
                s = s.replace(wrong, right)
                self.q["corrected_text"][wrong].append(where)
        return s

    def part_of_speech(self, code):
        """STEPBible's code in words (module.toml [part_of_speech])."""
        return self.config["part_of_speech"][code] if code else None

    def relation(self, row, words, where):
        if not words:
            return ""
        m = USTRONG.fullmatch(row["uStrong"])
        if not m or words not in self.config["relations"]:
            raise ValueError(f"{where}: relation {row['dStrong']!r} {row['uStrong']!r}")
        targets = m[2].split("+") if m[2] else [m[1]]
        return f" ({self.config['relations'][words]} {' + '.join(self.target(t, where) for t in targets)})"

    def target(self, code, where):
        if code[0] == "H":
            return f"Hebrew {code}"
        base = code[:-1] if code[-1].isalpha() else code
        if base not in self.numbers:
            self.q["unknown_target"].append((where, code))
            return code
        word = self.words.get(code) or self.words[base]
        return f'<ref target="{base}">{esc(word)}</ref> {code}'

    def number_line(self, row, shown):
        """The line of one extended Strong's number: its number, gloss and
        relation, with its word where that isn't the entry's."""
        code, words = row["code"], row["relation"]
        where = code
        xml = f'Strong\'s <idno type="strong">{code}</idno>'
        word = row["Greek"]
        if word in ("", "[unnamed]"):
            xml += " (a person not named in the text)" if word else ""
        elif word != shown["Greek"]:
            xml += f' <orth type="alt">{esc(word)}</orth>'
            if row["Transliteration"] != shown["Transliteration"]:
                xml += f" <pron>{esc(row['Transliteration'])}</pron>"
        if row["Morph"] != shown["Morph"] and row["Morph"]:
            xml += f' <pos norm="{esc(row["Morph"])}">{esc(self.part_of_speech(row["Morph"]))}</pos>'
        if row["Gloss"]:
            xml += f" · <gloss>{esc(row['Gloss'])}</gloss>"
        return xml + self.relation(row, words, where)

    def homograph(self, rows, marks):
        """The rows of one number that share an article, as TEI."""
        first = rows[0]
        article = Article(self.fixed(first), first["code"], self)
        opening = next((it.s for it in article.items if isinstance(it, Text) and it.bold), "")
        form = article.headword(first["Greek"])
        if not form:
            form = f"<orth>{esc(first['Greek'])}</orth>"
        form = f"<form>{form}</form>"
        line = [f"<pron>{esc(first['Transliteration'])}</pron>"]
        pos = self.part_of_speech(first["Morph"])
        if pos:
            line.append(f'<pos norm="{esc(first["Morph"])}">{esc(pos)}</pos>')
        entries = []
        if article.source == "AS":
            for k in (first["eStrong"], plain(first["Greek"]), plain(opening)):
                entries += [e for e in marks.get(k, []) if not any(e is x for x in entries)]
        spans = article.mark_glosses(entries) if article.source else {}
        body = article.render(spans)
        head = form + "<lb/>" + " · ".join(line)
        numbers = [self.number_line(r, first) for r in rows]
        head += (" · " + numbers[0]) if len(rows) == 1 else "".join("<lb/>" + n for n in numbers)
        same = lambda s: re.sub(r"[\W_]+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip().casefold()
        if not body or (not article.source and same(body) == same(first["Gloss"])):
            self.q["article_only_repeats_the_gloss"] += 1
            return head
        self.q[{"AS": "articles_from_abbott-smith", "ML": "articles_from_middle_liddell", None: "articles_by_stepbible"}[article.source]] += 1
        if article.source:
            body += f" <bibl>({SOURCES[article.source]})</bibl>"
            return f"{head}<lb/><sense>{body}</sense>"
        if "<" not in body:
            body = f"<def>{body}</def>"
        return f"{head}<lb/>{body}"

    def closest(self, words):
        """The TEI entry sharing most of these words, if at least half."""
        if self.tei_words is None:
            self.tei_words = [(frozenset(e[0]), e) for es in self.marks.values() for e in es if len(e[0]) > 5]
        shared = lambda w: len(words & w[0]) / len(words | w[0])
        found = max(self.tei_words, key=shared, default=None)
        return found[1] if found and shared(found) >= 0.5 else None

    def fixed(self, row):
        """The row's article with module.toml's [[fixes]] made."""
        s = row["Meaning"]
        for fix in self.fixes.get(row["eStrong"], []):
            if s.count(fix["was"]) != 1:
                raise ValueError(f"[[fixes]] {row['eStrong']}: {fix['was']!r} found {s.count(fix['was'])} times")
            s = s.replace(fix["was"], fix["now"])
            fix["used"] = True
        return s

    def merge(self, rows, marks):
        self.marks, self.tei_words = marks, None
        self.fixes = defaultdict(list)
        for f in self.config.get("fixes", []):
            self.fixes[f["strong"]].append(dict(f))
        numbers = defaultdict(list)
        for row in rows:
            m = DSTRONG.fullmatch(row["dStrong"])
            if not m:
                raise ValueError(f"{row['eStrong']}: dStrong {row['dStrong']!r}")
            row["code"], row["relation"] = m[1] + m[2], m[3]
            if m[1] != row["eStrong"]:
                self.q["renumbered"].append((row["eStrong"], row["code"]))
            numbers[row["eStrong"]].append(row)
            if row["Greek"] not in ("", "[unnamed]"):
                self.words.setdefault(row["code"], row["Greek"])
                self.words.setdefault(row["eStrong"], row["Greek"])
        self.numbers = set(numbers)
        entries, used = [], set()
        for number, group in numbers.items():
            articles = {}
            for row in group:
                articles.setdefault(row["Meaning"].strip(), []).append(row)
            homs = [self.homograph(rs, marks) for rs in articles.values()]
            inner = homs[0] if len(homs) == 1 else "<lb/>".join(f"<hom>{h}</hom>" for h in homs)
            self.q["numbers_with_two_articles"] += len(homs) > 1
            codes = list(dict.fromkeys(r["code"] for r in group))
            if len(codes) != len(group):
                raise ValueError(f"{number}: an extended number twice")
            keys = [number] + [c for c in codes if c != number]
            if used & set(keys):
                raise ValueError(f"{number}: key used twice {used & set(keys)}")
            used |= set(keys)
            # a space for readers that show the text without its line breaks
            entries.append((keys, inner.replace("<lb/>", " <lb/>")))
        unused = [f["strong"] for fs in self.fixes.values() for f in fs if not f.get("used")]
        if unused:
            raise ValueError(f"[[fixes]] not used: {unused}")
        entries.sort(key=lambda e: by_number(e[0][0]))
        return entries


def merge(module_dir, config):
    paths = config["source_paths"]
    m = Merge(config)
    rows = read_rows(paths["TBESG.txt"])
    entries = m.merge(rows, read_marks(paths["abbott-smith.tei.xml"]))
    q = m.q
    stats = {"rows": len(rows), "entries": len(entries), "lettered_numbers": sum(len(k) - 1 for k, _ in entries)}
    stats.update({k: v for k, v in q.items() if isinstance(v, int)})
    stats["glosses_not_found_in_the_article"] = len(q["glosses_not_found"])
    stats["bold_text_not_marked_as_a_gloss"] = len(q["bold_not_gloss"])
    stats["quirks_md"] = quirks_md(config, q)
    return entries, stats


def quirks_md(config, q):
    """FIXES.md's list of what the merge puts right, every instance."""
    numbers = lambda codes: ", ".join(f"{c} ({n} times)" if n > 1 else c for c, n in Counter(codes).items())
    out = ["References rewritten before reading (`[[fixes]]`):", ""]
    out += [f"- {f['strong']}: `{f['was']}`, now `{f['now']}`: {f['why']}." for f in config["fixes"]]
    out += ["", 'Sense label "(with)", the source\'s expansion of "c." (Latin cum, with) having caught the label "(c)" too; now "(c)": '
            + numbers(q["with_labels"]) + ".",
            "", 'Sense labels without the "__" of the source\'s other Abbott-Smith articles: ' + numbers(q["plain_labels"]) + ".",
            "", 'A "__" with no label, dropped: ' + numbers(q["empty_label"]) + ".",
            "", "Sense numbers the source skips (its text has no such sense): "
            + ", ".join(f"{w} {a}" if a == b else f"{w} {a}-{b}" for w, a, b in q["number_missing"]) + ".",
            "", 'An author STEPBible has no date for is written "*variant* dates" and the name, a leftover of its web page; only the name is kept: '
            + numbers(q["undated"]) + "."]
    out += ["", "Slips corrected in the text (`[text]`):", ""]
    out += [f"- `{w}`, now `{config['text'][w]}`: {numbers(ws)}." for w, ws in q["corrected_text"].items()]
    out += ["", "Soft hyphens left from the printed book's line ends, removed: " + numbers(q["soft_hyphens_in"]) + ".",
            "", "Abbott-Smith articles not found in the public-domain edition, so without marked glosses: " + (numbers(q["no_tei_entry"]) or "none") + ".",
            "", "Glosses the public-domain edition marks and this text words differently, so not marked: "
            + "; ".join(f"{w} {g}" for w, g in q["glosses_not_found"]) + ".",
            "", "Rows filed under another word's extended number: " + ", ".join(f"{a} has {b}" for a, b in q["renumbered"]) + "."]
    return "\n".join(out)
