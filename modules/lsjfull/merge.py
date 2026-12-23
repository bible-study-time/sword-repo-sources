"""Perseus' Liddell-Scott-Jones (TEI P4, Beta Code) -> TEI entries.

Each entry is keyed by its headword, without the marks for vowel length; a
headword LSJ enters several times gets "(2)", "(3)" after the first. The
rules are in MODULE.md.
"""

import collections
import html
import re
import xml.etree.ElementTree as ET

from swordtools.betacode import bare, from_betacode, without_length

# Perseus' number for each New Testament book (tlg0031.tlgNNN), as OSIS.
NT = dict(enumerate(("Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev").split(), 1))
NT_URN = re.compile(r"urn:cts:greekLit:tlg0031\.tlg0(\d\d)\b")
VERSE = re.compile(r"(\d+)\.(\d+)")
SPACE = re.compile(r"\s+")
# Elements kept under a TEI name of their own; the rest are listed in
# PLAIN (their text only) or handled in render(). An unknown one stops the
# build.
GRAMMAR = {"gram", "tns", "mood", "per", "number", "subc"}
PLAIN = {"author", "biblScope", "title", "date", "placeName", "name", "abbr", "lbl", "gramGrp", "cit", "xr", "num", "note", "sic", "corr"}
WRAP = {"itype": ('<form type="inflected">', "</form>"), "pos": ("<pos>", "</pos>"), "pron": ("<pron>", "</pron>"), "etym": ("<etym>", "</etym>"), "gen": ('<gen>', "</gen>")}


def esc(text):
    return html.escape(text, quote=False)


class Merge:
    def __init__(self):
        self.stats = collections.Counter()
        self.keys = {}  # source key -> module key
        self.first = {}  # headword in capitals -> its first entry's key

    def assign_keys(self, source_keys):
        seen = collections.Counter()
        for key in source_keys:
            head = headword(key)
            seen[head.upper()] += 1
            n = seen[head.upper()]
            self.keys[key] = head if n == 1 else f"{head} ({n})"
            self.first.setdefault(head.upper(), head)
        self.stats["headwords entered more than once"] = sum(n > 1 for n in seen.values())

    def text(self, text, greek):
        if not text:
            return ""
        return esc(SPACE.sub(" ", from_betacode(text) if greek else text))

    def children(self, el, greek):
        out = [self.text(el.text, greek)]
        for c in el:
            out.append(self.render(c, greek))
            out.append(self.text(c.tail, greek))
        return "".join(out)

    def render(self, el, greek=False):
        tag = el.tag
        greek = el.get("lang") == "greek" or (greek and tag not in ("bibl", "tr"))
        if tag == "pb":
            return ""
        inner = self.children(el, greek)
        if not inner.strip():
            return inner and " "
        if tag == "sense":
            n = el.get("n")
            level = el.get("level")
            mark = f' n="{esc(n)}" level="{level}"' if level != "0" else ""
            self.stats["senses"] += 1
            return f"<sense{mark}>{inner}</sense>"
        if tag == "tr":
            # The comma or stop after a meaning isn't part of it.
            m = re.fullmatch(r"(\s*)(.*?)([,.;:]?\s*)", inner, re.S)
            self.stats["meanings"] += 1
            return f"{m[1]}<gloss>{m[2]}</gloss>{m[3]}" if m[2] else inner
        if tag == "bibl":
            self.stats["citations"] += 1
            return self.bibl(el, inner)
        if tag == "ref":
            return self.link(el, inner)
        if tag in ("foreign", "quote"):
            return f'<foreign xml:lang="grc">{inner}</foreign>' if greek else inner
        if tag == "orth":
            self.stats["further forms"] += 1
            return f"<orth>{inner}</orth>"
        if tag == "hi":
            rend = {"ital": "italic", "italic": "italic", "bold": "bold", "sup": "super", "underline": "underline"}[el.get("rend")]
            return f'<hi rend="{rend}">{inner}</hi>'
        if tag in GRAMMAR:
            return f"<gram>{inner}</gram>"
        if tag in WRAP:
            before, after = WRAP[tag]
            return before + inner + after
        if tag in PLAIN:
            return inner
        raise ValueError(f"unknown element <{tag}>")

    def bibl(self, el, inner):
        inner = SPACE.sub(" ", inner)
        m = NT_URN.match(el.get("n") or "")
        scope = el.findtext("biblScope") or ""
        v = VERSE.fullmatch(scope.strip().rstrip(","))
        if m and v:
            self.stats["New Testament citations linked"] += 1
            return f'<bibl><ref osisRef="{NT[int(m[1])]}.{v[1]}.{v[2]}">{inner.strip()}</ref></bibl>'
        return f"<bibl>{inner.strip()}</bibl>" + (" " if inner.endswith(" ") else "")

    def link(self, el, inner):
        word = without_length(from_betacode(SPACE.sub(" ", "".join(el.itertext())))).strip(" .,·;")
        target = self.first.get(word.upper())
        if target:
            self.stats["links to another entry"] += 1
            return f'<ref target="{esc(target.upper())}"><foreign xml:lang="grc">{inner}</foreign></ref>'
        return f'<foreign xml:lang="grc">{inner}</foreign>'

    def entry(self, el):
        key = self.keys[el.get("key")]
        head = headword(el.get("key"))
        out = [self.text(el.text, False)]
        for i, c in enumerate(el):
            out.append(self.headword(c, head) if i == 0 and c.tag == "orth" else self.render(c))
            out.append(self.text(c.tail, False))
        self.stats["entries"] += 1
        inner = SPACE.sub(" ", "".join(out)).strip()
        inner = re.sub(r"\s+(</(?:sense|foreign|gloss|bibl)>)", r"\1 ", inner)
        inner = re.sub(r" +([,;:.)])", r"\1", SPACE.sub(" ", inner)).strip()
        return [key], inner

    def headword(self, orth, head):
        """The headword plain, so it reads and copies as a word; the printed
        form after it when that marks vowel length."""
        printed = from_betacode("".join(orth.itertext())).strip()
        colon = "" if not printed.endswith("·") else ":"
        printed = printed.rstrip("·")
        joined = printed.replace("-", "")
        if without_length(joined) != head:
            self.stats["headwords shown as printed"] += 1
            return f"<orth>{esc(printed)}</orth>{colon}"
        length = f" <pron>[{esc(joined)}]</pron>" if joined != head else ""
        return f"<orth>{esc(head)}</orth>{length}{colon}"


