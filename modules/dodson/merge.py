"""Dodson: merge the pinned sources into the module's TEI entries.

- dodson.xml (biblicalhumanities): Greek headword, brief and full definition.
- dodson.csv (biblicalhumanities): Goodrick-Kohlenberger number(s).
- crosswire-Dodson.zip (CrossWire Dodson 1.0): part of speech, and its
  headword, used to choose between the xml's two entries for one number.

See MODULE.md for the rules and what each source contributes.
"""

import csv
import html
import io
import re
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from swordtools.zld import read_zld

NS = "{http://www.crosswire.org/2008/TEIOSIS/namespace}"


def _clean(text):
    return " ".join((text or "").split())


def _esc(text):
    return html.escape(text, quote=False)


def _same_meaning(brief, full):
    norm = lambda s: re.sub(r"[\s.;,:]+$", "", s.strip()).casefold()
    return norm(brief) == norm(full)


def read_xml(path):
    """Strong's number -> list of (headword, brief, full), in file order."""
    out = {}
    for e in ET.parse(path).getroot().iter(NS + "entry"):
        strong = e.get("n").split("|")[1].strip()
        defs = {d.get("role"): _clean("".join(d.itertext())) for d in e.findall(NS + "def")}
        out.setdefault(strong, []).append((_clean(e.findtext(NS + "orth")), defs["brief"], defs["full"]))
    return out


def read_csv(path):
    """Strong's number -> G-K numbers."""
    rows = list(csv.reader(io.StringIO(Path(path).read_text("utf-8")), delimiter="\t"))[1:]
    return {r[0]: [g.strip() for g in r[1].split(",") if g.strip()] for r in rows}


def read_crosswire(path):
    """Strong's number -> (headword, part-of-speech label)."""
    z = zipfile.ZipFile(path)
    prefix = "modules/lexdict/zld/dodson/dodson."
    files = {ext: z.read(prefix + ext) for ext in ("idx", "dat", "zdx", "zdt")}
    out = {}
    for key, text in read_zld(files):
        head = re.search(r"<foreign[^>]*>(.*?)</foreign>", text).group(1)
        pos = re.search(r"<lb/>(.*?)<lb/>", text).group(1)
        out[key[1:]] = (html.unescape(head), html.unescape(pos))
    return out


GENDERED = re.compile(r"^(masculine|feminine|neuter) noun$")


def spell_pos(label, table):
    parts = [p.strip() for p in label.split("&")]
    missing = [p for p in parts if p not in table]
    if missing:
        raise KeyError(f"part of speech {missing} not in module.toml [part_of_speech]")
    words = [table[p] for p in parts]
    if len(words) > 1 and all(GENDERED.match(w) for w in words):
        return " or ".join(w.split()[0] for w in words) + " noun"
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " or " + words[-1]


def merge(module_dir, config):
    src = Path(module_dir) / "sources"
    xml = read_xml(src / "dodson.xml")
    gk = read_csv(src / "dodson.csv")
    cw = read_crosswire(src / "crosswire-Dodson.zip")
    if set(xml) != set(gk) or set(gk) != set(cw):
        raise ValueError("the sources don't cover the same Strong's numbers")

    stats = {"doubled": [], "headword_differs": [], "shared_gk": [], "full_definition_left_out": 0}
    # A G-K number shared by several Strong's numbers leads to the one
    # module.toml's [gk_owner] names: its dictionary word.
    sharers = {}
    for strong in sorted(gk):
        for g in gk[strong]:
            sharers.setdefault(g, []).append(strong)
    table = config.get("gk_owner", {})
    shared = {g: ss for g, ss in sharers.items() if len(ss) > 1}
    if set(table) != set(shared):
        raise KeyError(f"[gk_owner] must list exactly the shared G-K numbers: missing {sorted(set(shared) - set(table))}, not shared {sorted(set(table) - set(shared))}")
    gk_owner = {g: ss[0] for g, ss in sharers.items()}
    for g, ss in sorted(shared.items()):
        if table[g] not in ss:
            raise ValueError(f"[gk_owner] GK{g} = {table[g]}, not one of its Strong's numbers {ss}")
        gk_owner[g] = table[g]
        stats["shared_gk"].append((g, table[g], [s for s in ss if s != table[g]]))

    entries = []
    for strong in sorted(xml):
        candidates = xml[strong]
        cw_head, cw_pos = cw[strong]
        nfc = lambda s: unicodedata.normalize("NFC", s)
        chosen = next((c for c in candidates if nfc(c[0]) == nfc(cw_head)), candidates[0])
        if len(candidates) > 1:
            stats["doubled"].append((strong, [c[0] for c in candidates], chosen[0]))
        head, brief, full = chosen
        if nfc(head) != nfc(cw_head):
            stats["headword_differs"].append((strong, head, cw_head))
        parts = [f"<orth>{_esc(head)}</orth>", f"<pos>{_esc(spell_pos(cw_pos, config['part_of_speech']))}</pos>", f"<gloss>{_esc(brief)}</gloss>"]
        if _same_meaning(brief, full):
            stats["full_definition_left_out"] += 1
        else:
            parts.append(f"<def>{_esc(full)}</def>")
        keys = ["G" + strong] + ["GK" + g for g in gk[strong] if gk_owner[g] == strong]
        entries.append((keys, "<lb/>".join(parts)))
    stats["entries"] = len(entries)
    stats["gk_keys"] = len(gk_owner)
    stats["shared_gk_numbers"] = len({g for g, _, _ in stats["shared_gk"]})
    stats["full_definition_kept"] = len(entries) - stats["full_definition_left_out"]
    return entries, stats
