"""Strong's Greek dictionary: the pinned source into the module's TEI entries.

strongsgreek.xml (Ulrik Petersen's XML edition 1.4): per number the
headword with its transliteration and pronunciation, then three fields --
derivation, definition, KJV renderings -- and sometimes a closing remark.

The fields are cut by a program in places: inside a bracket, or before the
derivation ends. They are put back where they belong here, by rule where the
brackets show it and by module.toml's [definition_starts] otherwise. See
MODULE.md. Anything the merge doesn't recognise stops the build.
"""

import html
import re
import unicodedata
from collections import Counter

FIELDS = ("strongs_derivation", "strongs_def", "kjv_def")
REF = re.compile(r'<strongsref language="(GREEK|HEBREW)" strongs="(\d+)"/>')
SEE = re.compile(r'<see language="(GREEK|HEBREW)" strongs="(\d+)"/>')
GREEK = re.compile(r'<greek BETA="[^"]*" unicode="([^"]*)" translit="([^"]*)"/>')
PRON = re.compile(r'<pronunciation strongs="([^"]*)"/>')
LATIN = re.compile(r"<latin>([^<]*)</latin>")
# In the text below an element is one character or more between these, so
# that a rule about punctuation never looks inside one.
OPEN, CLOSE = "\u27e6", "\u27e7"
MARK = re.compile(f"{OPEN}(\\w+) ([^{CLOSE}]*){CLOSE}")


def esc(s):
    return html.escape(s, quote=False)


def squash(s):
    return re.sub(r"\s+", " ", s)


# ------------------------------------------------------------------ reading


def read_entries(path):
    """number -> the entry's XML, its line breaks as spaces, its accented
    letters composed (the source has two spellings of ά and the like)."""
    text = unicodedata.normalize("NFC", path.read_text("utf-8"))
    found = re.findall(r'<entry strongs="(\d{5})">(.*?)</entry>', text, re.S)
    if len(found) != text.count("<entry "):
        raise ValueError("an entry of the source wasn't read")
    entries = {n: squash(body).strip() for n, body in found}
    if len(entries) != len(found):
        raise ValueError("a number has two entries")
    return entries


def apply_fixes(entries, config, stats):
    for fix in config["fixes"]:
        body = entries[fix["strong"]]
        if body.count(fix["was"]) != 1:
            raise ValueError(f"{fix['strong']}: the text to fix isn't there once: {fix['was']!r}")
        entries[fix["strong"]] = body.replace(fix["was"], fix["now"])
    for strong, words in config["misspellings"].items():
        for was, now in words.items():
            body, n = re.subn(rf"(?<!\w){re.escape(was)}(?!\w)", now, entries[strong])
            if n != 1:
                raise ValueError(f"{strong}: {was!r} isn't there once")
            entries[strong] = body
            stats["misspellings corrected"] += 1
    stats["corrections listed in fixes"] = len(config["fixes"])
    for strong, numbers in config["unmarked_numbers"].items():
        for number in numbers:
            language = "HEBREW" if number.startswith("0") else "GREEK"
            ref = f'<strongsref language="{language}" strongs="{number}"/>'
            body, n = re.subn(rf'(?<![\w"]){number}(?![\w"])', ref, entries[strong])
            if n != 1:
                raise ValueError(f"{strong}: the number {number} isn't there once")
            entries[strong] = body
            stats["numbers made links"] += 1


def to_marks(xml, strong):
    """Elements as marks, entities as characters."""
    out = REF.sub(lambda m: f"{OPEN}ref {m[1][0]}{int(m[2])}{CLOSE}", xml)
    out = GREEK.sub(lambda m: f"{OPEN}grc {m[1]}|{m[2]}{CLOSE}", out)
    out = PRON.sub(lambda m: f"{OPEN}pron {m[1]}{CLOSE}", out)
    out = LATIN.sub(lambda m: f"{OPEN}la {m[1]}{CLOSE}", out)
    if "<" in out or ">" in out:
        raise ValueError(f"{strong}: an element not known here: {out}")
    return html.unescape(out).strip()


