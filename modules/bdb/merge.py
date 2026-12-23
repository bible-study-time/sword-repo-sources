"""BDB: merge the pinned sources into the module's TEI entries.

- BibleAquifer's BDBHebrewLexicon and BDBAramaicLexicon (JSON, one HTML
  article per BDB root or word group): the text, and Strong's numbers.
- OpenScriptures' HebrewLexicon (BrownDriverBriggs.xml, LexicalIndex.xml):
  lettered Strong's numbers (1254a, 1254b), TWOT numbers, transliterations
  and one-line glosses, and the Strong's numbers and links between entries
  Aquifer lacks, joined to Aquifer's sub-entries by aligning the two editions
  in print order.

module.toml's [[fix]] (hand-written) and fixes.toml (written by audit.py)
correct known errors in Aquifer's text before anything else reads it. See MODULE.md for the rules and what each source
contributes.
"""

import difflib
import html
import json
import re
import tomllib
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

from swordtools.versification import LENINGRAD, in_leningrad

OSHB_NS = "{http://openscriptures.github.com/morphhb/namespace}"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"

# Aquifer's book numbers (01-66) as OSIS book names
OSIS_BOOKS = ("Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl "
              "Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke "
              "John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet "
              "1John 2John 3John Jude Rev").split()

# Aquifer's script classes -> xml:lang
SCRIPT_LANG = {"hebrew": "he", "greek": "grc", "arabic": "ar", "syriac": "syr", "ethiopic": "gez",
               "samaritan": "smp", "persian": "fa"}

FINALS = str.maketrans("ךםןףץ", "כמנפצ")


def skeleton(s):
    s = re.sub(r"[֑-ׇ׳״]", "", s or "")
    return re.sub(r"[^א-ת]", "", s).translate(FINALS)


def esc(s):
    return html.escape(s, quote=False)


# ------------------------------------------------------------------ Aquifer

def read_aquifer(paths):
    """[(article id, title, lang, html)] in BDB order (the JSON files aren't)."""
    articles = []
    for name, path in paths.items():
        if not name.startswith("aquifer-"):
            continue
        lang = "heb" if name.startswith("aquifer-hebrew-") else "arc"
        for art in json.loads(path.read_text("utf-8")):
            if re.fullmatch(r"BDB\d+", art["content_id"]):
                body = re.sub(r"<style>.*?</style>", "", art["content"], flags=re.S)
                articles.append((art["content_id"], art["title"], lang, body))
    articles.sort(key=lambda a: int(a[0][3:]))
    if len({a[0] for a in articles}) != len(articles):
        raise ValueError("an Aquifer article id appears twice")
    return articles


def split_units(articles):
    """Sub-entries: an article's opening paragraph, then each <blockquote>.
    Id: article id, dot, position (BDB00003.2)."""
    units = []
    for art_id, title, lang, body in articles:
        parts = [p for p in re.split(r"<blockquote>", body) if re.sub(r"<[^>]+>", "", p).strip()]
        for i, part in enumerate(parts):
            part = re.sub(r"</blockquote>", "", part)
            units.append(dict(id=f"{art_id}.{i}", article=art_id, title=title, lang=lang, html=part.strip()))
    return units


def add_units(units, added):
    """[[added]]: sub-entries Aquifer's text lacks, each put after the one
    it follows in BDB, in the same article, under the id of that one and a
    letter (BDB00830.6a)."""
    for a in added:
        at = next((i for i, u in enumerate(units) if u["id"] == a["after"]), None)
        if at is None:
            raise KeyError(f"[[added]] after {a['after']}: no such sub-entry")
        u = units[at]
        units.insert(at + 1, dict(id=a["after"] + "a", article=u["article"], title=u["title"], lang=u["lang"],
                                  html=a["html"]))
    return [(a["after"] + "a", a["entry"], a["why"]) for a in added]


def join_units(units, joins):
    """[[join]]: pieces Aquifer splits off an article's sub-entry, each put
    back at the end of the one before it; the Strong's numbers it gives the
    piece go. The ids of the others stay."""
    out = []
    for j in joins:
        at = next((i for i, u in enumerate(units) if u["id"] == j["unit"]), None)
        if at is None or at == 0 or units[at - 1]["article"] != units[at]["article"]:
            raise KeyError(f"[[join]] {j['unit']}: no such sub-entry, or none before it in its article")
        piece = units.pop(at)
        units[at - 1]["html"] += re.sub(r"<abbr>\[Str.*?\]</abbr>\s*", "", piece["html"], count=1, flags=re.S)
        out.append((j["unit"], units[at - 1]["id"], j["why"]))
    return out


def fixes(module_dir, config):
    """module.toml's [[fix]], then fixes.toml's."""
    generated = tomllib.loads((module_dir / "fixes.toml").read_text("utf-8"))
    return config.get("fix", []) + generated["fix"]


def apply_fixes(units, fixes):
    """[[fix]]: in one sub-entry, replace the first occurrence of
    `find` (Aquifer's HTML) with `replace`. A fix that no longer matches
    stops the build."""
    by_id = {u["id"]: u for u in units}
    for f in fixes:
        u = by_id.get(f["unit"])
        if u is None:
            raise KeyError(f"[[fix]] for {f['unit']}: no such sub-entry")
        if f["find"] not in u["html"]:
            raise ValueError(f"[[fix]] for {f['unit']}: {f['find']!r} not found")
        u["html"] = u["html"].replace(f["find"], f["replace"], 1)
    return len(fixes)


HEB = r'<span class="hebrew">([^<]*)</span>'
PAREN_RUN = re.compile(rf"(?:{HEB})?\({HEB}\)(?:{HEB})?")


def fix_paren_runs(unit):
    """Hebrew split around parenthesised optional letters is stored in visual
    order: ``רַשְׁתִּי(וֺ)מ`` for מ(וֺ)רַשְׁתִּי. Reverse the pieces of every
    such run (one with Hebrew joined to the parenthesis) into one span.
    Returns [(stored, logical)]."""
    found = []

    def repl(m):
        before, inner, after = m.group(1), m.group(2), m.group(3)
        if before is None and after is None:
            return m.group(0)
        logical = f"{after or ''}({inner}){before or ''}"
        found.append((f"{before or ''}({inner}){after or ''}", logical))
        return f'<span class="hebrew">{logical}</span>'

    unit["html"] = PAREN_RUN.sub(repl, unit["html"])
    return found


BIBLE_REF = re.compile(r'<data class="bible-ref" data-start-ref="(\d{8})" data-end-ref="(\d{8})">(.*?)</data>', re.S)
CHAPTER_VERSE = re.compile(r"(?<!\d)(\d+):\[?(\d+)")
VERSE_ALONE = re.compile(r"\[?(\d+)\]?\D{0,2}")


def printed_numbers(unit, found):
    """Bible references as BDB prints them, in the Hebrew Bible's numbering:
    Aquifer turned some of them into the numbers of English Bibles (Joel
    4:14 is linked as 3:14). Where the printed chapter and verse differ from
    the link's and the Hebrew Bible has that verse, the link takes the
    printed ones. A verse printed alone ("4:14, 21") that the link
    renumbered takes the chapter printed before it, in the same book. A
    range keeps its length."""
    last = None  # (book, chapter as linked, chapter as printed)

    def code(book, chapter, verse):
        return f"{book:02d}{chapter:03d}{verse:03d}"

    def repl(m):
        nonlocal last
        start, end, inner = m.groups()
        text = " ".join(html.unescape(re.sub(r"<[^>]+>", "", inner)).split())
        book, chapter, verse = int(start[:2]), int(start[2:5]), int(start[5:])
        cv, alone = CHAPTER_VERSE.search(text), VERSE_ALONE.fullmatch(text)
        printed = None
        if cv:
            printed = int(cv[1]), int(cv[2])
        elif alone and last and last[0] == book and abs(last[1] - chapter) <= 1 and int(alone[1]) != verse:
            printed = last[2], int(alone[1])
        name = OSIS_BOOKS[book - 1]
        if printed and printed != (chapter, verse) and in_leningrad(name, *printed):
            found["renumbered"].append((unit["id"], osis_ref(start), text))
            last = book, chapter, printed[0]
            length = int(end[5:]) - verse if end[:5] == start[:5] else 0
            start, end = code(book, *printed), code(book, printed[0], printed[1] + length)
        else:
            last = book, chapter, printed[0] if cv else chapter
        return f'<data class="bible-ref" data-start-ref="{start}" data-end-ref="{end}">{inner}</data>'

    unit["html"] = BIBLE_REF.sub(repl, unit["html"])