def headword(source_key):
    """The key in Unicode; an editor's brackets (letters restored or added)
    are left to the printed form."""
    return without_length(from_betacode(re.sub(r"\d+$|[<>\[\]]", "", source_key))).strip()


def source_entries(paths):
    for path in paths:
        for _, el in ET.iterparse(path):
            if el.tag == "entryFree":
                yield el
                el.clear()


def join_split(config, entries, stats):
    """module.toml's `split`: entries headed by two spellings that the source
    cuts in two, all the text under the second ("ἐπιτιμάω, Ion. and Delph." /
    "ἐπιτιμέω, ..."): one entry again, under both."""
    split = set(config["module"].get("split", []))
    out, held = [], None
    for keys, inner in entries:
        if held:
            keys, inner = held[0] + keys, f"{held[1]} {inner}"
            stats["split entries joined"] += 1
            stats["entries"] -= 1
            held = None
        if keys[-1] in split:
            split.discard(keys[-1])
            held = (keys, inner)
        else:
            out.append((keys, inner))
    if split:
        raise ValueError(f"split: no entry {sorted(split)}")
    return out


def second_headwords(config, entries, stats):
    """module.toml's [also]: a New Testament lemma LSJ files under another
    headword, as an extra key of that entry; numbered like a homograph where
    LSJ gives the lemma an entry of its own that only points there (γίνομαι,
    "v. γιγν-"), so both are found."""
    by_key = {k: keys for keys, _ in entries for k in keys}
    taken = {k.upper() for k in by_key}
    for lemma, target in config.get("also", {}).items():
        if target not in by_key:
            raise ValueError(f"[also] {lemma}: no entry {target}")
        key, n = lemma, 1
        while key.upper() in taken:
            n += 1
            key = f"{lemma} ({n})"
        taken.add(key.upper())
        by_key[target].append(key)
        stats["second headwords"] += 1


def merge(module_dir, config):
    names = sorted(config["source_paths"], key=lambda n: int(re.search(r"(\d+)\.xml$", n)[1]))
    paths = [config["source_paths"][n] for n in names]
    m = Merge()
    m.assign_keys([el.get("key") for el in source_entries(paths)])
    entries = [m.entry(el) for el in source_entries(paths)]
    entries = join_split(config, entries, m.stats)
    second_headwords(config, entries, m.stats)
    # Capitals, as the driver stores keys, so that a link's target is
    # spelled like the key it names.
    entries = [([k.upper() for k in keys], inner) for keys, inner in entries]
    entries.sort(key=lambda e: (bare(e[0][0]), e[0][0]))
    return entries, dict(m.stats)