def split_entry(body, strong):
    """(head, derivation, definition, kjv, tail), as marks."""
    body = re.sub(r"<strongs>\d+</strongs>", "", body, count=1)
    body = SEE.sub("", body)
    found, first, last = {}, len(body), None
    for name in FIELDS:
        parts = re.findall(rf"<{name}>(.*?)</{name}>", body)
        if len(parts) > 1:
            raise ValueError(f"{strong}: two {name}")
        if parts:
            first = min(first, body.index(f"<{name}>"))
            last = max(last or 0, body.index(f"</{name}>") + len(name) + 3)
        found[name] = to_marks(parts[0], strong) if parts else ""
    if last is None:
        raise ValueError(f"{strong}: no fields")
    between = re.sub(r"<(strongs_derivation|strongs_def|kjv_def)>.*?</\1>", "", body[first:last])
    if between.strip():
        raise ValueError(f"{strong}: text between the fields: {between}")
    return [to_marks(body[:first], strong), *(found[n] for n in FIELDS), to_marks(body[last:], strong)]


# ----------------------------------------------------------------- the text


def depth(text):
    return text.count("(") - text.count(")")


def close_brackets(derivation, definition, strong):
    """Moves the rest of a bracket the derivation was cut in back to it."""
    d = depth(derivation)
    for i, c in enumerate(definition):
        d += (c == "(") - (c == ")")
        if d == 0:
            rest = definition[i + 1:]
            if not rest.startswith("; "):
                raise ValueError(f"{strong}: cut inside a bracket, with no ';' after it: name where the definition starts in [definition_starts]")
            return f"{derivation} {definition[:i + 1]};", rest[2:]
    raise ValueError(f"{strong}: a bracket of the derivation is never closed")


SPACING = [
    (re.compile(r"(?<=[\w(])- (?=[a-z)])|(?<=\()- (?=[a-z])|(?<= )- (?=[a-z])"), "-"),
    (re.compile(r"\( "), "("),
    (re.compile(r" (?=[,;.?)](?:\s|$|[,)]))"), ""),
]


def tidy(text, stats):
    for rx, now in SPACING:
        text, n = rx.subn(now, text)
        stats["spaces taken out"] += n
    text, n = re.subn(r"\bi\.e(?![.\w])", "i.e.", text)
    stats["full stops added after i.e"] += n
    return text


REFERENCE = {"Acts 7:16": "Acts.7.16", "1 Cor. 13:2": "1Cor.13.2"}


def render(text, strong, numbers, stats, greek='<foreign xml:lang="grc">{}</foreign>'):
    """Marks as TEI, a Greek word in the element given."""
    def verse(m):
        stats["Bible references"] += 1
        return f"{OPEN}bible {REFERENCE[m[0]]} {m[0]}{CLOSE}"
    text = re.sub("|".join(map(re.escape, REFERENCE)), verse, text)
    plain = MARK.sub("", text)
    for number in re.findall(r"\d+", plain):
        if number not in numbers.get(strong, []):
            raise ValueError(f"{strong}: the number {number} is no link; if it shall be, add it to [unmarked_numbers], else to [plain_numbers]")

    def element(m):
        kind, value = m[1], m[2]
        if kind == "ref":
            module = "StrongsHebrew:" if value[0] == "H" else ""
            if module:
                stats["links to Hebrew numbers"] += 1
                return f'<ref target="{module}{value[1:].zfill(5)}">{value}</ref>'
            stats["links to Greek numbers"] += 1
            stats.setdefault("_targets", {}).setdefault(value[1:].zfill(5), strong)
            return f'<ref target="G{value[1:].zfill(4)}">{value}</ref>'
        if kind == "grc":
            word, translit = value.split("|")
            return f"{greek.format(esc(word))} <pron>{esc(translit)}</pron>"
        if kind == "pron":
            return f"(<pron>{esc(value)}</pron>)"
        if kind == "la":
            return f'<foreign xml:lang="la">{esc(value)}</foreign>'
        if kind == "bible":
            osis, shown = value.split(" ", 1)
            return f'<ref osisRef="{osis}">{shown}</ref>'
        raise ValueError(f"{strong}: mark {kind}")

    out, pos = [], 0
    for m in MARK.finditer(text):
        out += [esc(text[pos:m.start()]), element(m)]
        pos = m.end()
    return "".join(out + [esc(text[pos:])])


def headword(head, strong, numbers, stats):
    """The heading as TEI: the word's first spelling and any others, each
    with its transliteration and pronunciation, and the words between."""
    text = render(head.rstrip(" ;,"), strong, numbers, stats, greek="<orth>{}</orth>")
    if not text.startswith("<orth>"):
        raise ValueError(f"{strong}: no headword")
    if text.count("<orth>") > 1:
        stats["entries with several spellings"] += 1
    return f"<form>{text}</form>"