DASH = re.compile(r"^(\d+)\s*[–-]\s*(\d+)$")
LONGEST_RANGE = 5  # Aquifer's longest genuine range (1785–89); longer ones were misread pairs


def strongs_numbers(unit):
    """Strong's numbers of a sub-entry, from Aquifer's [Str ...]: "6, 8" and
    ranges "168–69" expanded. Anything else, or a range longer than
    LONGEST_RANGE, stops the build (fix it in module.toml)."""
    values = re.findall(r'<span class="strongs-number">([^<]*)</span>', unit["html"])
    out = []
    for value in values:
        for piece in re.split(r"\s*,\s*", value.strip()):
            m = DASH.match(piece)
            if piece.isdigit():
                nums = [int(piece)]
            elif m:
                a, b = m.groups()
                b = a[: len(a) - len(b)] + b
                if int(b) < int(a):
                    raise ValueError(f"{unit['id']}: Strong's range {piece!r} runs backwards")
                if int(b) - int(a) + 1 > LONGEST_RANGE:
                    raise ValueError(f"{unit['id']}: Strong's range {piece!r} is longer than {LONGEST_RANGE} numbers")
                nums = list(range(int(a), int(b) + 1))
            else:
                raise ValueError(f"{unit['id']}: Strong's value {value!r} isn't a list of numbers")
            out += [n for n in nums if n not in out]
    return out


def headword(unit):
    m = re.search(HEB, unit["html"])
    return m.group(1) if m else ""


# --------------------------------------------------------- OpenScriptures

# What some of the index's glosses end in, cut off from a cross-reference
# ("Bamah. See also", "Dibon. (Als").
GLOSS_TAIL = re.compile(r"\.\s*(?:See also|See|Compare|\(Als)?$")


def read_oshb(paths):
    """BDB entries in print order [(id, lang, headword consonants, homograph
    numerals, [def texts], [(linked entry id, its text)])] and LexicalIndex
    {bdb id: [dict(strong, aug, twot, xlit, gloss, hw)]}."""
    root = ET.parse(paths["openscriptures-BrownDriverBriggs.xml"]).getroot()
    entries = []
    for part in root.iter(OSHB_NS + "part"):
        for e in part.iter(OSHB_NS + "entry"):
            w = e.find(OSHB_NS + "w")
            defs = [" ".join("".join(d.itertext()).split()) for d in e.iter(OSHB_NS + "def")]
            entries.append((e.get("id"), part.get(XML_LANG), skeleton(w.text if w is not None else ""), e.get("mod"),
                            [d for d in defs if d],
                            [(x.get("src"), " ".join("".join(x.itertext()).split())) for x in e.iter(OSHB_NS + "w")
                             if x.get("src") and x.get("src") != e.get("id")]))
    index = {}
    for e in ET.parse(paths["openscriptures-LexicalIndex.xml"]).getroot().iter(OSHB_NS + "entry"):
        w = e.find(OSHB_NS + "w")
        gloss = "; ".join(" ".join("".join(d.itertext()).split()) for d in e.iter(OSHB_NS + "def"))
        for x in e.iter(OSHB_NS + "xref"):
            if x.get("bdb") and x.get("strong", "").isdigit():
                index.setdefault(x.get("bdb"), []).append(dict(
                    strong=int(x.get("strong")), aug=x.get("aug") or "", twot=x.get("twot") or "",
                    xlit=(w.get("xlit") or "") if w is not None else "", gloss=GLOSS_TAIL.sub("", gloss),
                    hw=skeleton(w.text if w is not None else "")))
    return entries, index


def loose(s):
    return re.sub("[וי]", "", s)


