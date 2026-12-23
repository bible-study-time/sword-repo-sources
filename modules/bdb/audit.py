"""Audit of BDB's sources: errors in BibleAquifer's text and in OpenScriptures'
BDB data, found by comparing the two and checking both against Strong's
dictionary and the Hebrew Bible text.

    python3 -m modules.bdb.audit           rewrite the outputs
    python3 -m modules.bdb.audit --check   fail if a committed output is stale

Outputs, in modules/bdb/:

- AQUIFER_ERRORS.md and OPENSCRIPTURES_ERRORS.md: the findings, written to
  be reported upstream;
- fixes.toml: the corrections the build applies for the findings it can
  fix (module.toml's [[fix]] holds the hand-written ones).

Inputs: the module's [[sources]] and module.toml's [[audit_sources]], fetched
and sha256-checked like any source. The "also in Cuénod" columns come from
running James Cuénod's converter (its pinned main.py) on Sefaria's
digitization; they say whether an error predates BibleAquifer.

The method is described in AQUIFER_ERRORS.md ("How they were found"). Takes
about five minutes and 300 MB.
"""

import argparse
import collections
import difflib
import hashlib
import html as htmllib
import json
import re
import shutil
import subprocess
import sys
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path

from modules.bdb.merge import PAREN_RUN, read_aquifer, skeleton, split_units
from swordtools.sources import CACHE, source_path

MODULE_DIR = Path(__file__).resolve().parent
NS = "{http://openscriptures.github.com/morphhb/namespace}"
OSIS = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
FINALS = str.maketrans("ךםןףץ", "כמנפצ")

AQUIFER_VERSIONS = ("- BDBHebrewLexicon at `09fbdf34f82c2e020f772cb578a2bcc0383f5a32` (2026-09-18)",
                    "- BDBAramaicLexicon at `7ccfaf4e5cd62763d5481e58d6a2dcfea8527c99` (2026-09-18)")
OSHB_VERSION = "- HebrewLexicon at `21c9add13bc727d3a951361778e97e3ff7afd1ce` (2019-09-02)"
CUENOD_VERSION = "jcuenod/BDB at `96a250094944cc439a8f7f7c56812eed90370fd8`"
MORPHHB_VERSION = "morphhb at `3d15126fb1ef74867fc1434be1942e837932691f`"

BOOKS = ("Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov "
         "Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal").split()

LONGEST_RANGE = 5  # as merge.py: longer ranges in Aquifer are misread pairs

# Corrections the audit can't derive: Aquifer's Strong's values that aren't
# a list of numbers, and ranges longer than LONGEST_RANGE. A value missing
# here stops the audit.
UNREADABLE = {
    "150,187l": ("150,1871", "letter l for the digit 1"),
    "3964,410l": ("3964,4101", "letter l for the digit 1"),
    "5202,534l,5201": ("5202,5341,5201", "letter l for the digit 1"),
    "1835+,3120": ("1835,3120", "stray +"),
    "3588,3588+,518": ("3588,518", "repeated number with a stray +"),
    "3588+5921+3651": ("3588,5921,3651", "+ for the list separator"),
    "3068,3097, etc": ("3068,3097", "free text"),
    "4106–04": ("4103,4104", "backwards range; the entry names מְהוּמָה (4103) and מְהוּמָן (4104)"),
}
MISREAD_RANGES = {  # value: (correct, problem in the error list, why in fixes.toml)
    "4889,4882–93": ("4889,4892–93", "4882 (מְשׁוּסָה) for 4892 (מַשְׁחֵת): a range of twelve",
                     "4882 (מְשׁוּסָה) for 4892 (מַשְׁחֵת), making 4882–93 a range of twelve"),
    "6984–7029": ("6984,7029", "two numbers (קוּשָׁיָהוּ, and קִישִׁי which the entry equates) joined by a dash: a range of 46",
                  "a dash between two numbers read as a range (6984 קוּשָׁיָהוּ and 7029 קִישִׁי, which the entry equates)"),
    "7418,7437,7434,7418,1192–7418": (
        "7418,7437,7434,1192",
        "1192 בַּעֲלַת בְּאֵר and 7418 רָמוֹת (Jos 19:8) joined by a dash: a range of 6,227; 7418 also repeated",
        "a dash between two numbers read as a range (1192 בַּעֲלַת בְּאֵר and 7418 רָמוֹת, Jos 19:8, became 1192 to 7418); 7418 repeated"),
    "7851–63": ("7851,63", "two numbers (שִׁטִּים and אָבֵל הַשִּׁטִּים) joined by a dash: a range of 13",
                "a dash between two numbers read as a range (7851 שִׁטִּים and 63 אָבֵל הַשִּׁטִּים, both in the entry)"),
    "8751–76": ("8575–76", "8751 for 8575, the transposition this article has throughout: a range of 26",
                "8751 for 8575 (תַּנְחוּם, 8576 תַּנְחֻמֶת), the transposition this article has throughout"),
}
# Headword corrections the generic rule (OpenScriptures' consonants in
# Aquifer's pointing) can't express: (find, replace, why) per sub-entry.
HEADWORD_FIXES = {
    "BDB09354.1": ("† <b>adj. great</b>", '† <span class="hebrew">שַׂגִּיא</span> <b>adj. great</b>',
                   "headword missing (Strong’s 7689 שַׂגִּיא)"),
    "BDB11017.3": ("† <b>n.m.</b>", '† <span class="hebrew">יוֹם</span> <b>n.m.</b>',
                   "headword missing (Strong’s 3118 יוֹם)"),
    "BDB04618.1": ('<span class="hebrew">\u05e4\u05e8</span>:<span class="hebrew">\u05db\u05bc\u05b9\u05ab</span>',
                   '<span class="hebrew">\u05db\u05bc\u05b9\u05ab\u05e4\u05b6\u05e8</span>',
                   "headword letters (OpenScriptures כֹּ֫פֶר; Strong's 3724), split in visual order around a stray colon"),
    "BDB07226.0": ('[<span class="hebrew">עֵה</span>]', '[<span class="hebrew">עֵת</span>]',
                   "headword letters (OpenScriptures [עֵת] קָצִין; Strong's 6278)"),
}
OSHB_CORRECT = {"s.bz.aa": "קמשׂ"}  # Aquifer's own spelling lacks the sin dot

