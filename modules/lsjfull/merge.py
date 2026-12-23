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
    def __init__(self, config):
        self.stats = collections.Counter()
        self.keys = {}  # source key -> module key
        self.first = {}  # headword in capitals -> its first entry's key
        self.corrected = dict(config.get("headword", {}))
        self.names = dict(config.get("names", {}))
        self.also = config.get("also", {})
        self.parted = config.get("parted", [])

    def assign_keys(self, source_keys):
        seen = collections.Counter()
        for key in source_keys:
            head = self.head(key)
            seen[head.upper()] += 1
            n = seen[head.upper()]
            self.keys[key] = head if n == 1 else f"{head} ({n})"
            self.first.setdefault(head.upper(), head)
        self.stats["headwords entered more than once"] = sum(n > 1 for n in seen.values())
        # A "v. word" leads as well to a word parted from another entry and
        # to a second headword.
        for part in self.parted:
            self.first.setdefault(part["word"].upper(), part["word"])
        for lemma, target in self.also.items():
            self.first.setdefault(lemma.upper(), target)
        unknown = [w for w in self.corrected if w not in {headword(k) for k in source_keys}]
        if unknown:
            raise ValueError(f"[headword]: no entry {unknown}")

    def head(self, source_key):
        head = headword(source_key)
        return self.corrected.get(head, head)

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
        head = self.head(el.get("key"))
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
        misprint = next((old for old, new in self.corrected.items() if new == head and without_length(joined) == old), None)
        if misprint:
            joined = correct(joined, misprint, head)
            self.stats["headwords corrected"] += 1
        name = self.names.pop(head, None)
        if without_length(joined) != head:
            self.stats["headwords shown as printed"] += 1
            return f"<orth>{esc(printed)}</orth>{colon}"
        length = f" <pron>[{esc(joined)}]</pron>" if joined != head else ""
        proper = f" (<orth>{esc(name)}</orth>)" if name else ""
        return f"<orth>{esc(head)}</orth>{length}{proper}{colon}"


def headword(source_key):
    """The key in Unicode; an editor's brackets (letters restored or added)
    are left to the printed form."""
    return without_length(from_betacode(re.sub(r"\d+$|[<>\[\]]", "", source_key))).strip()


def correct(printed, old, new):
    """The printed form with the letters changed that differ between the
    source's headword and the right one; its length marks stay."""
    if len(old) != len(new):
        raise ValueError(f"[headword] {old}: {new} has another length")
    for i, (a, b) in enumerate(zip(old, new)):
        if a != b:
            at = -1
            for _ in range(old[: i + 1].count(a)):
                at = printed.index(a, at + 1)
            printed = printed[:at] + b + printed[at + 1 :]
    return printed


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
    out, held, joined = [], None, []
    for keys, inner in entries:
        if held:
            joined.append(f"{held[0][-1]} + {keys[0]}")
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
    return out, joined


def part_words(config, entries, stats):
    """module.toml's [[parted]]: a word the source runs on in the entry before
    it, as an ending ("-έω, to be weak" in ἀσθένεια), becomes an entry of its
    own from there on."""
    wanted = {p["entry"]: p for p in config.get("parted", [])}
    taken = {k.upper() for keys, _ in entries for k in keys}
    out = []
    for keys, inner in entries:
        part = wanted.pop(keys[0], None)
        if not part:
            out.append((keys, inner))
            continue
        start = f'<foreign xml:lang="grc">{part["at"]}'
        if inner.count(start) != 1:
            raise ValueError(f"[[parted]] {part['word']}: {inner.count(start)} places in {keys[0]}")
        if part["word"].upper() in taken:
            raise ValueError(f"[[parted]] {part['word']} has an entry already")
        before, after = inner.split(start)
        rest, after = after.split("</foreign>", 1)
        inside = before.count("<sense") > before.count("</sense>")
        word = f'<orth>{esc(part["word"])}</orth>{re.fullmatch(r"-\w+(\W*)", part["at"])[1]}{rest}'
        out.append((keys, before.rstrip() + ("</sense>" if inside else "")))
        out.append(([part["word"]], word + (f' <sense n="A" level="1">{after}' if inside else after)))
        stats["words parted from another entry"] += 1
        stats["entries"] += 1
        stats["senses"] += inside
    if wanted:
        raise ValueError(f"[[parted]]: no entry {sorted(wanted)}")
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


def quirks_md(config, joined):
    """FIXES.md's lists of what the build puts right, every instance."""
    def listed(title, note, items):
        return f"### {title} ({len(items)})\n\n{note}\n\n" + "\n".join(f"- {i}" for i in items) + "\n"
    return "\n".join([
        listed("Headwords corrected", "`[headword]` in `module.toml`; as the source has it, then as corrected.",
               [f"{a} → {b}" for a, b in config.get("headword", {}).items()]),
        listed("Split entries joined", "`split` in `module.toml`; the spelling the source gives an entry of its own, then the one that has the text.", joined),
        listed("Words parted from another entry", "`[[parted]]` in `module.toml`; the word, and the entry it was run on in.",
               [f"{p['word']}, from {p['entry']}" for p in config.get("parted", [])]),
        listed("Names written beside their word", "`[names]` in `module.toml`; an addition, not an error of the source.",
               [f"{a} ({b})" for a, b in config.get("names", {}).items()]),
        listed("Second headwords", "`[also]` in `module.toml`; additions too: the New Testament lemma, then the entry it leads to.",
               [f"{a} → {b}" for a, b in config.get("also", {}).items()]),
    ])


def merge(module_dir, config):
    names = sorted(config["source_paths"], key=lambda n: int(re.search(r"(\d+)\.xml$", n)[1]))
    paths = [config["source_paths"][n] for n in names]
    m = Merge(config)
    m.assign_keys([el.get("key") for el in source_entries(paths)])
    entries = [m.entry(el) for el in source_entries(paths)]
    if m.names:
        raise ValueError(f"[names]: no entry {sorted(m.names)}")
    entries, joined = join_split(config, entries, m.stats)
    entries = part_words(config, entries, m.stats)
    second_headwords(config, entries, m.stats)
    # Capitals, as the driver stores keys, so that a link's target is
    # spelled like the key it names.
    entries = [([k.upper() for k in keys], inner) for keys, inner in entries]
    entries.sort(key=lambda e: (bare(e[0][0]), e[0][0]))
    return entries, {**m.stats, "quirks_md": quirks_md(config, joined)}