def pair(units, oshb_entries, index):
    """{unit id: OSHB entry id}: an exact alignment by headword consonants in
    print order, then inside each gap the best pairing of near-identical
    headwords or shared Strong's numbers."""

    def score(u, o):
        a, b = u["hw"], o[2]
        s = 0.0
        if a and b:
            if loose(a) == loose(b):
                s = 2.0
            elif difflib.SequenceMatcher(None, a, b).ratio() >= 0.6:
                s = 1.5
        if set(u["strongs"]) & {x["strong"] for x in index.get(o[0], [])}:
            s += 2.0
        return s

    def gap(A, O):
        n, m = len(A), len(O)
        best = [[0.0] * (m + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                s = score(A[i], O[j])
                best[i][j] = max(best[i + 1][j], best[i][j + 1], s + best[i + 1][j + 1] if s > 0 else 0.0)
        i = j = 0
        while i < n and j < m:
            s = score(A[i], O[j])
            if s > 0 and best[i][j] == s + best[i + 1][j + 1]:
                yield A[i], O[j]
                i, j = i + 1, j + 1
            elif best[i][j] == best[i + 1][j]:
                i += 1
            else:
                j += 1

    out = {}
    for lang in ("heb", "arc"):
        A = [u for u in units if u["lang"] == lang]
        O = [o for o in oshb_entries if o[1] == lang]
        sm = difflib.SequenceMatcher(None, [u["hw"] for u in A], [o[2] for o in O], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                out.update((A[i1 + k]["id"], O[j1 + k][0]) for k in range(i2 - i1))
            elif i2 > i1 and j2 > j1:
                out.update((u["id"], o[0]) for u, o in gap(A[i1:i2], O[j1:j2]))
    return out


def add_numbers(units, paired, index, found):
    """The Strong's numbers OpenScriptures files a sub-entry under and
    Aquifer doesn't (H2153 stood only at the root of Zilpah, not at the
    name). Not where a word of the same article with the same consonants
    has the number: the two editions' homographs are then paired crosswise,
    and Aquifer's place is kept."""
    articles = {}
    for u in units:
        articles.setdefault(u["article"], []).append(u)
    own = {u["id"]: list(u["strongs"]) for u in units}
    for u in units:
        for x in index.get(paired.get(u["id"]), []):
            n = x["strong"]
            if n in u["strongs"] or any(n in own[v["id"]] and v["hw"] == u["hw"] for v in articles[u["article"]]):
                continue
            u["strongs"].append(n)
            found["added_numbers"].append((u["id"], headword(u), label(n, x["aug"])))


# ----------------------------------------------------------- HTML -> TEI

def osis_ref(code):
    book, chapter, verse = int(code[:2]), int(code[2:5]), int(code[5:])
    ref = OSIS_BOOKS[book - 1]
    if chapter:
        ref += f".{chapter}"
        if verse:
            ref += f".{verse}"
    return ref


class ToTei(HTMLParser):
    """One sub-entry's HTML as TEI. Every tag and class Aquifer uses is
    handled here; anything else stops the build."""

    STRAY = {"eht", "d", "l"}  # leftovers of the source digitization's markup: text kept

    def __init__(self, unit_id):
        super().__init__(convert_charrefs=True)
        self.unit_id = unit_id
        self.out = []
        self.stack = []        # closing text for each open tag (None: nothing to close)
        self.capture = None    # (opening tag, closing tag, [text]) while inside a <ref>
        self.capture_depth = 0
        self.skip = 0          # inside Aquifer's [Str ...] label
        self.paragraphs = 0
        self.unresolved_refs = []  # their text
        self.in_unresolved = None  # [text] while inside one
        self.stray = []            # (tag, its text) of each leftover tag
        self.open_stray = []       # (tag, [text]) while inside one

    def fail(self, what):
        raise ValueError(f"{self.unit_id}: {what} isn't handled")

    def text(self, s):
        if self.skip:
            return
        if self.in_unresolved is not None:
            self.in_unresolved.append(s)
        for _, texts in self.open_stray:
            texts.append(s)
        if self.capture is not None:
            self.capture[2].append(s)
        else:
            self.out.append(esc(s))

    def handle_data(self, data):
        self.text(data)

    def handle_comment(self, data):
        pass  # commented-out markup of the source digitization

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class", "")
        if self.skip:
            self.skip += 1
            return
        if self.capture is not None:  # a <ref> holds plain text only (SWORD prints just its text)
            self.capture_depth += 1
            return
        close = None
        if tag == "p" and cls in ("p", "addenda"):
            if self.paragraphs and cls == "p":
                self.out.append("<lb/>")
            self.paragraphs += 1
        elif tag == "abbr" and "data-bdb" not in a:
            self.skip = 1  # [Str 1254]: the entry's header carries the numbers
        elif tag == "abbr":
            pass
        elif tag in ("i", "b", "sup"):
            rend = {"i": "italic", "b": "bold", "sup": "super"}[tag]
            self.out.append(f'<hi rend="{rend}">')
            close = "</hi>"
        elif tag == "span" and cls in SCRIPT_LANG:
            self.out.append(f'<foreign xml:lang="{SCRIPT_LANG[cls]}">')
            close = "</foreign>"
        elif tag == "span" and cls == "ref":
            self.in_unresolved = []  # a reference Aquifer couldn't resolve: plain text
            close = "unresolved"
        elif tag == "data" and cls == "bible-ref":
            start, end = a["data-start-ref"], a["data-end-ref"]
            ref = osis_ref(start) + ("" if end == start else "-" + osis_ref(end))
            self.capture, self.capture_depth = (f'<ref osisRef="{ref}">', "</ref>", []), 0
            return
        elif tag == "data" and cls == "resource-ref":
            self.capture, self.capture_depth = (f'<ref target="{a["data-content-id"]}">', "</ref>", []), 0
            return
        elif tag == "chbr" or tag in self.STRAY:
            # leftover tags of the digitization (chbr: one reference, "19:13"): text kept
            self.open_stray.append((tag, []))
            close = "stray"
        else:
            self.fail(f"<{tag} class={cls!r}>")
        self.stack.append(close)

    def handle_endtag(self, tag):
        if self.skip:
            self.skip -= 1
            return
        if self.capture is not None:
            if self.capture_depth:
                self.capture_depth -= 1
                return
            opening, closing, text = self.capture
            label = " ".join("".join(text).split())
            self.out.append(f"{opening}{esc(label)}{closing}" if label else "")
            self.capture = None
            return
        if tag == "p":
            return
        if not self.stack:
            self.fail(f"</{tag}> without its start")
        close = self.stack.pop()
        if close == "unresolved":
            self.unresolved_refs.append(" ".join("".join(self.in_unresolved).split()))
            self.in_unresolved = None
        elif close == "stray":
            self.end_stray()
        elif close:
            self.out.append(close)

    def end_stray(self):
        tag, texts = self.open_stray.pop()
        self.stray.append((tag, " ".join("".join(texts).split())))

    def result(self):
        self.close()
        if self.capture is not None or self.skip or any(c not in (None, "stray") for c in self.stack):
            self.fail("unclosed markup")
        while self.open_stray:  # leftover tags the source never closes: their text runs to the end
            self.end_stray()
        return re.sub(r"\s+", " ", "".join(self.out)).strip()


def to_tei(unit):
    """(TEI text, [unresolved reference texts], [(stray tag, its text)])"""
    p = ToTei(unit["id"])
    p.feed(unit["html"])
    return p.result(), p.unresolved_refs, p.stray


# --------------------------------------------------------------- tagging

ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6}
MISREAD_ROMAN = {"1": "I", "11": "II"}  # the digitization's misreading of a homograph numeral

# How a sub-entry opens: BDB's dagger (all its passages cited), the
# homograph numeral(s), the headword (bracketed when the form isn't
# attested), further headwords, and BDB's count of occurrences.
OPENING = re.compile(
    r'(?P<dagger>†)?(?P<s1>\s*)'
    r'(?P<hom>(?:III|II|IV|VI|V|I|11|1)\b(?:\.?\s*(?:,|&amp;)?\s*(?:III|II|IV|VI|V|I)\b)*\s?\.{0,2})?(?P<s2>\s*)'
    r'(?P<head>\[?\s*<foreign xml:lang="he">[^<]*</foreign>\s*\]?'
    r'(?:,\s*\[?<foreign xml:lang="he">[^<]*</foreign>\]?)*)'
    r'(?P<count>:\s?\d+)?')
HEADWORD = re.compile(r'<foreign xml:lang="he">[^<]*</foreign>')


def tag_opening(unit, found):
    """The opening of a sub-entry's TEI, tagged: lbl type="allCited" for the
    dagger, lbl type="homograph" n for the numerals, orth for the headword
    (type="alt" for those after it), measure type="occurrences" for the
    count. A numeral the digitization read as a digit (1., 11.) is read
    as I., II. where OpenScriptures' entry has that numeral, and reported.
    Numerals that differ from OpenScriptures' are reported; the tag
    follows the text."""
    tei = unit["tei"]
    m = OPENING.match(tei)
    if not m:
        found["untagged_openings"].append((unit["id"], tei))
        return tei
    out = []
    if m["dagger"]:
        out.append('<lbl type="allCited">†</lbl>')
    out.append(m["s1"])
    hom = m["hom"]
    if hom:
        numerals = re.findall(r"III|II|IV|VI|V|I|11|1", hom)
        if hom.rstrip(".") in MISREAD_ROMAN:
            roman = MISREAD_ROMAN[hom.rstrip(".")]
            if unit["mod"] != roman:  # a sense number, not a homograph
                found["untagged_openings"].append((unit["id"], tei))
                return tei
            found["misread_homographs"].append((unit["id"], hom, roman + "."))
            hom, numerals = roman + ".", [roman]
        if not hom.endswith(".") or hom.endswith((" .", "..")):
            found["homograph_dots"].append((unit["id"], hom))
        n = " ".join(str(ROMAN[x]) for x in numerals)
        out.append(f'<lbl type="homograph" n="{n}">{hom}</lbl>')
        if " ".join(numerals) != (unit["mod"] or ""):
            found["homograph_differs"].append((unit["id"], " ".join(numerals), unit["mod"] or ""))
    elif unit["mod"]:
        found["homograph_differs"].append((unit["id"], "", unit["mod"]))
    out.append(m["s2"])
    first = [True]

    def orth(h):
        kind = "" if first[0] else ' type="alt"'
        first[0] = False
        return f"<orth{kind}>{h[0]}</orth>"

    out.append(HEADWORD.sub(orth, m["head"]))
    if m["count"]:
        out.append(f'<measure type="occurrences" quantity="{m["count"].strip(": ")}">{m["count"]}</measure>')
    return "".join(out) + tei[m.end():]


def label_table(config, lang):
    """[bold_label], with [bold_label_aramaic] over it for the Aramaic part,
    and [bold_label_typo]'s misprints: {label: [kind, code...]}, a misprint
    ["typo", the label(s) it stands for]; and the pattern that splits a
    bold label into them."""
    table = dict(config["bold_label"])
    if lang == "arc":
        table.update(config["bold_label_aramaic"])
    for typo, meant in config["bold_label_typo"].items():
        meant = [meant] if isinstance(meant, str) else meant
        if typo in table or any(m not in table for m in meant):
            raise ValueError(f"[bold_label_typo] {typo!r}: a label itself, or stands for one not in [bold_label]")
        table[typo] = ["typo", *meant]
    return table, re.compile(
        r"(?P<key>" + "|".join(re.escape(k) for k in sorted(table, key=len, reverse=True)) + r")(?:(?<=\.)|(?![^\W\d_]))"
        r"|(?P<sense>(?:\d{1,2}[a-z]?|[IVX]+|[A-D]|[a-z])\.?)(?![^\W_])"
        r"|(?P<word>[^\W\d_]+(?:['’‘-][^\W\d_]+)*\.?)"
        r"|(?P<space>\s+)"
        r"|(?P<other>.)", re.S)


# Order of the parts of a part-of-speech code (pos norm): noun.m.pl
POS_PARTS = ("class", "kind", "qual", "person", "gen", "number", "state")
# Kinds of [bold_label] token that make up a part of speech, and the
# parts of the pos norm each gives (a combined token gives several).
RUN = {"class": ("class",), "proper": ("class",), "kind": ("kind",), "qual": ("qual",), "gen": ("gen",),
       "number": ("number",), "state": ("state",), "person": ("person",), "gen-number": ("gen", "number"),
       "person-number": ("person", "number")}


def pos_code(tokens):
    """norm for a run of part-of-speech tokens [(kind, [code...])]: its
    parts in POS_PARTS order, a proper name's class "name", genders
    joined (m and f: mf)."""
    parts = {p: [] for p in POS_PARTS}
    for kind, codes in tokens:
        if kind == "proper":  # n.pr.: a proper name; pr. alone: a pronoun
            if parts["class"] and parts["class"][-1] == "noun":
                parts["class"][-1] = "name"
            else:
                parts["class"].append("pron")
            continue
        for part, code in zip(RUN[kind], codes):
            if code not in parts[part]:
                parts[part].append(code)
    if parts["kind"] and not parts["class"]:
        parts["class"] = ["name"]
    parts["gen"] = ["".join(sorted(parts["gen"], key="mfc".index))] if parts["gen"] else []
    return ".".join(c for p in POS_PARTS for c in parts[p])


def classify(text, table, pattern, where, found):
    """One bold label's text (unescaped) as TEI. Each token is a key of
    [bold_label] (a part of speech, stem, verb form, gender, number, state
    or other label), a sense number (2, b, II, 3b) or a word of a gloss;
    a word ending in a dot that isn't in the table stops the build."""
    toks = []  # (kind, text, code)
    for m in pattern.finditer(text):
        s = m.group()
        if m["key"]:
            kind, *code = table[s]
            if kind == "typo":  # the misprint's text, the labels' meaning
                found["label_typos"].append((where, s, " ".join(code)))
                for k, meant in enumerate(code):
                    kind, *c = table[meant]
                    toks.append((kind, "" if k else s, c))
            else:
                toks.append((kind, s, code))
        elif m["sense"]:
            toks.append(("sense", s, [s.rstrip(".")]))
        elif m["word"]:
            if s.endswith("."):
                raise ValueError(f"{where}: bold label {s!r} in {text!r} isn't in [bold_label]")
            toks.append(("word", s, []))
        elif m["space"]:
            toks.append(("space", s, []))
        elif s in ".,;:()[]?!=‖—–-&/+'*|<>{}":
            toks.append(("punct", s, []))
        else:
            raise ValueError(f"{where}: character {s!r} in bold label {text!r} isn't handled")

    # a bare letter m or f straight after a part of speech or "[" is a
    # gender (n.pr.m, n.[f]); a bare n before "[" a noun (n[m.]); a bare
    # letter before a word is a word of the gloss (n.f. a cutting)
    for i, (kind, s, code) in enumerate(toks):
        if kind != "sense" or len(s) != 1:
            continue
        before = toks[i - 1] if i else ("space", "", [])
        after = toks[i + 1] if i + 1 < len(toks) else ("space", "", [])
        if s in "mf" and (before[0] in RUN or before[1] in ("[", ".")):
            toks[i] = ("gen", s, [s])
        elif s == "n" and after[1] == "[":
            toks[i] = ("class", s, ["noun"])
        elif s.islower() and after[0] == "space" and i + 2 < len(toks) and toks[i + 2][0] == "word":
            toks[i] = ("word", s, [])

    # pronoun person: a digit 1-3 straight after a pronoun
    for i, (kind, s, code) in enumerate(toks):
        if kind == "sense" and s.rstrip(".") in ("1", "2", "3"):
            prev = [t for t in toks[:i] if t[0] != "space"]
            if prev and (prev[-1][2][:1] == ["pron"] or prev[-1][0] == "proper" and
                         not any(t[2][:1] == ["noun"] for t in prev)):
                toks[i] = ("person", s, [s.rstrip(".")])

    out, i = [], 0
    while i < len(toks):
        kind, s, code = toks[i]
        if kind in RUN:
            j, run = i, []
            while j < len(toks):
                k = toks[j][0]
                if k in RUN:
                    run.append(toks[j])
                    j += 1
                elif k in ("space", "join") or toks[j][1] in ("[", "]", "?"):
                    j += 1
                else:
                    break
            while j > i + 1 and (toks[j - 1][0] in ("space", "join") or toks[j - 1][1] in ("[", "?")):
                j -= 1
            span = esc("".join(t[1] for t in toks[i:j]))
            code = pos_code([(t[0], t[2]) for t in run])
            if any(t[0] in ("class", "proper", "kind") for t in run):
                out.append(f'<pos norm="{code}">{span}</pos>')
            elif len(run) == 1 and kind in ("gen", "number"):
                out.append(f'<{kind} norm="{code}">{span}</{kind}>')
            elif len(run) == 1 and kind == "state":
                out.append(f'<gram type="state" norm="{code}">{span}</gram>')
            else:
                out.append(f'<gram norm="{code}">{span}</gram>')
            i = j
        elif kind == "stem":
            out.append(f'<gram type="stem" norm="{code[0]}">{esc(s)}</gram>')
            i += 1
        elif kind == "verbform":
            out.append(f'<gram type="verbform" norm="{code[0]}">{esc(s)}</gram>')
            i += 1
        elif kind == "sense":
            j, ns = i + 1, [code[0]]
            while j + 1 < len(toks) and toks[j][1] in (" ", ".") and toks[j + 1][0] == "sense" \
                    and sense_level(toks[j + 1][2][0]) != sense_level(ns[-1]):
                ns.append(toks[j + 1][2][0])
                j += 2
            out.append(f'<lbl type="sense" n="{".".join(ns)}">{esc("".join(t[1] for t in toks[i:j]))}</lbl>')
            i = j
        elif kind in ("word", "gloss"):
            j = i
            while j < len(toks) and (toks[j][0] in ("word", "gloss") or toks[j][0] == "space" and j + 1 < len(toks)
                                     and toks[j + 1][0] in ("word", "gloss") or toks[j][1] in ("?", "!", "'")):
                j += 1
            out.append(f'<gloss>{esc("".join(t[1] for t in toks[i:j]))}</gloss>')
            i = j
        elif kind == "label":
            out.append(f'<lbl type="{code[0]}"' + (f' n="{code[1]}"' if len(code) > 1 else "") + f">{esc(s)}</lbl>")
            i += 1
        elif kind == "text":
            found["bold_text"].append((where, s, code[0]))
            out.append(esc(s))
            i += 1
        else:  # space, punctuation, join
            out.append(esc(s))
            i += 1
    return "".join(out)


def sense_level(n):
    """The kind of a sense number (2.b.1 nests three kinds)."""
    if re.fullmatch(r"[IVX]+", n):
        return "roman"
    if re.fullmatch(r"[A-D](?:\.\d+)?", n):
        return "capital"
    return "digit" if n[0].isdigit() else "letter"


BOLD_OPEN = '<hi rend="bold">'
HI = re.compile(r"<hi\b[^>]*>|</hi>")


def tag_bold(tei, table, pattern, where, found):
    """Every <hi rend="bold"> of a sub-entry's TEI with its text
    classified (classify); elements inside it are kept."""
    out, pos = [], 0
    while (start := tei.find(BOLD_OPEN, pos)) >= 0:
        out.append(tei[pos:start + len(BOLD_OPEN)])
        depth, i = 1, start + len(BOLD_OPEN)
        inner_start = i
        for m in HI.finditer(tei, i):
            depth += 1 if m.group().startswith("<hi") else -1
            if not depth:
                end = m.start()
                break
        else:
            raise ValueError(f"{where}: a bold that isn't closed")
        inner = tei[inner_start:end]
        parts = re.split(r"(<[^>]+>(?:[^<]*</[^>]+>)?)", inner)
        out.append("".join(p if p.startswith("<") else classify(html.unescape(p), table, pattern, where, found)
                           for p in parts))
        out.append("</hi>")
        pos = end + len("</hi>")
    out.append(tei[pos:])
    return "".join(out)


TOKEN = re.compile(r"<[^>]+>|[^<]+")
MORE = re.compile(r"\+ ?(\d+) ?t\b\.?")


def tag_more(tei, where, found):
    """BDB's "+ 15 t." after a reference (the form occurs 15 times more) as
    <measure type="more-occurrences" quantity="15">. One inside a Hebrew
    word's <foreign> closes it first, as it is no part of the word. A bare
    "+" (and elsewhere) names no number and stays text."""
    out, stack = [], []
    for m in TOKEN.finditer(tei):
        s = m.group()
        if s.startswith("<"):
            if s.startswith("</"):
                stack.pop()
            elif not s.endswith("/>"):
                stack.append(s)
            out.append(s)
            continue
        if any(t.startswith("<ref") for t in stack):
            out.append(s)
            continue
        foreign = stack[-1] if stack and stack[-1].startswith("<foreign") else None

        def repl(c):
            found["more"].append(c[1])
            tag = f'<measure type="more-occurrences" quantity="{c[1]}">{c[0]}</measure>'
            if not foreign:
                return tag
            found["more_in_foreign"].append((where, html.unescape(s)))
            return f"</foreign>{tag}{foreign}"

        out.append(MORE.sub(repl, s))
    return re.sub(r"<foreign[^>]*>(\s*)</foreign>", r"\1", "".join(out))


LINK = re.compile(r'<ref target="([^"]+)">([^<]*)</ref>')

# How BDB points to a neighbouring entry without naming its word.
IDEM = re.compile(r"\bid\b\.?|\bforeg(?:oing|\.)|\bfoll(?:ow-?ing|\.)|√")
PAGE = re.compile(r"\bp\. ?\d+|\bsupra?\b\.?|\binfra?\b\.?|\babove\b|\bbelow\b")


def misread(a, b):
    """Whether two words of the same length differ in one letter: how the
    digitization misreads a word it refers to (חרר as חדר)."""
    return len(a) == len(b) > 1 and sum(x != y for x, y in zip(a, b)) == 1


def add_links(tei, links, where, found):
    """OpenScriptures' links between entries ([(target key, article,
    word)]) that Aquifer's text doesn't have (no link to that article or
    from that word): around the same Hebrew word; else, after a "v." (see), a
    word misread by one letter; else, where the text names none ("id.",
    "foregoing", "foll.", "p. 34", "above"), around the first of those.
    One with none of these is listed."""
    for target, article, word in links:
        linked = LINK.findall(tei)
        if any(t in (target, article) or skeleton(html.unescape(x)) == word for t, x in linked):
            continue
        depth, places, see = [], [None] * 4, False
        for m in TOKEN.finditer(tei):
            s = m.group()
            if s.startswith("</"):
                depth.pop()
            elif s.startswith("<"):
                if not s.endswith("/>"):
                    depth.append(re.match(r"<(\w+)", s)[1])
            elif not {"ref", "orth", "measure", "gloss"} & set(depth):
                if depth and depth[-1] == "foreign":
                    here = skeleton(html.unescape(s))
                    rank = 0 if word and here == word else 1 if see and misread(here, word) else None
                    if rank is not None and places[rank] is None:
                        places[rank] = tei.rfind("<foreign", 0, m.start()), m.end() + len("</foreign>"), s
                        if rank == 1:
                            guess = html.unescape(s)
                    continue
                see = see or bool(re.search(r"\bv\.", s))
                for rank, pattern in ((2, IDEM), (3, PAGE)):
                    if places[rank] is None and (i := pattern.search(s)):
                        places[rank] = m.start() + i.start(), m.start() + i.end(), i[0]
        found_at = next((p for p in places if p), None)
        if found_at and found_at is places[1]:
            found["links_misread"].append((where, guess, word, target))
        if found_at is None:
            found["links_not_found"].append((where, word, target))
            continue
        start, end, text = found_at
        tei = f'{tei[:start]}<ref target="{target}">{text}</ref>{tei[end:]}'
        found["links_added"].append((where, text, target))
    return tei


RESOURCE_REF = re.compile(r'(?P<hom>\b(?:III|II|IV|VI|V|I)\. ?)?<ref target="(?P<target>BDB\d+)">(?P<text>[^<]*)</ref>')


def correct_links(tei, fixes, found):
    """[[link]]: a sub-entry's links that a misread letter led to the wrong
    article, each named by the word it stands on."""
    for f in fixes:
        links = [m for m in LINK.finditer(tei) if skeleton(html.unescape(m[2])) == skeleton(f["word"])]
        if len(links) != 1:
            raise KeyError(f"[[link]] {f['unit']} {f['word']}: {len(links)} such links, not one")
        m = links[0]
        tei = f'{tei[:m.start()]}<ref target="{f["to"]}">{m[2]}</ref>{tei[m.end():]}'
        found["links_corrected"].append((f["unit"], html.unescape(m[2]), f["root"], m[1], f["to"]))
    return tei


def aim_links(tei, articles, target_key, found):
    """A link to an article whose text names one word of it (its consonants,
    and the homograph numeral printed before it where several share them)
    leads to that word's own key."""
    def repl(m):
        words = articles.get(m["target"], [])
        hits = [u for u in words if u["hw"] and u["hw"] == skeleton(html.unescape(m["text"]))]
        if len(hits) > 1 and m["hom"]:
            numeral = m["hom"].strip(" .")
            hits = [u for u in hits if u["mod"] and numeral in u["mod"].split()]
        # a mere "see" entry isn't what is meant when one word is left beside it
        if len(hits) > 1:
            hits = [u for u in hits if u["strongs"]]
        if len(hits) != 1:
            return m[0]
        k = target_key(hits[0])
        if k != m["target"]:
            found["links_aimed"].append(k)
        return f'{m["hom"] or ""}<ref target="{k}">{m["text"]}</ref>'

    return RESOURCE_REF.sub(repl, tei)


# Elements whose text a gloss is never tagged inside.
CLOSED = re.compile(r"<(ref|foreign|orth|lbl|pos|gram|gen|number|idno|measure|gloss)\b[^>]*>.*?</\1>")


def tag_glosses(tei, defs, where, found):
    """OpenScriptures' glosses (its entry's <def>s), in order, as <gloss>
    around the same words in Aquifer's text: a whole word or phrase, any
    case, in plain or styled text, not inside an element that holds a
    field already (CLOSED: a reference, a foreign word, a gloss...). A gloss
    not found is listed; the next is looked for after the last one found."""
    pos = 0
    for d in defs:
        closed = [m.span() for m in CLOSED.finditer(tei, pos)]
        pattern = re.compile(r"(?<![\w-])" + r"\s+".join(re.escape(esc(w)) for w in d.split()) + r"(?![\w-])", re.I)
        for m in pattern.finditer(tei, pos):
            s = m.start()
            if tei[s - len("<gloss>"):s] == "<gloss>" and tei.startswith("</gloss>", m.end()):
                pos = m.end()  # a gloss in bold, tagged already
                break
            if tei.rfind("<", 0, s) > tei.rfind(">", 0, s) or any(a < s < b for a, b in closed):
                continue
            tei = f"{tei[:s]}<gloss>{m.group()}</gloss>{tei[m.end():]}"
            pos = m.end() + len("<gloss></gloss>")
            break
        else:
            found["glosses_not_found"].append((where, d))
    return tei


SENSE_MARK = re.compile(r'<hi rend="bold">(?:<gram type="stem" norm="([^"]*)">[^<]*</gram>'
                        r'|<lbl type="sense" n="([^"]*)">[^<]*</lbl>)')
# A label inside a bold run, after a part of speech, gender, number or stem
# alone: "n.pr.m. 1.", "Hiph. 1.".
BOLD_LABEL = re.compile(r'(<hi rend="bold">(?:<(pos|gen|number|gram)\b[^>]*>[^<]*</\2>\s*)+)'
                        r'(?=<(?:lbl type="sense"|gram type="stem") )')
# A bold run that opens with a space or a mark before its label.
BOLD_LEAD = re.compile(r'<hi rend="bold">([\s.:(†—]+)(?=<(?:lbl type="sense"|gram type="stem") )')
# "... = Qal 1 c. Hithp. conspire": a stem's label after a sense's in a run.
RUN_STEM = re.compile(r'(<lbl type="sense" n="[^"]*">[^<]*</lbl>\)?\.?)\s+(?=<gram type="stem" [^>]*>[^<]*\.</gram></hi>)')
SENSE_RANK = {"roman": 1, "capital": 2, "digit": 3, "letter": 4}
ROMAN_VALUES = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
TAG = re.compile(r"<(/?)[^>]*?(/?)>")


def sense_parts(n):
    """A sense label's numbers as [(kind, value)]: "2.b" → [(digit, 2), (letter, 2)]."""
    out = []
    for part in n.split("."):
        for x in re.findall(r"\d+|[IVX]+(?![a-z])|[A-Za-z]", part):
            kind = sense_level(x)
            value = (int(x) if kind == "digit" else ROMAN_VALUES.index(x) + 1 if kind == "roman" and x in ROMAN_VALUES
                     else ord(x) - 64 if kind == "capital" else ord(x) - 96 if kind == "letter" else 0)
            out.append((kind, value))
    return out


# What stands before a label that only refers to a sense: "cf. Qal 2", "v.
# חָבַל 1", "pass. of Hiph.", "(= 3".
REFERENCE = re.compile(r"(?:(?<!q\.)(?<!q\. )\bv|\bvid|\bcf|\bsub|\bsee|\bas|\bBH|\bNH|\bQr|\bKt|\bof|\bread|\brd|=|√|\()\.?"
                       r"\s*(?:[IV]+\.\s*)?(?:[\u0590-\u05ff]+\s*)?$")
ASPECT = re.compile(r"\W*(?:\d+\s*)?(?:[a-z]+\.:?\s*)?(?:Pf|Impf|Imv|Inf|Pt)\b")
# The same with the meaning before it: "Pi. overlay, plate: Pf.", "Hiph. 1. make rich".
OPENS = re.compile(r"\W*(?:1\. |[a-z][^.;()\u0590-\u05ff]{2,50}:\s*(?:\d+\. )?(?:Pf|Impf|Imv|Inf|Pt)\b)")
BESIDE = re.compile(r"<(pos|gen|number|gram|orth)\b[^>]*>(?:<foreign[^>]*>)?([^<]*)(?:</foreign>)?</\1>[\])]?(?:</hi>)?\s*$")


STEM_NEXT = re.compile(r'(?:</hi>)?[\s,;.]*(?:<hi rend="bold">)?<gram type="stem" ')
AFTER_DASH = re.compile(r"—\s*(?:<lbl type=\"allCited\">†</lbl>\s*|†\s*)?$")


def is_heading(tei, m, opened_at):
    """Whether the label `m` heads a sense where it stands, rather than
    refers to one. `opened_at`: where the label before it ends, when that
    one started a sense."""
    def plain(s):
        return html.unescape(re.sub(r"<[^>]+>", "", s))

    before = plain(tei[max(0, m.start() - 80):m.start()].partition(">")[2] if m.start() > 80 else tei[:m.start()]).rstrip()
    full_stop = plain(m[0]).rstrip().endswith(".")
    after = plain(tei[m.end():m.end() + 300])
    if m[1] and (ASPECT.match(after) and before[-1:] == "." or OPENS.match(after)) and before[-1:] not in ("=", "("):
        return True
    beside = BESIDE.search(tei[:m.start()])
    if beside and beside[1] == "gram":
        # "Hiph. 1." opens Hiphil and its first sense; "cf. Qal 1" refers.
        if not m[1] and opened_at and tei[opened_at:m.start()].strip() == "</hi>":
            return True
        return full_stop and beside[2].endswith(".") and not re.search(r"\b(?:v|cf|sub|of)\.? \S+$", before) and (
            bool(m[1]) and bool(ASPECT.match(after)) or not re.search(r"[1aIA]\.?$", m[2] or "1"))
    if before == "" or before[-1] in "—;:)†?-" or beside or before.endswith(" only"):
        return True
    if before[-1] == "." and not re.search(r"(?:\bv|\bcf|\bsub|q\.v|\bid)\.$", before):
        return True
    if REFERENCE.search(before):
        return False
    return bool(ASPECT.match(after)) if m[1] else full_stop


LETTER_OR_GENDER = re.compile(r'<lbl type="sense" n="([^"]*)">|<hi rend="bold"><gen norm="([fm])">([fm]\.)</gen></hi>')


def letters_not_genders(tei):
    """The senses f and m of a row of letters: a bold "f." after a sense e
    (or "m." after l) is the next letter, not "feminine"."""
    last = [""]

    def repl(m):
        if m[1] is not None:
            last[0] = m[1].split(".")[-1]
        elif last[0] == chr(ord(m[2]) - 1):
            last[0] = m[2]
            return f'<hi rend="bold"><lbl type="sense" n="{m[2]}">{m[3]}</lbl></hi>'
        return m[0]

    return LETTER_OR_GENDER.sub(repl, tei)


def nest_senses(tei, found):
    """Nested <sense> elements from BDB's own stem and sense labels (best
    effort, merge rule 12). A label starts a sense when it stands at the
    top level of the sub-entry as a heading (is_heading), and its
    numbers continue the order: a stem not yet seen, or each number the
    first of its kind (1, a, I, A) under its parent or the next after its
    sibling. A stem's sense holds the numbered senses after it; a number
    nests under the kinds above it (roman, capital, digit, letter). Other
    labels (references such as cf. Qal 2 b, numbers out of order) stay
    where they are inside the current sense, counted."""
    tei = letters_not_genders(tei)
    tei = BOLD_LEAD.sub(r'\1<hi rend="bold">', tei)
    tei = RUN_STEM.sub(r'\1</hi> <hi rend="bold">', tei)
    while (split := BOLD_LABEL.sub(lambda m: m[1].rstrip() + '</hi> <hi rend="bold">', tei)) != tei:
        tei = split
    depth_at, depth = {}, 0
    marks = list(SENSE_MARK.finditer(tei))
    starts = {m.start() for m in marks}
    for m in TAG.finditer(tei):
        if m.start() in starts:
            depth_at[m.start()] = depth
        if m[1]:
            depth -= 1
        elif not m[2]:
            depth += 1
    out, pos, stack, stems, label_end, opened, listed = [], 0, [], set(), None, False, False
    for m in marks:
        new = None
        after_list, listed = listed, bool(m[1] and STEM_NEXT.match(tei, m.end()))
        if m[1]:
            # "only Niph. Hiph. beguile": the last of a list heads what follows.
            if m[1] not in stems and not listed:
                new = [("stem", m[1])]
        else:
            new = list(stack)
            for kind, value in sense_parts(m[2]):
                rank = SENSE_RANK[kind]
                while new and new[-1][0] != "stem" and SENSE_RANK[new[-1][0]] > rank:
                    new.pop()
                if new and new[-1][0] == kind and value == new[-1][1] + 1:
                    new[-1] = (kind, value)
                elif value == 1 and not (new and new[-1][0] == kind):
                    new.append((kind, value))
                elif value == 1 and new[-1][1] > 1 and AFTER_DASH.search(tei[:m.start()]):
                    # "1. cook, 2. guardsman;—1. cook ...": the senses named, then told
                    new[-1] = (kind, value)
                else:
                    new = None
                    break
        if new and (depth_at[m.start()] != 0 or not (after_list or is_heading(tei, m, opened and label_end))):
            new = None
        label_end, opened = m.end(), new is not None
        if new is None:
            found["senses_not_nested"].append(m[0])
            continue
        common = 0
        while common < min(len(stack), len(new)) and stack[common] == new[common]:
            common += 1
        out.append(tei[pos:m.start()] + "</sense>" * (len(stack) - common) + "<sense>" * (len(new) - common))
        if m[1]:
            stems.add(m[1])
        pos, stack = m.start(), new
    out.append(tei[pos:] + "</sense>" * len(stack))
    return "".join(out)


def quirks_md(found):
    """FIXES.md's list of what the tagging met in the text (its quirks
    block)."""
    def cell(s):
        return s.replace("|", "\\|")

    def opening(tei):
        text = html.unescape(re.sub(r"<[^>]+>", "", tei))
        return cell(" ".join(text.split())[:60] + ("…" if len(text) > 60 else ""))

    lines = []

    def table(title, intro, head, rows):
        lines.extend([f"### {title} ({len(rows)})", "", intro, "", "| " + " | ".join(head) + " |",
                      "|" + "---|" * len(head)])
        lines.extend("| " + " | ".join(cell(c) or "(none)" for c in row) + " |" for row in rows)
        lines.append("")

    table("Homograph numerals misread as digits",
          "Rule 8: read, and printed, as the numeral OpenScriptures' entry has.",
          ("Sub-entry", "Printed", "Read"), found["misread_homographs"])
    table("Homograph numerals without their dot, with two, or with a space before it",
          "Rule 8: tagged as printed.", ("Sub-entry", "Printed"), found["homograph_dots"])
    table("Homograph numerals that differ from OpenScriptures'",
          "Rule 8: the tag follows Aquifer's text. Mostly cross-references that name several homographs, "
          "and sub-entries one of the two editions numbers and the other doesn't.",
          ("Sub-entry", "Aquifer", "OpenScriptures"), found["homograph_differs"])
    table("Openings not tagged",
          "Rule 8: these sub-entries don't open with a headword in the usual form (a cross-reference, a "
          "headword in bold, a list of prefixes); their text is left as it is.",
          ("Sub-entry", "Opening"), [(uid, opening(tei)) for uid, tei in found["untagged_openings"]])
    table("Misprinted labels",
          "Rule 9: tagged as the label meant (`[bold_label_typo]`), the text left as printed.",
          ("Sub-entry", "Printed", "Read as"), found["label_typos"])
    table("Sub-entries added from OpenScriptures",
          "Rule 13: BDB entries Aquifer's text lacks, with OpenScriptures' text (`[[added]]`).",
          ("Sub-entry", "OpenScriptures' entry", "What it is"), found["added_units"])
    table("Sub-entries put back together",
          "Rule 13: Aquifer sets a part of one as a sub-entry of its own, under other words' numbers (`[[join]]`).",
          ("Part", "Of", "What it is"), found["joined_units"])
    table("Strong's numbers added from OpenScriptures",
          "Rule 14: the sub-entry carried another number, or none, in Aquifer.",
          ("Sub-entry", "Headword", "Number"), found["added_numbers"])
    table("References put back to the numbers BDB prints",
          "Rule 15: linked by Aquifer under the numbers of English Bibles.",
          ("Sub-entry", "Aquifer's link", "Printed"), found["renumbered"])
    table("References to verses the Hebrew Bible doesn't have",
          "Rule 15: left as they are. Mostly misprints of BDB or of the digitization; which verse is meant "
          "needs the printed page.", ("Sub-entry", "Reference", "Printed"), found["not_in_leningrad"])
    table("Counts that stood inside a Hebrew word",
          "Rule 16: moved out of it.", ("Sub-entry", "Text"), found["more_in_foreign"])
    table("Links led astray by a misread letter",
          "Rule 17: the word stays as the digitization has it; the link leads to the word meant (`[[link]]`).",
          ("Sub-entry", "Word", "Meant", "Aquifer's link", "Now"), found["links_corrected"])
    table("Links put on a word misread by one letter",
          "Rule 17: the word stays as the digitization has it; the link leads where OpenScriptures' does.",
          ("Sub-entry", "Word", "Meant", "Links to"), found["links_misread"])
    table("Links of OpenScriptures not placed",
          "Rule 17: the text neither names the word nor points to it.",
          ("Sub-entry", "Word", "Links to"), found["links_not_found"])
    table("Glosses of OpenScriptures not found in Aquifer's text",
          "Rule 11: not tagged. Mostly a gloss the two digitizations word or spell differently, one printed "
          "in another script in Aquifer, or one inside a part already tagged.",
          ("Sub-entry", "Gloss"), found["glosses_not_found"])
    table("Bold text that isn't a label",
          "Rule 9: left as bold text (`[bold_label]` kind `text`).",
          ("Sub-entry", "Text", "What it is"), found["bold_text"])
    return "\n".join(lines)


# ------------------------------------------------------------------ merge

def key(n, aug=""):
    return f"H{n:04d}{aug.upper()}"


def label(n, aug=""):
    return f"H{n}{aug}"


def merge(module_dir, config):
    paths = config["source_paths"]
    units = split_units(read_aquifer(paths))
    stats = {"fixes": apply_fixes(units, fixes(module_dir, config)), "paren_runs": []}
    found = {k: [] for k in ("untagged_openings", "misread_homographs", "homograph_dots", "homograph_differs",
                             "label_typos", "bold_text", "glosses_not_found", "senses_not_nested", "added_numbers",
                             "renumbered", "not_in_leningrad", "more", "more_in_foreign", "links_not_found",
                             "links_added", "links_aimed", "links_corrected", "links_misread")}
    added = config.get("added", [])
    found["added_units"] = add_units(units, added)
    found["joined_units"] = join_units(units, config.get("join", []))
    for u in units:
        printed_numbers(u, found)
        stats["paren_runs"] += [(u["id"], *r) for r in fix_paren_runs(u)]
        u["strongs"] = strongs_numbers(u)
        u["hw"] = skeleton(headword(u))
    oshb_entries, index = read_oshb(paths)
    paired = pair(units, oshb_entries, index)
    for p in config.get("pair", []):
        # A pairing by hand: the alignment took a neighbour of the same letters.
        if p["entry"] not in paired.values():
            raise ValueError(f"[[pair]] {p['entry']}: no such paired entry, drop it")
        for u in [u for u, o in paired.items() if o == p["entry"]]:
            del paired[u]
        paired[p["unit"]] = p["entry"]
    for a in added:
        paired[a["after"] + "a"] = a["entry"]
    add_numbers(units, paired, index, found)

    # What the index says of each (sub-entry, Strong's number): lettered
    # number, TWOT, transliteration and gloss, taken from the paired OSHB
    # entry only where it gives that same number; else the transliteration
    # and gloss of the number's only row in the index, when that is the same
    # word.
    rows = {}
    for xs in index.values():
        for x in xs:
            rows.setdefault(x["strong"], []).append(x)
    extra = {}
    for u in units:
        for n in u["strongs"]:
            own = [x for x in index.get(paired.get(u["id"]), []) if x["strong"] == n]
            if own:
                extra[(u["id"], n)] = own[-1]
            elif len(rows.get(n, [])) == 1 and u["hw"] and loose(rows[n][0]["hw"]) == loose(u["hw"]):
                extra[(u["id"], n)] = dict(rows[n][0], aug="", twot="")

    holders = {}
    for u in units:
        for n in u["strongs"]:
            holders.setdefault(key(n), []).append(u["id"])
            if extra.get((u["id"], n), {}).get("aug"):
                holders.setdefault(key(n, extra[(u["id"], n)]["aug"]), []).append(u["id"])

    def target_key(u):
        """The key that opens a sub-entry: its number (plain, else lettered)
        when that is its alone, else its article."""
        plain = [key(n) for n in u["strongs"]]
        lettered = [key(n, extra[(u["id"], n)]["aug"]) for n in u["strongs"] if extra.get((u["id"], n), {}).get("aug")]
        return next((k for k in plain + lettered if holders[k] == [u["id"]]), u["article"])

    articles = {}
    for u in units:
        articles.setdefault(u["article"], []).append(u)
    stats["unresolved"], stats["stray"] = [], []
    mods = {o[0]: o[3] for o in oshb_entries}
    defs = {o[0]: o[4] for o in oshb_entries}
    tables = {lang: label_table(config, lang) for lang in ("heb", "arc")}
    by_id = {u["id"]: u for u in units}
    unit_of = {o: by_id[uid] for uid, o in paired.items()}
    links = {o[0]: o[5] for o in oshb_entries}
    hw_of = {o[0]: o[2] for o in oshb_entries}
    for u in units:
        u["mod"] = mods.get(paired.get(u["id"]))
    for u in units:
        u["tei"], refs, stray = to_tei(u)
        stats["unresolved"] += [(u["id"], r) for r in refs]
        stats["stray"] += [(u["id"], *s) for s in stray]
        u["tei"] = tag_opening(u, found)
        u["tei"] = tag_bold(u["tei"], *tables[u["lang"]], u["id"], found)
        u["tei"] = tag_more(u["tei"], u["id"], found)
        u["tei"] = correct_links(u["tei"], [f for f in config.get("link", []) if f["unit"] == u["id"]], found)
        # A link of OpenScriptures whose text is the entry's id stands for its headword.
        wanted = [(target_key(unit_of[o]), unit_of[o]["article"], skeleton(text) or hw_of[o])
                  for o, text in links.get(paired.get(u["id"]), []) if o in unit_of and unit_of[o] is not u
                  and unit_of[o]["article"] != config.get("no_link", {}).get(u["id"])]
        u["tei"] = add_links(u["tei"], wanted, u["id"], found)
        u["tei"] = aim_links(u["tei"], articles, target_key, found)
        u["tei"] = tag_glosses(u["tei"], defs.get(paired.get(u["id"]), []), u["id"], found)
        u["tei"] = nest_senses(u["tei"], found)

    for u in units:
        for ref, text in re.findall(r'<ref osisRef="([^"]+)">([^<]*)</ref>', u["tei"]):
            ends = [end.split(".") for end in ref.split("-")]
            if any(len(e) == 3 and e[0] in LENINGRAD and not in_leningrad(e[0], int(e[1]), int(e[2])) for e in ends):
                found["not_in_leningrad"].append((u["id"], ref, text))

    def strong(u, m):
        aug = extra.get((u["id"], m), {}).get("aug", "")
        scheme = ' subtype="openscriptures"' if aug else ""  # the letter is OpenScriptures' own
        return f'<hi rend="bold"><idno type="strong"{scheme}>{label(m, aug)}</idno></hi>'

    def header(u, n):
        """The line above a sub-entry: the key's own number with its
        transliteration, gloss and TWOT number, the sub-entry's other
        numbers, and the article it stands under."""
        x = extra.get((u["id"], n), {})
        parts = [strong(u, n) + (f' <pron>{esc(x["xlit"])}</pron>' if x.get("xlit") else "")]
        if x.get("gloss"):
            parts.append(f'<gloss>{esc(x["gloss"])}</gloss>')
        if x.get("twot"):
            parts.append(f'TWOT <idno type="twot">{esc(x["twot"])}</idno>')
        others = [strong(u, m) for m in u["strongs"] if m != n]
        if others:
            parts.append("also " + ", ".join(others))
        first = articles[u["article"]][0]
        if first is not u:
            parts.append(f'<xr type="article">under <ref target="{u["article"]}">'
                         f'{esc(headword(first)) or esc(u["article"])}</ref></xr>')
        return " · ".join(parts)

    def count(u):
        m = re.search(r'<measure type="occurrences" quantity="(\d+)">', u["tei"])
        return int(m[1]) if m else -1

    # A number of several words lists the one BDB counts most often first
    # (H1004: house, then between), then those OpenScriptures files under it
    # too, by its letter for them, each in BDB's order.
    by_key = {}
    places = [(-count(u), n not in {x["strong"] for x in index.get(paired.get(u["id"]), [])},
               extra.get((u["id"], n), {}).get("aug") or "~", i, n, u)
              for i, u in enumerate(units) for n in u["strongs"]]
    for *_, n, u in sorted(places, key=lambda p: p[:4]):
        block = f'<hom n="{u["id"]}">{header(u, n)}<lb/>{u["tei"]}</hom>'
        by_key.setdefault(key(n), []).append(block)
        aug = extra.get((u["id"], n), {}).get("aug")
        if aug:
            by_key.setdefault(key(n, aug), []).append(block)

    # One key per article (a BDB root or word group): the target of "see"
    # links. It holds the sub-entries without a Strong's number in full
    # (roots, cross-references) and links to the others' keys.
    for art_id, members in articles.items():
        blocks = []
        for u in members:
            if u["strongs"]:
                links = ", ".join(f'<ref target="{key(n)}">{label(n)}</ref>' for n in u["strongs"])
                blocks.append(f'<foreign xml:lang="he">{esc(headword(u))}</foreign> → {links}')
            else:
                blocks.append(u["tei"])
        by_key[art_id] = blocks

    entries = [([k], "<lb/><lb/>".join(blocks)) for k, blocks in sorted(by_key.items())]

    known = set(by_key)
    dangling = sorted({t for _, inner in entries for t in re.findall(r'<ref target="([^"]+)"', inner)} - known)
    if dangling:
        raise ValueError(f"links to keys that don't exist: {dangling[:10]}")

    stats["entries"] = len(entries)
    stats["strongs_keys"] = sum(1 for k in by_key if re.fullmatch(r"H\d{4}", k))
    stats["lettered_keys"] = sum(1 for k in by_key if re.fullmatch(r"H\d{4}[A-Z]", k))
    stats["article_keys"] = len(articles)
    stats["sub_entries"] = len(units)
    stats["sub_entries_without_strongs"] = sum(1 for u in units if not u["strongs"])
    stats["paired_with_openscriptures"] = len(paired)
    stats["with_twot"] = len({uid for (uid, n), x in extra.items() if x["twot"]})
    stats["with_transliteration"] = len({uid for (uid, n), x in extra.items() if x["xlit"]})
    stats["with_index_gloss"] = len({uid for (uid, n), x in extra.items() if x["gloss"]})
    stats["unpaired"] = [(u["id"], headword(u)) for u in units if u["id"] not in paired]
    stats["unresolved_references"] = len(stats["unresolved"])
    stats["stray_tags"] = len(stats["stray"])
    stats["paren_run_count"] = len(stats["paren_runs"])
    tags = "".join(u["tei"] for u in units)
    for name, pattern in (("headwords", r"<orth>"), ("homograph_numerals", r'<lbl type="homograph"'),
                          ("occurrence_counts", r'<measure type="occurrences"'), ("parts_of_speech", r"<pos "),
                          ("stems", r'<gram type="stem"'), ("sense_numbers", r'<lbl type="sense"'),
                          ("glosses", r"<gloss>"), ("senses", r"<sense>")):
        stats[name] = len(re.findall(pattern, tags))
    stats["counts_of_more_occurrences"] = len(found["more"])
    stats["links_aimed_at_a_word"] = len(found["links_aimed"])
    stats["links_added"] = len(found["links_added"])
    stats["sense_numbers_not_nested"] = len(found["senses_not_nested"])
    stats["quirks_md"] = quirks_md(found)
    return entries, stats