# Foreign-script spans: the letters each class should have, and the language labels
SCRIPT = {"arabic": r"[؀-ۿ]", "syriac": r"[܀-ݏ]", "ethiopic": r"[ሀ-᎟]",
          "greek": r"[Ͱ-Ͽἀ-῿]", "samaritan": r"[ࠀ-࠿]"}
LABEL = {"Ar.": "arabic", "Syr.": "syriac", "Eth.": "ethiopic"}
SPAN_RE = re.compile(r'<span class="(arabic|syriac|ethiopic|greek|samaritan|persian)">([^<]*)</span>')
LABEL_RE = re.compile(r'<abbr[^>]*>(Ar\.|Syr\.|Eth\.)</abbr>((?:\s|<[^>]+>)*)$')


# ------------------------------------------------------------ text helpers

def text(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


def pointed(s):
    """Letters and vowels, without accents, meteg or punctuation."""
    s = re.sub(r"[֑-ֽ֯־׀׃]", "", (s or "").replace("ֺ", "ֹ"))
    return re.sub(r"[^ְ-ׇּׁׂא-ת]", "", s).translate(FINALS)


def loose(s):
    return re.sub("[וי]", "", s)


def bare(s):
    """Consonants without optional (parenthesised) letters."""
    return skeleton(re.sub(r"\([^)]*\)", "", s or ""))


def edits(a, b):
    """Levenshtein distance."""
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


DASH = re.compile(r"^(\d+)\s*[–-]\s*(\d+)$")


def ranges(raw):
    """[(first, last)] of each range in a Strong's value."""
    out = []
    for piece in re.split(r"\s*,\s*", raw.strip()):
        m = DASH.match(piece)
        if m:
            a, b = m.groups()
            out.append((int(a), int(a[: len(a) - len(b)] + b)))
    return out


def expand(raw):
    """'251,256–57' -> {'251','256','257'}; None when unreadable."""
    out = set()
    for piece in re.split(r"\s*,\s*", raw.strip()):
        m = DASH.match(piece)
        if piece.isdigit():
            out.add(str(int(piece)))
        elif m:
            a, b = m.groups()
            b = a[: len(a) - len(b)] + b
            if int(b) < int(a):
                return None
            out |= {str(n) for n in range(int(a), int(b) + 1)}
        else:
            return None
    return out


def misread(raw):
    return any(b - a + 1 > LONGEST_RANGE for a, b in ranges(raw))


def numbers(u):
    """A sub-entry's Strong's numbers, with a misread range corrected."""
    raw = ", ".join(u["strongs"])
    if raw in MISREAD_RANGES:
        raw = MISREAD_RANGES[raw][0]
    return expand(raw)


FINAL_FORMS = dict(zip("כמנפצ", "ךםןףץ"))


def final(w):
    return re.sub(r"([כמנפצ])([֑-ׇ]*)$", lambda m: FINAL_FORMS[m.group(1)] + m.group(2), w)


CONS = re.compile(r"[א-ת]")


def aquifer_spelling(s):
    """OpenScriptures' holam male (וֹ) as Aquifer writes it (וֺ)."""
    return s.replace("\u05d5\u05b9", "\u05d5\u05ba")


def oshb_spelling(s):
    return s.replace("\u05d5\u05ba", "\u05d5\u05b9")


VOWEL = "[\u05b0-\u05bb\u05c7]"
GARBLED = re.compile(f"{VOWEL}[\u05bc\u05c1\u05c2]*{VOWEL}")  # two vowels on one letter
CLUSTER = re.compile(r"([א-ת])([\u0591-\u05c7]*)")


def corrected(aq, oshb):
    """Aquifer's pointed form with its consonants replaced by OpenScriptures'.
    Aquifer's pointing is kept, as far as it fits the new letter: a final
    kaf's sheva goes with the kaf, and the holam of holam male (וֺ) becomes
    an ordinary holam on another letter. Where the consonants don't line up,
    or Aquifer's pointing is garbled, OpenScriptures' whole form is used."""
    form = re.sub(r"\([^)]*\)", "", oshb)
    target = CONS.findall(form)
    if len(CONS.findall(aq)) != len(target) or GARBLED.search(aq):
        return aquifer_spelling(form)
    it = iter(target)

    def letter(m):
        old, marks = m.group(1), m.group(2)
        new = next(it)
        if old == "ך" and new != "ך":
            marks = marks.replace("\u05b0", "", 1)
        if new != "ו":
            marks = marks.replace("\u05ba", "\u05b9")
        return new + marks
    return CLUSTER.sub(letter, aq)


# ------------------------------------------------------------------ inputs

def input_paths():
    """{file name: verified local path} for the module's and the audit's sources."""
    config = tomllib.loads((MODULE_DIR / "module.toml").read_text("utf-8"))
    return {s["file"]: source_path(MODULE_DIR, s) for s in config["sources"] + config["audit_sources"]}


def cuenod_html(paths):
    """Cuénod's converted BDB: his main.py run on his pinned inputs, laid out
    as in his repository. Cached next to the fetched sources."""
    work = CACHE / "bdb" / "cuenod-run"
    out, stamp = work / "output" / "bdb.html", work / "inputs.sha256"
    inputs = hashlib.sha256(b"".join(paths[n].read_bytes() for n in sorted(paths) if n.startswith("cuenod-"))).hexdigest()
    if not out.exists() or not stamp.exists() or stamp.read_text() != inputs:
        layout = {"main.py": "cuenod-main.py", "data/raw.html": "cuenod-raw.html",
                  "data/bhwebb-unicode-map.tsv": "cuenod-bhwebb-unicode-map.tsv"}
        layout |= {f"fixtures/{n[len('cuenod-'):]}": n for n in paths if n.startswith("cuenod-") and n.endswith(".json")}
        for rel, name in layout.items():
            (work / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(paths[name], work / rel)
        subprocess.run([sys.executable, "main.py"], cwd=work, check=True)
        stamp.write_text(inputs)
    return out.read_text("utf-8")


def read_units(paths):
    """Aquifer's sub-entries, numbered as the error list numbers them: the
    article's opening paragraph is 0 and its n-th <blockquote> is n."""
    units = []
    for name in sorted(paths, key=lambda n: (not n.startswith("aquifer-hebrew-"), n)):
        if not name.startswith("aquifer-"):
            continue
        lang = "heb" if name.startswith("aquifer-hebrew-") else "arc"
        for art in json.loads(paths[name].read_text("utf-8")):
            if not re.fullmatch(r"BDB\d+", art["content_id"]):
                continue
            c = re.sub(r"<style>.*?</style>", "", art["content"], flags=re.S)
            for i, u in enumerate(re.split(r"<blockquote>", c)):
                if not text(u):
                    continue
                hw = re.search(r'<span class="hebrew">([^<]*)</span>', u)
                body = text(re.sub(r"<abbr>\[Str.*?</abbr>", "", u))
                num = re.match(r"^(?:†\s*)?\[?((?:I|II|III|IV|V|VI)+)\.", body)
                units.append(dict(article=art["content_id"], title=art["title"], i=i, lang=lang,
                                  strongs=re.findall(r'class="strongs-number">([^<]*)<', u),
                                  file=name.rsplit("-", 1)[1].split(".")[0],
                                  hwp=hw.group(1) if hw else "", hw=skeleton(hw.group(1)) if hw else "",
                                  refs=re.findall(r'data-start-ref="(\d{8})"', u),
                                  mod=num.group(1) if num else None, body=body[:90], html=u))
    units.sort(key=lambda u: (u["lang"] != "heb", int(u["article"][3:]), u["i"]))
    return units


class Oshb:
    """OpenScriptures' BDB entries, their Strong's numbers, and Strong's dictionary."""

    def __init__(self, paths):
        root = ET.parse(paths["openscriptures-BrownDriverBriggs.xml"]).getroot()
        self.entries = {}   # id -> dict(id, lang, hw, mod)
        self.xml = {}       # id -> <entry>
        self.section = {}   # id -> the letter of the section it's filed under
        for part in root.iter(NS + "part"):
            for e in part.iter(NS + "entry"):
                w = e.find(NS + "w")
                self.entries[e.get("id")] = dict(id=e.get("id"), lang=part.get(XML_LANG),
                                                 hw=skeleton(w.text if w is not None else ""), mod=e.get("mod"))
                self.xml[e.get("id")] = e
                self.section[e.get("id")] = skeleton(part.get("title"))[:1]
        self.strongs = collections.defaultdict(set)
        for x in ET.parse(paths["openscriptures-LexicalIndex.xml"]).getroot().iter(NS + "xref"):
            if x.get("bdb") and x.get("strong"):
                self.strongs[x.get("bdb")].add(x.get("strong"))
        self.strong = {}    # number -> (consonants, language, pointed, as written)
        for e in ET.parse(paths["openscriptures-HebrewStrong.xml"]).getroot().iter(NS + "entry"):
            w = e.find(NS + "w")
            if w is not None and w.text:
                self.strong[e.get("id")[1:]] = (skeleton(w.text), w.get(XML_LANG), pointed(w.text), w.text.strip())

    def headword(self, oid):
        w = self.xml[oid].find(NS + "w")
        return w.text if w is not None else ""


class Bible:
    """The OpenScriptures Hebrew Bible: Strong's numbers tagged in each verse
    (BBCCCVVV), and every consonantal word form with and without prefixes."""

    def __init__(self, paths):
        self.lemmas = collections.defaultdict(set)
        self.forms = set()
        for bi, b in enumerate(BOOKS, 1):
            for v in ET.parse(paths[f"morphhb-{b}.xml"]).getroot().iter(OSIS + "verse"):
                _, c, vs = v.get("osisID").split(".")
                key = f"{bi:02d}{int(c):03d}{int(vs):03d}"
                for w in v.iter(OSIS + "w"):
                    self.lemmas[key] |= {str(int(n)) for n in re.findall(r"\d+", w.get("lemma", ""))}
                    parts = (w.text or "").split("/")
                    for k in range(len(parts)):
                        self.forms.add(skeleton("".join(parts[k:])))


# ----------------------------------------------------------------- pairing

def pair(units, oshb):
    """[(unit, OpenScriptures entry)]: an exact alignment by headword
    consonants in print order, then inside each gap the best pairing of
    near-identical headwords or shared Strong's numbers."""

    def similarity(u, o):
        a, b = u["hw"], o["hw"]
        s = 0.0
        if a and b:
            if loose(a) == loose(b):
                s = 2.0
            elif difflib.SequenceMatcher(None, a, b).ratio() >= 0.6:
                s = 1.5
        ua = numbers(u) if u["strongs"] else set()
        if ua and ua & oshb.strongs.get(o["id"], set()):
            s += 2.0
        return s

    def gap(A, O):
        n, m = len(A), len(O)
        best = [[0.0] * (m + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                s = similarity(A[i], O[j])
                best[i][j] = max(best[i + 1][j], best[i][j + 1], (s + best[i + 1][j + 1]) if s > 0 else 0.0)
        i = j = 0
        while i < n and j < m:
            s = similarity(A[i], O[j])
            if s > 0 and best[i][j] == s + best[i + 1][j + 1]:
                yield A[i], O[j]
                i, j = i + 1, j + 1
            elif best[i][j] == best[i + 1][j]:
                i += 1
            else:
                j += 1

    pairs = []
    for lang in ("heb", "arc"):
        A = [u for u in units if u["lang"] == lang]
        O = [o for o in oshb.entries.values() if o["lang"] == lang]
        sm = difflib.SequenceMatcher(None, [u["hw"] for u in A], [o["hw"] for o in O], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                pairs += [(A[i1 + k], O[j1 + k]) for k in range(i2 - i1)]
            elif i2 > i1 and j2 > j1:
                pairs += list(gap(A[i1:i2], O[j1:j2]))
    return pairs


# ---------------------------------------------------------------- findings

def visual_runs(html):
    """Hebrew split into spans around a parenthesis, stored in visual order
    (merge.py's paren runs): [(start, stored, logical, the run's HTML)]."""
    out = []
    for m in PAREN_RUN.finditer(html):
        before, inner, after = m.group(1), m.group(2), m.group(3)
        if before is not None or after is not None:
            out.append((m.start(), f"{before or ''}({inner}){after or ''}", f"{after or ''}({inner}){before or ''}", m.group(0)))
    return out


def visual_run(html):
    """The visual-order run that is the sub-entry's headword (its first Hebrew): (stored, logical), or None."""
    first = html.find('<span class="hebrew">')
    runs = visual_runs(html)
    if runs and first >= 0 and runs[0][0] <= first:
        return runs[0][1:3]
    return None


def where(u):
    return dict(repo="BDBHebrewLexicon" if u["lang"] == "heb" else "BDBAramaicLexicon",
                file=f"{'Hebrew' if u['lang'] == 'heb' else 'Aramaic'} {u['file']}",
                article=u["article"], sub=u["i"], headword=u["hwp"], text=u["body"][:80])


def find(paths, units, pairs, oshb, bible, cuenod):
    """The findings, as dicts with a `kind`."""
    cuenod_entries = [line for line in cuenod.splitlines() if "<entry>" in line]
    paired = {id(u): o for u, o in pairs}

    def in_cuenod(hw, value):
        """Does Cuénod's text have the same headword with the same Strong's value?"""
        return any(f'class="strongs-number">{value}<' in line and hw in skeleton(line[:400])
                   for line in cuenod_entries if value in line)

    def fits(n, hws):
        s = oshb.strong.get(n)
        return bool(s) and any(loose(s[0]) == loose(h) for h in hws if h)

    def lang_of(n):
        return "arc" if oshb.strong[n][1] == "arc" else "heb"

    def judge(nums, u):
        """Evidence for a set of Strong's numbers being right for sub-entry u."""
        return dict(
            verses=sum(1 for r in u["refs"] if bible.lemmas.get(r, set()) & nums),
            consonants=any(fits(n, [u["hw"]]) for n in nums),
            vowels=any(n in oshb.strong and oshb.strong[n][2] == pointed(u["hwp"]) for n in nums),
            language=all(n in oshb.strong and lang_of(n) == u["lang"] for n in nums))

    def confident(win, lose):
        """win's numbers are clearly right and lose's wrong: the cited verses tag win's and never
        lose's (or ten times as often), or lose's Strong's headword doesn't fit and win's does."""
        verse = win["verses"] > 0 and lose["verses"] == 0 and (win["consonants"] or win["vowels"] or not lose["language"])
        ratio = win["verses"] >= 10 * max(1, lose["verses"]) and (win["consonants"] or win["vowels"])
        typo = (lose["verses"] == 0 and not lose["consonants"] and win["consonants"] and win["language"]
                and (win["vowels"] or win["verses"] > 0))
        return verse or ratio or typo

    def same_word(u, o):
        """The pair is surely the same BDB entry: same pointed headword and no conflicting numeral."""
        xo = oshb.xml[o["id"]].find(NS + "w")
        return (xo is not None and pointed(u["hwp"]) == pointed(xo.text)
                and (u["mod"] is None or o["mod"] is None or u["mod"] == o["mod"]))

    findings = []

    # Strong's numbers
    for u in units:
        if not u["strongs"]:
            continue
        raw = ", ".join(u["strongs"])
        o = paired.get(id(u))
        nums = expand(raw)
        base = dict(where(u), aquifer=raw, in_cuenod=in_cuenod(u["hw"], u["strongs"][0]))
        if nums is None:
            fixed = re.sub(r"(?<=\d)l", "1", raw)
            findings.append(dict(base, kind="unparseable Strong's value",
                                 oshb=sorted(oshb.strongs.get(o["id"], [])) if o else [],
                                 note="letter l for digit 1" if fixed != raw and expand(fixed) is not None else ""))
            continue
        if misread(raw):
            findings.append(dict(base, kind="misread Strong's range"))
            continue
        if not o:
            continue
        b = oshb.strongs.get(o["id"], set())
        if not b or nums & b:
            continue
        if not all(n.isdigit() for n in b):
            continue  # OSHB's letter codes for prefixes (e.g. "i"), not Strong's numbers
        ea, eb = judge(nums, u), judge(b, u)
        verdict = "Aquifer wrong" if confident(eb, ea) else "OSHB wrong" if confident(ea, eb) else "needs review"
        if verdict != "Aquifer wrong" and not same_word(u, o):
            continue  # the pairing may be off by an entry, so OSHB's number is no evidence here
        findings.append(dict(base, kind="Strong's number", oshb=sorted(b), oshb_entry=o["id"], verdict=verdict,
                             evidence_aquifer=ea, evidence_oshb=eb,
                             strongs_headwords={n: oshb.strong[n][3] if n in oshb.strong else "?"
                                                for n in sorted(nums | b)}))

    # Headwords: consonants that differ between the paired entries (ignoring ו/י spelling
    # variants and parenthesised optional letters), judged by Strong's spelling of either
    # side's number, the dictionary section (letter) OSHB files the entry under, the Bible
    # text, and Aquifer's own article title
    for u, o in pairs:
        oh = oshb.headword(o["id"])
        ua, ob = bare(u["hwp"]), bare(oh)
        if not ob or (ua and loose(ua) == loose(ob)):
            continue
        base = dict(where(u), kind="headword", oshb_entry=o["id"], oshb_headword=oh, aquifer_title=u["title"],
                    in_cuenod=any(u["hwp"] in line for line in cuenod_entries
                                  if (u["hw"] or ob)[:2] in skeleton(line[:300])))
        head = u["body"][:60]
        if re.match(r"^[†‡\s\[\]()0-9.]*(?:adj|n|vb|adv|prep|conj|pron)\b", head):
            findings.append(dict(base, verdict="Aquifer wrong", problem="headword missing"))
            continue
        run = visual_run(u["html"])
        if run and loose(bare(run[1])) == loose(ob):
            findings.append(dict(base, verdict="Aquifer wrong", problem="stored in visual order",
                                 stored=run[0], logical=run[1]))
            continue
        if not ua:
            continue
        # Strong's dictionary spells Aramaic words its own way: final א where
        # BDB, following the Bible text, has ה (אִגְּרָה Ezr 4:8). OpenScriptures'
        # headword in Strong's spelling, not found in the Bible text, isn't
        # evidence of a typo. Other final א/ה/י differences (מִשְׁתֵּי), and
        # Aquifer's form being OSHB's with the article (הַיּוֺנָה Jer 46:16), go
        # to review when Aquifer's form is in the Bible text.
        last = ua[:-1] == ob[:-1] and {ua[-1], ob[-1]} <= set("אהי")
        if last and {ua[-1], ob[-1]} == {"ה", "א"} and ob not in bible.forms:
            findings.append(dict(base, verdict="not an error", problem="spelling of Strong's dictionary",
                                 evidence=["Bible text lacks OpenScriptures'"]))
            continue
        if (last or ua == "ה" + ob) and ua in bible.forms:
            findings.append(dict(base, verdict="needs review", problem="letters differ",
                                 evidence=["Bible text has Aquifer's"]))
            continue
        nums = (numbers(u) or set()) | oshb.strongs.get(o["id"], set())
        section = oshb.section.get(o["id"])
        levels = [("Strong's", [(f"Strong's {n}", oshb.strong[n][0]) for n in sorted(nums) if n in oshb.strong]),
                  ("section", [(f"section {section}", None)] if section and ua[0] != ob[0] else []),
                  ("Bible text", [("Bible text", None)]),
                  ("title", [("Aquifer title", skeleton(re.sub(r"^[IV]+\s+", "", u["title"])))] if u["i"] == 0 else [])]
        verdict, evidence = "needs review", []
        for name, ws in levels:
            if name == "section":
                fa = [k for k, v in ws if ua[0] == section]
                fo = [k for k, v in ws if ob[0] == section]
            elif name == "Bible text":
                fa = ["Bible text"] if ua in bible.forms else []
                fo = ["Bible text"] if ob in bible.forms else []
            else:
                fa = [k for k, v in ws if loose(v) == loose(ua)]
                fo = [k for k, v in ws if loose(v) == loose(ob)]
            evidence += [f"{k} has Aquifer's" for k in fa] + [f"{k} has OpenScriptures'" for k in fo]
            if fa and fo:
                break  # each side has its own support: a difference of convention, not a typo
            if fa or fo:
                if fo and edits(ua, ob) <= 2:
                    verdict = "Aquifer wrong"
                elif fa and len(ua) == len(ob) and edits(ua, ob) <= 2:
                    verdict = "OSHB wrong"
                break
        findings.append(dict(base, verdict=verdict, problem="letters differ", evidence=evidence))

    # Foreign-script spans: a span right after a language label must be in that label's script
    for name in sorted(paths, key=lambda n: (not n.startswith("aquifer-hebrew-"), n)):
        if not name.startswith("aquifer-"):
            continue
        repo = "BDBHebrewLexicon" if name.startswith("aquifer-hebrew-") else "BDBAramaicLexicon"
        label = f"{'Hebrew' if repo == 'BDBHebrewLexicon' else 'Aramaic'} {name.rsplit('-', 1)[1].split('.')[0]}"
        for art in json.loads(paths[name].read_text("utf-8")):
            c = re.sub(r"<style>.*?</style>", "", art["content"], flags=re.S)
            for m in SPAN_RE.finditer(c):
                cls, s = m.groups()
                letters = [k for k, rx in SCRIPT.items() if re.search(rx, s)]
                base = dict(repo=repo, file=label, article=art["content_id"], span_class=cls, span=s, letters=letters,
                            context=htmllib.unescape(re.sub(r"<[^>]+>", "", re.sub(r"^[^<]*>", "", c[max(0, m.start() - 200):m.start()])))[-50:].strip())
                if letters and cls in SCRIPT and cls not in letters:
                    findings.append(dict(base, kind="letters differ from span class"))
                    continue
                lab = LABEL_RE.search(c[max(0, m.start() - 120):m.start()])
                if lab and LABEL[lab.group(1)] != cls and LABEL[lab.group(1)] not in letters:
                    findings.append(dict(base, kind="script differs from language label", label=lab.group(1)))
    return findings


# ------------------------------------------------------------------ fixes

def lit(s):
    return json.dumps(s, ensure_ascii=False)


def fixes_toml(findings, paths):
    """fixes.toml: a [[fix]] for every finding the build can correct."""
    raw = {u["id"]: u["html"] for u in split_units(read_aquifer(paths))}
    out = ["# Corrections to BibleAquifer's text for the errors in AQUIFER_ERRORS.md,",
           "# applied by merge.py like module.toml's [[fix]] (which holds the",
           "# hand-written ones). Generated by modules/bdb/audit.py: don't edit;",
           "# change the audit and rerun it.", ""]

    def fix(unit, find, replace, why):
        if find not in raw.get(unit, ""):
            raise ValueError(f"fix for {unit}: {find!r} not in Aquifer's text")
        out.append(f"[[fix]]\nunit = \"{unit}\"\nfind = {lit(find)}\nreplace = {lit(replace)}\nwhy = {lit(why)}\n")

    def strongs_fix(f, new, why):
        fix(f"{f['article']}.{f['sub']}", f'<span class="strongs-number">{f["aquifer"]}</span>',
            f'<span class="strongs-number">{new}</span>', why)

    order = lambda f: (int(f["article"][3:]), f["sub"])
    for f in sorted((f for f in findings if f["kind"] == "Strong's number" and f["verdict"] == "Aquifer wrong"), key=order):
        hw = f["strongs_headwords"]

        def name(n):
            return f"{n} ({final(hw[n])})" if hw.get(n, "?") != "?" else f"{n} (no such number)"
        olds = list(dict.fromkeys(re.split(r"[,–]\s*", f["aquifer"])))
        why = (f"Strong's {', '.join(name(n) for n in olds)} for this entry, which is {', '.join(name(n) for n in f['oshb'])}"
               f": tagged in {f['evidence_oshb']['verses']} of its cited verses (Aquifer's in {f['evidence_aquifer']['verses']})")
        strongs_fix(f, ", ".join(f["oshb"]), why)
    for f in (f for f in findings if f["kind"] == "unparseable Strong's value"):
        if f["aquifer"] not in UNREADABLE:
            raise KeyError(f"{f['article']}.{f['sub']}: no correction for Strong's value {f['aquifer']!r} (add it to UNREADABLE)")
        new, why = UNREADABLE[f["aquifer"]]
        strongs_fix(f, new, f"Strong's value: {why}")
    for f in (f for f in findings if f["kind"] == "misread Strong's range"):
        if f["aquifer"] not in MISREAD_RANGES:
            raise KeyError(f"{f['article']}.{f['sub']}: no correction for Strong's range {f['aquifer']!r} (add it to MISREAD_RANGES)")
        new, _, why = MISREAD_RANGES[f["aquifer"]]
        strongs_fix(f, new, f"Strong's value: {why}")
    for f in sorted((f for f in findings if f["kind"] == "headword" and f["verdict"] == "Aquifer wrong"), key=order):
        u = f"{f['article']}.{f['sub']}"
        if f["problem"] == "stored in visual order":
            continue  # merge.py's paren-run rule
        if u in HEADWORD_FIXES:
            fix(u, *HEADWORD_FIXES[u])
            continue
        if f["problem"] == "headword missing":
            raise KeyError(f"{u}: headword missing, and no correction in HEADWORD_FIXES")
        aq = f["headword"]
        if f'<span class="hebrew">{aq}</span>(' in raw[u]:
            continue  # a headword split around optional letters: merge.py's paren-run rule
        ev = "; ".join(e.replace(" has OpenScriptures'", "") for e in f["evidence"] if "OpenScriptures'" in e)
        fix(u, f'<span class="hebrew">{aq}</span>', f'<span class="hebrew">{corrected(aq, f["oshb_headword"])}</span>',
            f"headword letters (OpenScriptures {f['oshb_headword']}; {ev})")
    return "\n".join(out)


# ---------------------------------------------------------------- reports

def cell(s):
    return str(s).replace("|", "\\|")


def loc(f):
    return f"| `{f['file']}` | {f['article']} | {f['sub']} |"


def strongs_row(f):
    hw = f["strongs_headwords"]
    aq = ", ".join(f"{n} ({hw[n]})" for n in f["aquifer"].replace("–", ",").split(",") if n.strip() in hw) or f["aquifer"]
    other = ", ".join(f"{n} ({hw.get(n, '?')})" for n in f["oshb"])
    a, b = f["evidence_aquifer"], f["evidence_oshb"]
    return f"{loc(f)} {f['headword']} | {aq} | {other} | {b['verses']} / {a['verses']} |"


def evidence(f):
    return "; ".join(e.replace(" has OpenScriptures'", "").replace(" has Aquifer's", "") for e in f["evidence"]
                     if ("OpenScriptures'" in e) == (f["verdict"] == "Aquifer wrong"))


def aquifer_md(findings, units, pairs, cuenod):
    S = [f for f in findings if f["kind"] == "Strong's number"]
    H = [f for f in findings if f["kind"] == "headword"]
    strongs_wrong = sorted((f for f in S if f["verdict"] == "Aquifer wrong"), key=lambda f: (f["repo"], f["article"], f["sub"]))
    strongs_review = [f for f in S if f["verdict"] == "needs review"]
    unparse = [f for f in findings if f["kind"] == "unparseable Strong's value"]
    ranges_ = [f for f in findings if f["kind"] == "misread Strong's range"]
    script = [f for f in findings if f["kind"].startswith("script")]
    letters = [f for f in H if f["verdict"] == "Aquifer wrong" and f["problem"] == "letters differ"]
    visual = [f for f in H if f["problem"] == "stored in visual order"]
    all_runs = [(u, stored, logical, run_html in cuenod)
                for u in units for _, stored, logical, run_html in visual_runs(u["html"])]
    missing = [f for f in H if f["problem"] == "headword missing"]
    head_review = [f for f in H if f["verdict"] == "needs review"]
    spelling = [f for f in H if f["verdict"] == "not an error"]

    def in_cuenod(f):
        return "yes" if f["headword"] and f["headword"] in cuenod else "no"

    out = []
    w = out.append
    w("# BibleAquifer BDB: errors found")
    w("")
    w("Errors found in BibleAquifer's Brown-Driver-Briggs JSON, the base of the BDB")
    w("module, collected so they can be reported upstream. BibleAquifer asks for an")
    w("issue in the repository, with fixes made to the JSON files (`eng/json/*.content.json`),")
    w("from which its other formats are generated. Errors found in the OpenScriptures data")
    w("along the way are in `OPENSCRIPTURES_ERRORS.md`. Written by `audit.py`; the")
    w("module corrects these errors with `fixes.toml`.")
    w("")
    w("Audited versions:")
    w("")
    for line in AQUIFER_VERSIONS:
        w(line)
    w("")
    w("Each finding names the JSON file (\"Hebrew 001\" is BDBHebrewLexicon's")
    w("`eng/json/001.content.json`), the article's `content_id`, and the sub-entry: 0 is the")
    w("article's opening paragraph, 1 and up its `<blockquote>` sub-entries in order.")
    w("")
    w(f"Every wrong Strong's number below, and {sum(f['in_cuenod'] for f in unparse)} of the {len(unparse)} unreadable "
      "values, are also in")
    w(f"James Cuénod's HTML edition ({CUENOD_VERSION}), so they come from the")
    w("underlying digitization rather than from BibleAquifer's processing. The \"Cuénod\"")
    w("columns say the same for the other errors.")
    w("")
    w("## How they were found")
    w("")
    w(f"- Aquifer's {len(units):,} sub-entries were sorted by `content_id` (the JSON files don't keep")
    w("  print order) and aligned with the OpenScriptures BDB (`BrownDriverBriggs.xml`) by")
    w(f"  headword consonants; all but {len(units) - len(pairs)} were paired.")
    w("- Strong's numbers were compared with OpenScriptures' `LexicalIndex.xml`. Where they")
    w(f"  differ, each side was checked against the OpenScriptures Hebrew Bible ({MORPHHB_VERSION},")
    w("  `wlc/`): which number is tagged in the verses the entry itself cites. Strong's own")
    w("  dictionary (`HebrewStrong.xml`) supplied the headword and language of each number.")
    w("  A number counts as wrong only when the verses tag the other number and never this")
    w("  one (or at least ten times as often), or when its Strong's headword doesn't match")
    w("  and the other's does.")
    w("- Headwords were compared by consonants, ignoring ו/י spelling variants and")
    w("  parenthesised optional letters. A difference is judged by, in order: the Strong's")
    w("  spelling of either side's number, the dictionary section (initial letter) the entry")
    w("  is filed under, whether the form occurs in the Bible text, and Aquifer's own article")
    w("  title. A headword counts as wrong only when the first witness that distinguishes them")
    w("  supports the other spelling, and the two differ by at most two letters.")
    w("- Anything less certain is under \"Needs review\".")
    w("")
    w(f"## Wrong Strong's numbers ({len(strongs_wrong)})")
    w("")
    w("\"Verses\" counts the cited verses where the OpenScriptures Hebrew Bible tags the")
    w("correct number, then Aquifer's number.")
    w("")
    w("| File | Article | Sub | Headword | Aquifer | Correct (Strong's headword) | Verses |")
    w("|---|---|---|---|---|---|---|")
    for f in strongs_wrong:
        w(strongs_row(f))
    w("")
    w(f"## Unreadable Strong's values ({len(unparse)})")
    w("")
    w("| File | Article | Sub | Headword | Aquifer | Problem |")
    w("|---|---|---|---|---|---|")
    for f in unparse:
        v = f["aquifer"]
        if f["note"]:
            prob = f"letter l for the digit 1 (should be {v.replace('l', '1')})"
        elif "+" in v or "etc" in v:
            prob = "free text (\"+\", \"etc\") instead of a list of numbers"
        else:
            prob = "range runs backwards"
        w(f"{loc(f)} {f['headword']} | `{v}` | {prob} |")
    w("")
    w(f"## Misread Strong's ranges ({len(ranges_)})")
    w("")
    n = ("zero one two three four five six seven eight nine".split())[LONGEST_RANGE]
    w(f"Ranges longer than {n} numbers; every genuine range in Aquifer is {n} or fewer.")
    w("")
    w("| File | Article | Sub | Headword | Aquifer | Correct | Problem |")
    w("|---|---|---|---|---|---|---|")
    for f in ranges_:
        new, problem, _ = MISREAD_RANGES[f["aquifer"]]
        w(f"{loc(f)} {f['headword']} | `{f['aquifer']}` | `{new}` | {problem} |")
    w("")
    w(f"## Wrong letters in headwords ({len(letters)})")
    w("")
    w("Most are the old Hebrew font's ambiguous letters converted wrongly: ח where the word")
    w("has צ (often in roots, \"√ of foll.\"), ה for ח, ך for ח, ר for ו or י, or a stray")
    w("letter. \"Correct\" has the OpenScriptures consonants in Aquifer's pointing, backed by")
    w("the evidence named.")
    w("")
    w(f"Not listed, as not errors: {len(spelling)} Aramaic headwords where Aquifer has BDB's final ה and")
    w("OpenScriptures has the final א of Strong's dictionary, a spelling the Bible text doesn't")
    w("have (" + ", ".join(f["headword"] for f in spelling) + ").")
    w("")
    w("| File | Article | Sub | Aquifer | Correct | Evidence | Cuénod |")
    w("|---|---|---|---|---|---|---|")
    for f in letters:
        unit = f"{f['article']}.{f['sub']}"
        if unit in HEADWORD_FIXES:  # the stored text is more than the first Hebrew span
            aq, right = text(HEADWORD_FIXES[unit][0]), text(HEADWORD_FIXES[unit][1])
        else:
            aq, right = f["headword"], aquifer_spelling(corrected(f["headword"], f["oshb_headword"]))
        w(f"{loc(f)} {aq} | {right} | {evidence(f)} | {in_cuenod(f)} |")
    w("")
    w(f"## Hebrew stored in visual order ({len(all_runs)})")
    w("")
    w("Hebrew split into several spans around parenthesised optional letters is stored in")
    w("visual order, the pieces as they appear left to right: `<span class=\"hebrew\">רַשְׁתִּי</span>(<span")
    w("class=\"hebrew\">וֺ</span>)<span class=\"hebrew\">מ</span>` for מ(וֺ)רַשְׁתִּי. In a left-to-right")
    w("paragraph a browser lays the pieces out so that they look right, but the text reads")
    w("wrongly when copied, searched, read aloud or shown right to left. The fix is one span")
    w("in reading order. "
      f"{sum(c for *_, c in all_runs)} of the {len(all_runs)} are also in Cuénod's edition.")
    w("")
    w(f"Headwords ({len(visual)}):")
    w("")
    w("| File | Article | Sub | Stored | Read as | Cuénod |")
    w("|---|---|---|---|---|---|")
    for f in visual:
        in_cu = any(c for u, stored, _, c in all_runs
                    if (u["article"], u["i"], stored) == (f["article"], f["sub"], f["stored"]))
        w(f"{loc(f)} {cell(f['stored'])} | {cell(f['logical'])} | {'yes' if in_cu else 'no'} |")
    w("")
    w("<details><summary>All of them</summary>")
    w("")
    w("| File | Article | Sub | Stored | Read as | Cuénod |")
    w("|---|---|---|---|---|---|")
    for u, stored, logical, c in all_runs:
        w(f"{loc(where(u))} {cell(stored)} | {cell(logical)} | {'yes' if c else 'no'} |")
    w("")
    w("</details>")
    w("")
    w(f"## Headword missing ({len(missing)})")
    w("")
    w("| File | Article | Sub | Aquifer text | Headword |")
    w("|---|---|---|---|---|")
    for f in missing:
        w(f"{loc(f)} {cell(f['text'][:40])}… | {f['oshb_headword']} |")
    w("")
    w(f"## Words in the wrong script ({len(script)})")
    w("")
    w("A word right after a language label is in another script. In every case the label")
    w("is \"Ar.\" (Arabic). The source digitization (Sefaria's `raw.html`) shows how this")
    w("happened, e.g. for I. בָּרָא: the Arabic word was tagged `syriac` with the")
    w("transliteration `baray`, and later conversions turned that into Syriac letters. The")
    w("correct Arabic has to be read from the printed page.")
    w("")
    w("| File | Article | Label | Span class | Text | Context | Cuénod |")
    w("|---|---|---|---|---|---|---|")
    for f in script:
        w(f"| `{f['file']}` | {f['article']} | {f['label']} | {f['span_class']} | {f['span']} | "
          f"…{cell(f['context'][-40:])} | {'yes' if f['span'] in cuenod else 'no'} |")
    w("")
    w("## Broken markup (1)")
    w("")
    w("Found while building the module, not by the comparison; corrected by module.toml's")
    w("hand-written `[[fix]]`.")
    w("")
    w("| File | Article | Sub | Aquifer | Correct |")
    w("|---|---|---|---|---|")
    w('| `Hebrew 004` | BDB02065 | 0 | `<esp. as="" grouppage="">188` before the entry, `</esp.>` at its end: '
      'a page marker (page 188) read as a tag around the whole entry | neither (Cuénod has `<page>188</page>`) |')
    w("")
    w(f"## Needs review ({len(strongs_review) + len(head_review)})")
    w("")
    w("Aquifer and OpenScriptures differ and the evidence doesn't settle it, often where")
    w("BDB proposes its own reading of a word. Not to be reported until checked by hand.")
    w("")
    w(f"Strong's numbers ({len(strongs_review)}); \"Verses\" counts OpenScriptures' number, then Aquifer's:")
    w("")
    w("| File | Article | Sub | Headword | Aquifer | OpenScriptures | Verses |")
    w("|---|---|---|---|---|---|---|")
    for f in strongs_review:
        w(strongs_row(f))
    w("")
    w(f"Headwords ({len(head_review)}):")
    w("")
    w("| File | Article | Sub | Aquifer | OpenScriptures | Evidence |")
    w("|---|---|---|---|---|---|")
    for f in head_review:
        w(f"{loc(f)} {f['headword']} | {f['oshb_headword']} | {cell('; '.join(f['evidence'])) or 'none'} |")
    w("")
    return "\n".join(out)


def openscriptures_md(findings):
    oshb_heads = [f for f in findings if f["kind"] == "headword" and f["verdict"] == "OSHB wrong"]
    oshb_strongs = [f for f in findings if f["kind"] == "Strong's number" and f["verdict"] == "OSHB wrong"]
    out = []
    w = out.append
    w("# OpenScriptures HebrewLexicon: errors found")
    w("")
    w("Errors found in the OpenScriptures Hebrew Lexicon's BDB data while comparing it with")
    w("BibleAquifer's BDB (see `AQUIFER_ERRORS.md` for the method), collected so they can be")
    w("reported upstream. The module takes TWOT numbers and lettered Strong's numbers from")
    w("this data. Written by `audit.py`.")
    w("")
    w("Audited version:")
    w("")
    w(OSHB_VERSION)
    w("")
    w("Each finding names the entry's `id` in `BrownDriverBriggs.xml`, and where BibleAquifer")
    w("has the same entry, for reference.")
    w("")
    w(f"## Wrong letters in headwords ({len(oshb_heads)})")
    w("")
    w("The `<w>` headword of the entry. \"Correct\" is BibleAquifer's spelling (in")
    w("OpenScriptures' vowel signs), backed by the evidence named.")
    w("")
    w("| Entry | Headword | Correct | Evidence | Aquifer |")
    w("|---|---|---|---|---|")
    for f in oshb_heads:
        w(f"| `{f['oshb_entry']}` | {f['oshb_headword']} | {oshb_spelling(OSHB_CORRECT.get(f['oshb_entry'], f['headword']))} | "
          f"{evidence(f)} | {f['article']}/{f['sub']} |")
    w("")
    w("## Broken markup (1)")
    w("")
    w("| Entry | Headword | Correct |")
    w("|---|---|---|")
    w("| `p.dt.ad` | `<w>]עֵת] קָצִין</w>`: two closing brackets | `[עֵת] קָצִין` |")
    w("")
    w(f"## Wrong Strong's numbers ({len(oshb_strongs)})")
    w("")
    if oshb_strongs:
        w("| Entry | Headword | OpenScriptures | Correct | Aquifer |")
        w("|---|---|---|---|---|")
        for f in oshb_strongs:
            w(f"| `{f['oshb_entry']}` | {f['headword']} | {', '.join(f['oshb'])} | {f['aquifer']} | "
              f"{f['article']}/{f['sub']} |")
    else:
        w("None confirmed so far. Some of the cases under \"Needs review\" in `AQUIFER_ERRORS.md`")
        w("may turn out to be OpenScriptures errors once checked by hand.")
    w("")
    w("## Not reported")
    w("")
    w("- Entries still marked as unfinished (`status` other than `done`), and the word")
    w("  \"Arabic\" standing in for Arabic script: the project says the BDB transcription is")
    w("  a work in progress.")
    w("")
    return "\n".join(out)


# -------------------------------------------------------------------- main

def outputs():
    """{file name in modules/bdb: text}"""
    paths = input_paths()
    units = read_units(paths)
    oshb = Oshb(paths)
    bible = Bible(paths)
    cuenod = cuenod_html(paths)
    pairs = pair(units, oshb)
    findings = find(paths, units, pairs, oshb, bible, cuenod)
    return {"AQUIFER_ERRORS.md": aquifer_md(findings, units, pairs, cuenod),
            "OPENSCRIPTURES_ERRORS.md": openscriptures_md(findings),
            "fixes.toml": fixes_toml(findings, paths)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    stale = []
    for name, text_ in outputs().items():
        path = MODULE_DIR / name
        if args.check:
            if not path.exists() or path.read_text("utf-8") != text_:
                stale.append(name)
        else:
            path.write_text(text_, "utf-8")
    if stale:
        sys.exit("out of date (run python3 -m modules.bdb.audit, then rebuild): " + ", ".join(stale))
    print("up to date" if args.check else "written")


if __name__ == "__main__":
    main()