def quirks(config, joined, unused):
    """FIXES.md's list of what the build puts right, every instance."""
    short = lambda n: str(int(n))
    lines = [
        f"- **Numbers not used** ({len(unused)}): {short(unused[0])} and {short(unused[1])}-{short(unused[-1])}; no entry.",
        f"- **Fields cut inside a bracket, joined by the merge** ({len(joined)}): " + ", ".join(map(short, joined)) + ".",
        f"- **Definition started elsewhere** ({len(config['definition_starts'])}), at the words given in `[definition_starts]`: " + ", ".join(sorted(map(short, config["definition_starts"]), key=int)) + ".",
        "- **Misprints**: " + "; ".join(f"{short(n)} {was} → {now}" for n, words in config["misspellings"].items() for was, now in words.items()) + ".",
        "- **Numbers made links**: " + "; ".join(f"{short(n)} ({', '.join(v)})" for n, v in config["unmarked_numbers"].items()) + ".",
        "- **Other corrections** (`[[fixes]]`, with the text before and after): " + "; ".join(f"{short(f['strong'])} {f['why']}" for f in config["fixes"]) + ".",
    ]
    return "\n".join(lines)


def merge(module_dir, config):
    stats = Counter()
    entries = read_entries(config["source_paths"]["strongsgreek.xml"])
    unused = [n for n, body in entries.items() if re.search(r"\bNot Used\b", body)]
    for n in unused:
        if GREEK.search(entries[n]):
            raise ValueError(f"{n}: 'Not Used', but it has a word")
        del entries[n]
    stats["numbers not used"] = len(unused)
    apply_fixes(entries, config, stats)

    starts = dict(config["definition_starts"])
    numbers = config["plain_numbers"]
    out, joined = [], []
    for strong, body in sorted(entries.items()):
        head, derivation, definition, kjv, tail = split_entry(body, strong)
        if strong in starts:
            whole, start = f"{derivation} {definition}".strip(), to_marks(starts.pop(strong), strong)
            if whole.count(start) != 1:
                raise ValueError(f"{strong}: {start!r} isn't there once")
            at = whole.index(start)
            derivation, definition = whole[:at].strip(), whole[at:]
            stats["definitions started elsewhere (listed)"] += 1
        elif depth(derivation):
            derivation, definition = close_brackets(derivation, definition, strong)
            stats["brackets joined again"] += 1
            joined.append(strong)
        if kjv and not kjv.startswith((":--", "--")):
            raise ValueError(f"{strong}: KJV renderings begin {kjv[:10]!r}")
        kjv = kjv.lstrip(":").removeprefix("--").strip()
        if "--" in head + derivation + definition + kjv + tail:
            raise ValueError(f"{strong}: '--' left in the text")
        kjv, n = re.subn(r"(?<!\w)X(?!\w)", "×", kjv)
        stats["× for X"] += n
        head, derivation, definition, kjv, tail = (tidy(s, stats) for s in (head, derivation, definition, kjv, tail))
        derivation = derivation.rstrip(" ;,")
        definition = definition.rstrip(" :;,")
        if definition.endswith(".") and not definition.endswith("etc."):
            definition = definition[:-1]
        for name, s in (("heading", head), ("derivation", derivation), ("definition", definition), ("KJV", kjv), ("remark", tail)):
            level = 0
            for c in s:
                level += (c == "(") - (c == ")")
                if level < 0:
                    break
            if level:
                raise ValueError(f"{strong}: uneven brackets in the {name}: {s}")
        if not definition:
            raise ValueError(f"{strong}: no definition")

        parts = [headword(head, strong, numbers, stats), f"<def>{render(definition, strong, numbers, stats)}</def>"]
        if derivation:
            parts.append(f'<hi rend="italic">Derivation:</hi> <etym>{render(derivation, strong, numbers, stats)}</etym>')
        else:
            stats["without a derivation"] += 1
        if kjv:
            parts.append(f'<hi rend="italic">KJV:</hi> <cit type="translation">{render(kjv, strong, numbers, stats)}</cit>')
        else:
            stats["without KJV renderings"] += 1
        if tail:
            stats["with a closing remark"] += 1
            parts.append(render(tail, strong, numbers, stats))
        out.append((["G" + strong[1:]], "<lb/>".join(parts)))
    if starts:
        raise ValueError(f"[definition_starts] names numbers without an entry: {sorted(starts)}")
    missing = {t: s for t, s in stats.pop("_targets", {}).items() if t not in entries}
    if missing:
        raise ValueError(f"links to numbers without an entry (number: linked from): {missing}")
    stats = {"entries": len(out), **dict(sorted(stats.items()))}
    return out, {**stats, "quirks_md": quirks(config, joined, unused)}
