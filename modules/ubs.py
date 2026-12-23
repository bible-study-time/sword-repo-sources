"""UBSGreek and UBSHebrew: the merge both modules share.

The United Bible Societies' open dictionaries (ubsicap/ubs-open-license)
are JSON arrays of lemma entries: base forms (part of speech), meanings
(semantic domain, gloss, definition, comment, every Scripture reference),
notes. modules/ubsgreek/merge.py and modules/ubshebrew/merge.py call
merge() here with their language's settings; module.toml holds the tables
(parts of speech, abbreviations, link targets, Strong's corrections). See
each MODULE.md for the rules.

Every field the merge doesn't know, every inline code it can't convert and
every link it can't resolve stops the build.
"""

import collections
import html
import json
import re
import unicodedata

# UBS book numbers (001-066, Protestant order) as OSIS names, and how the
# module writes them.
OSIS_BOOKS = ("Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov "
              "Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark "
              "Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet "
              "2Pet 1John 2John 3John Jude Rev").split()
# Written as the OSIS name with a space after a leading digit (1 Sam)
BOOKS = [(o, re.sub(r"^(\d)", r"\1 ", o)) for o in OSIS_BOOKS]

# The fields the merge reads or deliberately leaves out, per level. Any
# other field with a value stops the build.
ENTRY_FIELDS = {"MainId", "Lemma", "Version", "HasAramaic", "InLXX", "AlphaPos", "StrongCodes", "Authors",
                "Contributors", "AlternateLemmas", "MainLinks", "Notes", "Localizations", "Dates",
                "ContributorNote", "BaseForms"}
BASE_FIELDS = {"BaseFormID", "PartsOfSpeech", "Inflections", "Constructs", "Etymologies", "RelatedLemmas",
               "RelatedNames", "MeaningsOfName", "CrossReferences", "BaseFormLinks", "LEXMeanings"}
MEANING_FIELDS = {"LEXID", "LEXIsBiblicalTerm", "LEXEntryCode", "LEXIndent", "LEXDomains", "LEXSubDomains",
                  "LEXForms", "LEXValencies", "LEXCollocations", "LEXSynonyms", "LEXAntonyms",
                  "LEXCrossReferences", "LEXSenses", "LEXIllustrations", "LEXReferences", "LEXLinks",
                  "LEXImages", "LEXVideos", "LEXCoordinates", "LEXCoreDomains", "CONMeanings", "LEXParallels"}
SENSE_FIELDS = {"LanguageCode", "LastEdited", "LastEditedBy", "DefinitionLong", "DefinitionShort", "Glosses",
                "Comments", "AIGenerated", "HumanCheckRecommended"}
# Of those, the ones that must stay empty (the merge has no rendering for them)
MUST_BE_EMPTY = {"Localizations", "Dates", "Etymologies", "LEXCrossReferences", "LEXIllustrations", "LEXImages",
                 "LEXVideos", "LEXCoreDomains", "CONMeanings", "LEXParallels", "DefinitionLong"}

CODE = re.compile(r"\{([A-Z]):([^{}]*)\}")
REF_SUFFIX = re.compile(r"(\d{17}|\d{14})(?:\(?!?\{N:-?(\d+)\}\)?)*")
NOTE_CALL = re.compile(r"\{N:-?(\d+)\}")
LETTERS = re.compile(r"(?:\[[a-z]\])+")
GREEK_LETTERED = re.compile(r"([Ͱ-Ͽἀ-῿]+)((?:\[[a-z]\])+)")
LINK = re.compile(r"(?P<text>[^<>]*)<(?P<dict>[A-Z-]+):(?P<lemma>[^<>:]*)(?::\d+)?>")


def esc(s):
    """Source text as XML text, in NFC (as CrossWire's tei2mod stores it)."""
    return html.escape(unicodedata.normalize("NFC", s), quote=False)


def nfc(s):
    return unicodedata.normalize("NFC", s)


def headword_form(s):
    """A headword as links are matched to it: NFC, no-break spaces as
    spaces, no direction marks or surrounding spaces."""
    return nfc(s).replace("\u00a0", " ").replace("\u200f", "").replace("\u200e", "").strip()


def loose_form(s):
    """A headword without Hebrew points and cantillation or Greek accents
    and breathings, in small letters: many Hebrew headwords are unpointed
    where the related words naming them are pointed."""
    s = re.sub("[\u0300-\u036f\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]", "",
               unicodedata.normalize("NFD", headword_form(s)))
    return nfc(s).lower()


def check_fields(obj, allowed, where):
    unknown = [k for k, v in obj.items() if k not in allowed and v not in (None, "", [], False)]
    if unknown:
        raise ValueError(f"{where}: unknown field(s) {unknown}")
    filled = [k for k in MUST_BE_EMPTY & obj.keys() if obj[k] not in (None, "", [], False)]
    if filled:
        raise ValueError(f"{where}: field(s) {filled} have values the merge doesn't render")


def english(items, where, field="LanguageCode"):
    """The English items of a localised list; an unknown language stops the build."""
    known = {"en", "zhT", "zh-Hant", "pt", "fr", "sp"}
    for it in items:
        if it[field] not in known:
            raise ValueError(f"{where}: unknown language {it[field]!r}")
    return [it for it in items if it[field] == "en"]


class Verse:
    """A UBS reference code: BBBCCCVVVSSWWW (book, chapter, verse, segment,
    word). The word counts parts of words and can't be linked; only the
    verse is kept."""

    def __init__(self, code):
        if not re.fullmatch(r"\d{14}|\d{17}", code):
            raise ValueError(f"reference code {code!r}")
        self.book, self.chapter, self.verse = int(code[:3]), int(code[3:6]), int(code[6:9])
        if not 1 <= self.book <= 66 or self.chapter == 0:
            raise ValueError(f"reference code {code!r}")

    @property
    def key(self):
        return (self.book, self.chapter, self.verse)

    def osis(self):
        return f"{BOOKS[self.book - 1][0]}.{self.chapter}.{self.verse}"

    def name(self):
        return BOOKS[self.book - 1][1]

    def full(self):
        """A reference written out in full, as a link."""
        return f'<ref osisRef="{self.osis()}">{self.name()} {self.chapter}:{self.verse}</ref>'


class Merge:
    def __init__(self, lang, config, entries, quirks):
        self.lang = lang  # "greek" or "hebrew"
        self.prefix = {"greek": "SDBG", "hebrew": "SDBH"}[lang]
        self.config = config
        self.entries = entries
        self.q = quirks
        self.by_lemma, self.by_alternate, self.by_loose = {}, {}, {}
        for e in entries:
            self.by_lemma.setdefault(headword_form(e["Lemma"]), []).append(e)
            for alt in e.get("AlternateLemmas") or []:
                if e not in self.by_alternate.get(headword_form(alt), []):
                    self.by_alternate.setdefault(headword_form(alt), []).append(e)
            for w in [e["Lemma"]] + [a for a in e.get("AlternateLemmas") or [] if a]:
                if e not in self.by_loose.get(loose_form(w), []):
                    self.by_loose.setdefault(loose_form(w), []).append(e)
        dup = [k for k, v in self.by_lemma.items() if len(v) > 1]
        if dup:
            raise ValueError(f"headwords used by several entries (links to them would be ambiguous): {dup}")
        self.main_key = {}  # MainId -> the key the entry is stored under
        self.codes = {}  # MainId -> Strong's codes

    # ------------------------------------------------------------ keys

    def entry_id(self, e):
        if not re.fullmatch(r"\d{6}0{9}", e["MainId"]):
            raise ValueError(f"MainId {e['MainId']!r}")
        return self.prefix + e["MainId"][:6]

    def strong_codes(self, e):
        """The entry's Strong's codes after module.toml's [strong_codes]
        corrections; '' entries dropped."""
        if e["MainId"] not in self.codes:
            self.codes[e["MainId"]] = self._strong_codes(e)
        return self.codes[e["MainId"]]

    def _strong_codes(self, e):
        fix = self.config.get("strong_codes", {}).get(self.entry_id(e))
        if fix is not None:
            if fix["was"] != e["StrongCodes"]:
                raise ValueError(f"[strong_codes] {self.entry_id(e)}: source has {e['StrongCodes']}, not {fix['was']}")
            self.q["strong_codes_corrected"].append((self.entry_id(e), e["Lemma"], fix["was"], fix["codes"], fix["why"]))
            return fix["codes"]
        codes = [c for c in e["StrongCodes"] if c]
        if len(codes) < len(e["StrongCodes"]):
            self.q["empty_strong_code"].append((self.entry_id(e), e["Lemma"]))
        return codes

    def strong_numbers(self, e):
        """The entry's Strong's numbers as keys, each (key, plain number):
        G0025, H2148A; Aramaic A0581 as H0581. A compound (H0410+H1285)
        has none."""
        letter = {"greek": "G", "hebrew": "[HA]"}[self.lang]
        out = []
        for c in self.strong_codes(e):
            if "+" in c and all(re.fullmatch(letter + r"\d{4}[a-f]?", p) for p in c.split("+")):
                self.q["compound_strong_code"].append((self.entry_id(e), e["Lemma"], c))
                continue
            m = re.fullmatch(f"({letter})(\\d{{4}})([a-f]?)", c)
            if not m:
                raise ValueError(f"{self.entry_id(e)} {e['Lemma']}: Strong's code {c!r}")
            plain = ("G" if self.lang == "greek" else "H") + m[2]
            if (plain + m[3].upper(), plain) not in out:
                out.append((plain + m[3].upper(), plain))
        return out

    def idno(self, code):
        """A Strong's number; a homograph letter is UBS's own (subtype), not
        the extended numbering STEPBible gives its words."""
        own = ' subtype="ubs"' if re.search("[a-z]$", code) else ""
        return f'<idno type="strong"{own}>{esc(code)}</idno>'

    def strong_keys(self, e):
        """Its keys: each number, and for a lettered one the plain number
        too, shared with the entry that has it unlettered: a text tagged with
        the plain number means any of them."""
        keys = []
        for k, plain in self.strong_numbers(e):
            for key in (k, plain):
                if key not in keys:
                    keys.append(key)
        return keys

    # ------------------------------------------------------------ text

    def link_target(self, lemma, where):
        """The key of the entry a {L:} link names."""
        table = {headword_form(k): (k, v) for k, v in self.config.get("link_target", {}).items()}
        if headword_form(lemma) in table:
            key, to = table[headword_form(lemma)]
            self.q["link_target_table"].append((where, key, to))
            if to == "":
                return None
            hit = self.by_lemma.get(headword_form(to))
            if not hit:
                raise ValueError(f"[link_target] {lemma} = {to}: no such headword")
            return self.main_key[hit[0]["MainId"]]
        hit = self.by_lemma.get(headword_form(lemma))
        if hit:
            if lemma != hit[0]["Lemma"]:
                self.q["link_normalized"] += 1
            return self.main_key[hit[0]["MainId"]]
        alt = self.by_alternate.get(headword_form(lemma), [])
        if len(alt) == 1:
            self.q["link_by_alternate"].append((where, lemma, alt[0]["Lemma"]))
            return self.main_key[alt[0]["MainId"]]
        self.unresolved.append((where, lemma, [a["Lemma"] for a in alt]))
        return None

    def text(self, s, where, calls=None, paragraphs=False):
        """Source text with its inline codes as TEI. A line break separates
        paragraphs in comments and notes (paragraphs=True: <lb/>); elsewhere
        it is stray (a space). In the Greek texts a "|" is a paragraph break
        too ("...grammatical form.|In a number of languages..."); the Hebrew
        notes set readings apart with one, which stays."""
        s = s.strip()
        if re.search(r"[\r\n]", s):
            self.q["line_break"].append((where, "paragraph" if paragraphs else "stray"))
            s = re.sub(r"[ \t]*[\r\n]+[ \t]*", "\x01" if paragraphs else " ", s)
        if self.lang == "greek" and "|" in s:
            if not paragraphs:
                raise ValueError(f"{where}: '|' outside a comment or note: {s[:80]!r}")
            self.q["paragraph_bars"] += s.count("|")
            s = re.sub(r"[ \t]*(\|[ \t]*)+", "\x01", s)
        if "&" in s:
            unescaped = html.unescape(s)
            if unescaped != s:
                self.q["html_escaped_text"].append((where, s[:80]))
                s = unescaped
        out, pos = [], 0
        for m in CODE.finditer(s):
            out.append(self.plain(s[pos:m.start()]))
            pos = m.end()
            kind, val = m[1], m[2]
            if kind == "S":
                out.append(self.inline_references(val, where))
            elif kind == "L":
                lm = LINK.fullmatch(val)
                if not lm:
                    raise ValueError(f"{where}: link {m[0]!r}")
                if lm["dict"] != self.prefix:
                    self.q["link_elsewhere"].append((where, m[0]))
                    out.append(esc(lm["text"]))
                    continue
                key = self.link_target(lm["lemma"], where)
                # Louw and Nida's letters after the word ({L:ἀγάπη…}[a]):
                # which of its meanings is meant; kept in the link, as n.
                letters = LETTERS.match(s, pos) if self.lang == "greek" else None
                n, label = "", esc(lm["text"])
                if letters:
                    pos = letters.end()
                    n, label = f' n="{" ".join(re.findall("[a-z]", letters[0]))}"', label + letters[0]
                out.append(f'<ref target="{key}"{n}>{label}</ref>' if key else
                           f"<mentioned{n}>{label}</mentioned>" if n else label)
            elif kind == "D" and self.lang == "greek":
                if not re.fullmatch(r"\d+\.\d+[a-z]?", val):
                    raise ValueError(f"{where}: domain code {m[0]!r}")
                out.append(f'<xr type="ln" n="{val}">LN {val}</xr>')
            elif kind == "N":
                n = int(val.lstrip("-"))
                if calls is not None:
                    calls.add(n)
                out.append(f"\x00{n}\x00")
            elif kind == "A" and self.lang == "hebrew":
                if val not in self.config["abbreviation"]:
                    raise ValueError(f"{where}: abbreviation {val!r} not in module.toml [abbreviation]")
                out.append(f"<abbr>{esc(val)}</abbr>")
            else:
                raise ValueError(f"{where}: inline code {m[0]!r}")
        out.append(self.plain(s[pos:]))
        result = "".join(out).replace("\x01", "<lb/>")
        stray = re.search(r"[{}]", re.sub(r"<[^>]*>", "", result))
        if stray:
            raise ValueError(f"{where}: unconverted brace in {s[:120]!r}")
        return result

    def plain(self, s):
        """Text between inline codes. In Greek, a word followed by Louw and
        Nida's letters (ἀγαπάω[a]) is <mentioned n="a">."""
        s = esc(s)
        if self.lang != "greek":
            return s
        return GREEK_LETTERED.sub(
            lambda m: f'<mentioned n="{" ".join(re.findall("[a-z]", m[2]))}">{m[0]}</mentioned>', s)

    def inline_references(self, val, where):
        """An {S:} code: one reference, several separated by spaces, or a
        range (A-B)."""
        items = val.split(" ")
        if len(items) > 1:
            self.q["several_references_in_one_code"].append((where, val))
            if any("-" in i for i in items):
                raise ValueError(f"{where}: range among several references {val!r}")
            return self.references(items, where, set())
        if "-" in val:
            a, b = (Verse(x) for x in val.split("-"))
            if a.book != b.book or not a.verse or not b.verse or b.key <= a.key:
                raise ValueError(f"{where}: reference range {val!r}")
            end = str(b.verse) if b.chapter == a.chapter else f"{b.chapter}:{b.verse}"
            return f'<ref osisRef="{a.osis()}-{b.osis()}">{a.name()} {a.chapter}:{a.verse}\u2013{end}</ref>'
        v = Verse(val)
        if len(val) == 17:
            self.q["seventeen_digit_reference"].append((where, val))
        if not v.verse:
            # In running text, verse 0 names a whole chapter ("the list of
            # unclean animals in Lev 11").
            self.q["chapter_reference"].append((where, val))
            return f'<ref osisRef="{BOOKS[v.book - 1][0]}.{v.chapter}">{v.name()} {v.chapter}</ref>'
        return v.full()

    def references(self, codes, where, calls):
        """A meaning's references, merged by verse, compact: Matt 5:43, 44;
        19:19; Mark 12:30. Each verse is its own link; note calls attached
        to a reference follow it ([1])."""
        verses = {}
        for raw in codes:
            if raw == "":
                self.q["empty_reference"].append(where)
                continue
            m = REF_SUFFIX.fullmatch(raw)
            if not m:
                raise ValueError(f"{where}: reference {raw!r}")
            if len(m[1]) == 17:
                self.q["seventeen_digit_reference"].append((where, m[1]))
            if not re.fullmatch(r"\d+(\{N:\d+\})*", raw):
                self.q["odd_reference_note"].append((where, raw))
            v = Verse(m[1])
            notes = verses.setdefault(v.key, (v, set()))[1]
            for n in NOTE_CALL.findall(raw):
                notes.add(int(n))
                calls.add(int(n))
        parts, last = [], None
        for key in sorted(verses):
            v, notes = verses[key]
            if v.verse == 0:
                self.q["verse_zero"].append((where, f"{v.osis()}"))
                label, link = f"{v.name()} {v.chapter} (title)", False
            elif last and last.book == v.book and last.chapter == v.chapter and last.verse:
                label, link = str(v.verse), True
            elif last and last.book == v.book:
                label, link = f"{v.chapter}:{v.verse}", True
            else:
                label, link = f"{v.name()} {v.chapter}:{v.verse}", True
            sep = "" if not parts else (", " if label == str(v.verse) else "; ")
            body = f'<ref osisRef="{v.osis()}">{label}</ref>' if link else esc(label)
            parts.append(sep + body + "".join(f"\x00{n}\x00" for n in sorted(notes)))
            last = v
        self.q["verse_links"] += sum(1 for v, _ in verses.values() if v.verse)
        return "".join(parts)

    # ------------------------------------------------------------ entries

    def part_of_speech(self, labels, where):
        """<pos norm="code">spelled out</pos>, or "" for none."""
        table = self.config["part_of_speech"]
        text, codes = [], []
        for label in labels or []:
            if label not in table:
                raise KeyError(f"{where}: part of speech {label!r} not in module.toml [part_of_speech]")
            if table[label] and table[label][0]:
                spelled, code = table[label]
                text.append(spelled)
                codes.append(code)
        return f'<pos norm="{" ".join(codes)}">{esc(", ".join(text))}</pos>' if text else ""

    def term(self, html, where=None):
        """A related word or collocation: a link to the entry whose headword
        it is, else <term>. A word (where given; a collocation is a phrase)
        also leads to the one entry with it as an alternate headword, or the
        one spelled so without points and accents; several such entries are
        listed, not chosen from."""
        if re.fullmatch(r'<ref target="[^"]*">[^<]*</ref>', html):
            return html
        if "<" not in html:
            hit = self.by_lemma.get(headword_form(html))
            if hit:
                self.q["related_words_linked"] += 1
                return f'<ref target="{self.main_key[hit[0]["MainId"]]}">{html}</ref>'
            if where:
                hits = self.by_alternate.get(headword_form(html)) or self.by_loose.get(loose_form(html)) or []
                if len(hits) == 1:
                    self.q["related_words_linked"] += 1
                    self.q["related_by_other_spelling"].append((where, html, hits[0]["Lemma"]))
                    return f'<ref target="{self.main_key[hits[0]["MainId"]]}">{html}</ref>'
                self.q["related_ambiguous" if hits else "related_without_entry"].append(
                    (where, html, ", ".join(f"{self.entry_id(h)} {h['Lemma']}" for h in hits)))
        return f"<term>{html}</term>"

    def words(self, items, where):
        """RelatedLemmas, RelatedNames, Constructs' words: [{Word, WordSenses}],
        each a link or <term>, its meanings <gloss>."""
        out = []
        for it in items or []:
            senses = [x["Meaning"] for x in english(it.get("WordSenses") or [], where) if x["Meaning"]]
            if it["Word"]:
                out.append(self.term(esc(it["Word"]), where) + "".join(f" ‘<gloss>{esc(x)}</gloss>’" for x in senses))
            elif senses:
                raise ValueError(f"{where}: a word sense without its word")
        return out

    def xr(self, kind, label, items):
        """Related words of one relation: <xr type><lbl>Label</lbl> items</xr>."""
        return f'<xr type="{kind}"><lbl>{label}</lbl> ' + ", ".join(items) + "</xr>"

    def headword(self, e, bases):
        """The headword, with Greek inflection (genitive ending, article,
        'indeclinable')."""
        head = f"<orth>{esc(e['Lemma'])}</orth>"
        if self.lang == "greek" and len(bases) == 1:
            for inf in bases[0].get("Inflections") or []:
                if inf["Lemma"] != e["Lemma"]:
                    raise ValueError(f"{self.entry_id(e)}: inflection of {inf['Lemma']!r}")
            head += self.inflections(bases[0].get("Inflections"), e)
        return head

    def inflections(self, items, e):
        """A base form's inflections: ", -ή, -όν"; several, each with its
        label, apart by semicolons: ", aor. ἤγαγον; inf. ἀγαγεῖν"."""
        out = ""
        for inf in items or []:
            if not inf["Lemma"] and not any(inf["Realizations"] or []) and not inf["Comments"]:
                self.q["inflection_without_form"].append((self.entry_id(e), inf["Form"]))
                continue
            part = self.inflection(inf, e)
            out += part.replace(", ", "; ", 1) if out and part.startswith(", ") else part
        return out

    def inflection(self, inf, e):
        """, <form type="inflected">-ης</form>, after what the form is when
        the source says it (<lbl>aor.</lbl>); a comment on the forms
        (indeclinable) as <form type="inflected" n="code">, its code from
        module.toml's [inflection_comment]."""
        where = self.entry_id(e)
        out = ""
        forms = [f for f in inf["Realizations"] or [] if f]
        label = (inf["Form"] or "").strip()
        if label or forms:
            out += ", " + " ".join(filter(None, [
                f"<lbl>{esc(label)}</lbl>" if label else "",
                ", ".join(f'<form type="inflected">{esc(f)}</form>' for f in forms)]))
        comments = [c["Meaning"] for c in english(inf["Comments"] or [], where) if c["Meaning"]]
        table = self.config["inflection_comment"]
        for c in comments:
            if c not in table:
                raise KeyError(f"{where}: inflection comment {c!r} not in module.toml [inflection_comment]")
        if comments:
            out += " (" + "; ".join(f'<form type="inflected" n="{table[c]}">{esc(c)}</form>' for c in comments) + ")"
        return out

    def forms(self, labels, where):
        """A meaning's forms. Hebrew: each word of the label through
        module.toml's [form_token] (verb qal ptc.act: part of speech, stem,
        verb form), in <gramGrp>. Greek: the forms the meaning occurs in,
        each <gram type="form">, with Louw and Nida's letters as n."""
        out = []
        for label in labels:
            if self.lang == "greek":
                letters = re.findall(r"\[([a-z])\]", label)
                n = f' n="{" ".join(letters)}"' if letters else ""
                out.append(f'<gram type="form"{n}>{esc(label)}</gram>')
                continue
            parts = []
            for word in label.split(" "):
                if word not in self.config["form_token"]:
                    raise KeyError(f"{where}: form {word!r} (in {label!r}) not in module.toml [form_token]")
                kind, code = self.config["form_token"][word]
                tag, attr = {"pos": ("pos", ""), "stem": ("gram", ' type="stem"'), "gen": ("gen", ""),
                             "number": ("number", ""), "verbform": ("gram", ' type="verbform"'),
                             "state": ("gram", ' type="state"')}[kind]
                parts.append(f'<{tag}{attr} norm="{code}">{esc(word)}</{tag}>')
            out.append("<gramGrp>" + " ".join(parts) + "</gramGrp>")
        return ", ".join(out)

    def meaning(self, m, number, where, calls):
        check_fields(m, MEANING_FIELDS, where)
        senses = english(m["LEXSenses"], where)
        if len(senses) != 1:
            raise ValueError(f"{where}: {len(senses)} English senses")
        s = senses[0]
        check_fields(s, SENSE_FIELDS, where)
        if s.get("AIGenerated"):
            raise ValueError(f"{where}: AIGenerated sense")
        domains = [d for d in m["LEXDomains"] or [] if d["DomainCode"] or d["Domain"]]
        if len(domains) < len(m["LEXDomains"] or []):
            self.q["empty_domain"].append(where)
        # Domains: <usg type="dom" n="code">; Greek's subdomains follow
        # their domain (Attitudes and Emotions › Love…), Hebrew's several
        # domains are separated by semicolons.
        code = {"greek": (r"\d{3}", r"\d{3}|\d{6}"), "hebrew": (r"(?:\d{3})+", None)}[self.lang]
        usgs = []
        for kind, items, pattern in (("dom", domains, code[0]), ("subdom", m.get("LEXSubDomains") or [], code[1])):
            for d in items:
                if pattern is None or not re.fullmatch(pattern, d["DomainCode"]) or not d["Domain"]:
                    raise ValueError(f"{where}: {kind} {d['DomainCode']!r} {d['Domain']!r}")
                usgs.append(f'<usg type="{kind}" n="{d["DomainCode"]}">{esc(d["Domain"])}</usg>')
        head = []
        if usgs:
            head.append('<hi rend="italic">' + (" › " if self.lang == "greek" else "; ").join(usgs) + "</hi>")
        if m.get("LEXEntryCode"):
            ln = re.fullmatch(r"(\d+\.\d+[a-z]?)((?:\{N:-?\d+\})*)", m["LEXEntryCode"])
            if not ln or self.lang != "greek":
                raise ValueError(f"{where}: Louw-Nida number {m['LEXEntryCode']!r}")
            head.append(f'<usg type="ln" n="{ln[1]}">LN {ln[1]}</usg>' + self.text(ln[2], where, calls))
        if any(m.get("LEXForms") or []):
            head.append("(" + self.forms([f for f in m["LEXForms"] if f], where) + ")")
        if m.get("LEXValencies"):
            head.append("[" + "; ".join(f'<gram type="construction">{esc(v)}</gram>' for v in m["LEXValencies"]) + "]")
        glosses = [self.text(g, where, calls) for g in s["Glosses"] or [] if g]
        body = "; ".join(f"<gloss>{g}</gloss>" for g in glosses)
        if s.get("DefinitionShort"):
            body += (": " if body else "") + f"<def>{self.text(s['DefinitionShort'], where, calls)}</def>"
        if s.get("Comments"):
            body += f' <note type="comment">{self.text(s["Comments"], where, calls, paragraphs=True)}</note>'
        lines = [" ".join(head + [body]) if head else body]
        extras = []
        for field, kind, label in (("LEXCollocations", "colloc", "Collocations:"), ("LEXSynonyms", "syn", "Synonyms:"),
                                   ("LEXAntonyms", "ant", "Antonyms:")):
            if m.get(field):
                extras.append(self.xr(kind, label, [self.term(self.text(x, where, calls), kind != "colloc" and where) for x in m[field]]))
        if m.get("LEXCoordinates"):
            for c in m["LEXCoordinates"]:
                if not re.fullmatch(r"-?\d+(\.\d+)?,-?\d+(\.\d+)?", c):
                    raise ValueError(f"{where}: coordinates {c!r}")
            extras.append("Location: " + "; ".join(f"<geo>{esc(c.replace(',', ', '))}</geo>" for c in m["LEXCoordinates"]))
        if extras:
            lines.append(". ".join(extras))
        refs = self.references(m["LEXReferences"] or [], where, calls)
        if refs:
            lines.append(f'<xr type="occurrences">{refs}</xr>')
        if m.get("LEXLinks"):
            self.q["external_links_left_out"] += len(m["LEXLinks"])
        # left open: its sub-meanings go inside it
        return f'<sense n="{number}">' + "<lb/>".join(lines)

    def entry(self, e):
        """The entry's TEI (the inner text of its entryFree)."""
        where = self.entry_id(e)
        check_fields(e, ENTRY_FIELDS, where)
        bases = e["BaseForms"]
        calls = set()
        head = [self.headword(e, bases)]
        # one that is the headword again, its points in another order, isn't
        alts = [a for a in dict.fromkeys(nfc(a) for a in e.get("AlternateLemmas") or [] if a) if a != nfc(e["Lemma"])]
        if alts:
            head.append("(also " + ", ".join(f'<orth type="alt">{esc(a)}</orth>' for a in alts) + ")")
        if len(bases) == 1 and self.part_of_speech(bases[0]["PartsOfSpeech"], where):
            head.append(self.part_of_speech(bases[0]["PartsOfSpeech"], where))
        codes = self.strong_codes(e)
        if codes:
            head.append("· Strong's " + ", ".join(self.idno(c) for c in codes))
        out = [" ".join(head)]
        counter, depth = [0], -1
        for bi, b in enumerate(bases, 1):
            bwhere = f"{where}.{bi}"
            check_fields(b, BASE_FIELDS, bwhere)
            sub = []
            if len(bases) > 1:
                pos = self.part_of_speech(b["PartsOfSpeech"], bwhere)
                letter = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[bi - 1]
                label = f'<lbl type="base" n="{letter}"><hi rend="bold">{letter}.</hi></lbl>'
                if self.lang == "greek":
                    infs = b.get("Inflections") or []
                    for lemma in dict.fromkeys(inf["Lemma"] for inf in infs):
                        if not lemma:
                            self.inflections([i for i in infs if not i["Lemma"]], e)
                            continue
                        label += (f' <orth type="base">{esc(lemma)}</orth>'
                                  + self.inflections([i for i in infs if i["Lemma"] == lemma], e))
                if pos:
                    label += " " + pos
                sub.append(label)
            if b.get("Constructs"):
                for c in b["Constructs"]:
                    sub.append("<etym>From " + " + ".join(self.words(c["WordMeaningSets"], bwhere)) + "</etym>")
            meanings = b["LEXMeanings"] or []
            if not meanings:
                self.q["no_meanings"].append((where, e["Lemma"]))
            open_senses = []  # the indents of the senses not yet closed
            for m in meanings:
                # Dotted numbers: 2, 2.1, 2.1.1. An indent that skips a level
                # counts as one level below the meaning before it.
                indent = m.get("LEXIndent") or 0
                if indent > depth + 1:
                    self.q["indent_skips_level"].append((f"{where} {m['LEXID']}", indent, depth))
                    indent = depth + 1
                if indent == 0 and depth == -1 or indent == 0:
                    counter = [counter[0] + 1]
                else:
                    counter = counter[:indent] + [counter[indent] + 1 if len(counter) > indent else 1]
                depth = indent
                n = ".".join(map(str, counter))
                # A sub-meaning (2.1) is a sense inside its meaning's sense.
                while open_senses and open_senses[-1] >= indent:
                    sub[-1] += "</sense>"
                    open_senses.pop()
                sub.append(self.meaning(m, n, f"{where} {m['LEXID']}", calls))
                open_senses.append(indent)
            if open_senses:
                sub[-1] += "</sense>" * len(open_senses)
            for field, kind, label in (("RelatedLemmas", "related", "Related words:"),
                                       ("RelatedNames", "name", "Related names:")):
                w = self.words(b.get(field), bwhere)
                if w:
                    sub.append(self.xr(kind, label, w))
            if b.get("CrossReferences"):
                sub.append(self.xr("see", "See", [self.text("{L:%s<%s:%s>}" % (c, self.prefix, c), bwhere)
                                                  for c in b["CrossReferences"]]))
            names = [x["Meaning"] for x in english(b.get("MeaningsOfName") or [], bwhere) if x["Meaning"]]
            if names:
                sub.append('<etym type="name">Meaning of the name: '
                           + "; ".join(f"<gloss>{esc(x)}</gloss>" for x in names) + "</etym>")
            if b.get("BaseFormLinks"):
                self.q["external_links_left_out"] += len(b["BaseFormLinks"])
            out += sub
        if e.get("MainLinks"):
            self.q["external_links_left_out"] += sum(len(l) for l in e["MainLinks"])
        notes = []
        for note in english(e.get("Notes") or [], where):
            content = note["Content"].strip()
            if not content or re.fullmatch(r"NEW NOTE( \w+)?", content):
                self.q["placeholder_note"].append((where, note["Caller"], content))
                continue
            refs = ""
            if "" in (note.get("References") or []):
                self.q["empty_reference"].append(f"{where} note {note['Caller']}")
            if any(note.get("References") or []):
                refs = self.references([r for r in note["References"] if r], where, set()) + ": "
            notes.append((note["Caller"], refs + self.text(content, where, paragraphs=True)))
        have = {c for c, _ in notes}
        if len(have) < len(notes):
            raise ValueError(f"{where}: two notes with the same caller")
        anchored = {n["Caller"] for n in english(e.get("Notes") or [], where) if any(n.get("References") or [])}
        placeholders = {c for w, c, _ in self.q["placeholder_note"] if w == where}
        if calls - have - placeholders:
            self.q["call_without_note"].append((where, sorted(calls - have - placeholders)))
        if have - calls - anchored:
            self.q["note_without_call"].append((where, sorted(have - calls - anchored)))
        # A note nothing in the text calls goes at the end of the entry.
        uncalled = [f"\x00{c}\x00" for c, _ in sorted(notes) if c not in calls]
        if uncalled:
            out.append(" ".join(uncalled))
        text = self.finish(e, out)
        # Each note is a <note> where it is first called; a later call of
        # the same note points to it. A call whose note doesn't exist is
        # left out.
        # A note's own references can call another note, so calls are
        # resolved until none is left; each note is placed once.
        content = dict(notes)
        placed, pointed = set(), set()

        def call(m):
            n = int(m[1])
            if n not in content:
                return ""
            if n in placed:
                pointed.add(n)
                return f'<ptr type="note" target="#{where}.n{n}"/>'
            placed.add(n)
            return f'<note n="{n}"\x02{n}\x02>{content[n]}</note>'
        while "\x00" in text:
            text = re.sub("\x00(\\d+)\x00", call, text)
        return re.sub("\x02(\\d+)\x02", lambda m: f' xml:id="{where}.n{m[1]}"' if int(m[1]) in pointed else "", text)

    def finish(self, e, out):
        if e.get("Authors"):
            out.append('<bibl type="resp">Entry by '
                       + ", ".join(f"<author>{esc(a)}</author>" for a in e["Authors"]) + ".</bibl>")
        return "<lb/>".join(out)


def load(path):
    return json.loads(path.read_text("utf-8-sig"))


def apply_fixes(entries, fixes, prefix):
    """module.toml's [[fix]]: replace `old` with `new` in one entry's text
    (any string field, or only those of the fix's `field`); `old` must
    occur exactly once there. A list item fixed to "" is removed."""
    by_id = {prefix + e["MainId"][:6]: e for e in entries}

    def replace(x, old, new, found, field, inside=False):
        if isinstance(x, str):
            if not inside:
                return x
            found.append(x.count(old))
            return x.replace(old, new)
        if isinstance(x, dict):
            return {k: replace(v, old, new, found, field, inside or k == field) for k, v in x.items()}
        if isinstance(x, list):
            fixed = [replace(v, old, new, found, field, inside) for v in x]
            return [v for v, was in zip(fixed, x) if not (v == "" and was != "")]
        return x

    for fix in fixes:
        e = by_id.get(fix["entry"])
        if e is None:
            raise ValueError(f"[[fix]] {fix['entry']}: no such entry")
        found = []
        fixed = replace(e, fix["old"], fix["new"], found, fix.get("field"), "field" not in fix)
        if sum(found) != 1:
            raise ValueError(f"[[fix]] {fix['entry']}: {fix['old']!r} occurs {sum(found)} times, not once")
        e.clear()
        e.update(fixed)


def merge(lang, module_dir, config, dictionary):
    """[(keys, inner)] and stats for one dictionary file."""
    entries = load(config["source_paths"][dictionary])
    apply_fixes(entries, config.get("fix", []), {"greek": "SDBG", "hebrew": "SDBH"}[lang])
    q = {k: [] for k in ("strong_codes_corrected", "empty_strong_code", "compound_strong_code", "link_target_table",
                         "link_by_alternate", "related_by_other_spelling", "related_ambiguous",
                         "related_without_entry", "html_escaped_text", "seventeen_digit_reference", "verse_zero",
                         "link_elsewhere", "chapter_reference", "several_references_in_one_code", "empty_reference", "odd_reference_note", "empty_domain", "no_meanings",
                         "placeholder_note", "inflection_without_form", "line_break", "indent_skips_level", "call_without_note", "note_without_call")}
    q.update(paragraph_bars=0, link_normalized=0, verse_links=0, external_links_left_out=0, related_words_linked=0)
    mg = Merge(lang, config, entries, q)
    mg.unresolved = []

    # Keys: each entry's id key, Strong's keys; a Strong's key shared by
    # several entries holds them all.
    by_key = {}
    for e in entries:
        for k in mg.strong_keys(e):
            by_key.setdefault(k, []).append(e)
    for e in entries:
        own = [k for k in mg.strong_keys(e) if len(by_key[k]) == 1]
        mg.main_key[e["MainId"]] = own[0] if own else mg.entry_id(e)
    unused = set(config.get("link_target", {}))

    texts = {e["MainId"]: mg.entry(e) for e in entries}
    broken = [mg.entry_id(e) for e in entries if re.search(r"[\r\n]", texts[e["MainId"]])]
    if broken:
        raise ValueError(f"line breaks left in entries {broken[:10]}")
    if mg.unresolved:
        raise ValueError("links to no entry (add them to module.toml [link_target]): "
                         + "; ".join(f"{w} {l} (alternate of {a})" for w, l, a in mg.unresolved))
    unused -= {lemma for _, lemma, _ in q["link_target_table"]}
    if unused:
        raise ValueError(f"[link_target] entries no link uses: {sorted(unused)}")
    unused = set(config.get("strong_codes", {})) - {i for i, *_ in q["strong_codes_corrected"]}
    if unused:
        raise ValueError(f"[strong_codes] entries for no entry: {sorted(unused)}")

    out = []
    for e in entries:
        main, own = mg.main_key[e["MainId"]], mg.entry_id(e)
        # One entry, all its keys: its unshared Strong's keys and its own.
        links = [k for k in mg.strong_keys(e) + [own] if k != main and (k == own or len(by_key[k]) == 1)]
        out.append(([main] + links, texts[e["MainId"]]))
    # Entries that carry only this number come first (אָב before the name
    # אֲבִיעַד, coded H0001 and H5703), then those with it unlettered, then
    # source order.
    def place(k, e):
        numbers = mg.strong_numbers(e)
        return len(numbers) > 1, (k, k) not in numbers
    shared = {k: sorted(es, key=lambda e: place(k, e)) for k, es in by_key.items() if len(es) > 1}
    for k, es in shared.items():
        # each a homograph of its own, named by its entry's key
        out.append(([k], "<lb/><lb/>".join(f'<hom n="{mg.entry_id(e)}">{texts[e["MainId"]]}</hom>' for e in es)))
    out.sort(key=lambda t: t[0][0])

    stats = {
        "entries": len(entries),
        "strong_keys": len(by_key),
        "shared_strong_keys": len(shared),
        "entries_without_strongs": sum(1 for e in entries if not mg.strong_keys(e)),
        "meanings": sum(len(b["LEXMeanings"] or []) for e in entries for b in e["BaseForms"]),
        "verse_links": q["verse_links"],
        "external_links_left_out": q["external_links_left_out"],
        "links_normalized": q["link_normalized"],
        "paragraph_bars": q["paragraph_bars"],
        "related_words_linked": q["related_words_linked"],
    }
    for k, v in q.items():
        if isinstance(v, list):
            stats[k] = list({repr(x): x for x in v}.values())
    stats["shared"] = sorted((k, [e["Lemma"] for e in es]) for k, es in shared.items())
    stats["quirks_md"] = quirks_md(stats, config, {mg.entry_id(e): e["Lemma"] for e in entries})
    return out, stats


# ------------------------------------------------------------ MODULE.md

def _cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def _table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(_cell(c) for c in r) + " |" for r in rows]
    return "\n".join(lines)


def quirks_md(stats, config, lemma_of):
    """The Source quirks section's generated part: every instance of every
    source quirk the merge handles, and what it does about each."""
    def entry(where):
        key = where.split(" ")[0].split(".")[0]
        return f"{key} {lemma_of[key]}"

    def meaning(where):
        parts = where.split(" ")
        return parts[1] if len(parts) > 1 and parts[1].isdigit() else ""

    def grouped(rows):
        """(word, target, the entries it stands in), one row per word."""
        by = {}
        for where, word, to in rows:
            by.setdefault((word, to), []).append(entry(where))
        return [(w, t, "; ".join(dict.fromkeys(i))) for (w, t), i in by.items()]

    out = []

    def section(title, intro, header, rows):
        if rows:
            out.append(f"### {title} ({len(rows)})\n\n{intro}\n\n{_table(header, rows)}")

    section("Strong's numbers corrected (`[strong_codes]`)",
            "Checked against Strong's own headword for the number. The source's codes are replaced by the ones shown.",
            ["Entry", "Source", "Used", "Why"],
            [(f"{i} {l}", ", ".join(w) or "(none)", ", ".join(c), y) for i, l, w, c, y in stats["strong_codes_corrected"]])
    section("Text corrected (`[[fix]]`)", "The source text is corrected before anything reads it.",
            ["Entry", "Why"], [(f"{f['entry']} {lemma_of[f['entry']]}", f["why"]) for f in config.get("fix", [])])
    uses = {}
    for where, key, to in stats["link_target_table"]:
        uses.setdefault((key, to), []).append(entry(where))
    section("Links to no headword (`[link_target]`)",
            "An `{L:}` link whose target is neither a headword nor an entry's alternate headword (after Unicode "
            "normalization) leads to the entry `module.toml` names, or stays plain text where it names none.",
            ["Link", "Leads to", "In"], [(k, t or "(text only)", "; ".join(dict.fromkeys(w))) for (k, t), w in uses.items()])
    section("Related words under another spelling",
            "A related word, name, synonym or antonym that is no headword as written, but one entry's alternate "
            "headword or its headword without points and accents; linked to that entry.", ["Word", "Leads to", "In"],
            grouped(stats["related_by_other_spelling"]))
    section("Related words several entries could be", "Without points and accents the word is several entries' "
            "headword; not linked.", ["Word", "Entries", "In"], grouped(stats["related_ambiguous"]))
    section("Related words without an entry", "No headword of the dictionary; not linked.", ["Word", "In"],
            [(w, i) for w, _, i in grouped(stats["related_without_entry"])])
    section("Entries without meanings", "The entry has a headword but no meanings; the module shows the headword, "
            "part of speech and notes.", ["Entry"], [(f"{i} {l}",) for i, l in stats["no_meanings"]])
    section("Note calls without a note", "`{N:}` calls whose note isn't in the entry's notes; the call is left out.",
            ["Entry", "Calls"], [(entry(w), ", ".join(map(str, c))) for w, c in stats["call_without_note"]])
    section("Notes nothing refers to", "Notes with no call in the entry and no reference of their own; they are "
            "shown with the others.", ["Entry", "Notes"],
            [(entry(w), ", ".join(map(str, c))) for w, c in stats["note_without_call"]])
    section("Placeholder notes", "Empty notes or the placeholder `NEW NOTE` (`NEW NOTE en`); left out.", ["Entry", "Note", "Text"],
            [(entry(w), c, t or "(empty)") for w, c, t in stats["placeholder_note"]])
    section("Inflections without a form", "What the form would be, with no form after it; left out.", ["Entry", "Label"],
            [(entry(w), l) for w, l in stats["inflection_without_form"]])
    section("Empty references", "An empty string in a reference list; skipped.", ["Where"],
            [(entry(w) + (" " + w.split(" ", 1)[1] if " " in w else ""),) for w in stats["empty_reference"]])
    section("17-digit references", "References are 14 digits (book, chapter, verse, segment, word); these have 17. "
            "Book, chapter and verse are right; the module links the verse.", ["Entry", "Code"],
            [(entry(w), c) for w, c in stats["seventeen_digit_reference"]])
    section("Malformed note calls on references", "A reference's note call with extra characters; read as the call.",
            ["Entry", "Meaning", "Reference"], [(entry(w), meaning(w), r) for w, r in stats["odd_reference_note"]])
    section("References to verse 0", "Verse 0 is a book's title (the titles of the letters, under α and β); "
            "written as text, not linked.", ["Entry", "Reference"],
            [(entry(w), r) for w, r in stats["verse_zero"]])
    section("Chapter references", "An `{S:}` code with verse 0 in running text refers to the whole chapter; "
            "linked as the chapter.", ["Entry", "Code"], [(entry(w), c) for w, c in stats["chapter_reference"]])
    section("Meanings with an empty domain", "A domain with no code and no name; left out.", ["Entry", "Meaning"],
            [(entry(w), meaning(w)) for w in stats["empty_domain"]])
    section("HTML-escaped text", "Text stored HTML-escaped (`&lt;`, `&#1513;`); unescaped.", ["Entry", "Text"],
            [(entry(w), f"`{t}`") for w, t in stats["html_escaped_text"]])
    section("Line breaks in the text", "In a comment or note a line break separates paragraphs (`<lb/>`); in "
            "a gloss or definition it is stray and becomes a space.", ["Entry", "Meaning", "Read as"],
            [(entry(w), meaning(w), k) for w, k in stats["line_break"]])
    section("Indents that skip a level", "A meaning indented two levels below the one before it; numbered one "
            "level below.", ["Entry", "Meaning", "Indent", "Previous"],
            [(entry(w), meaning(w), i, p) for w, i, p in stats["indent_skips_level"]])
    section("Several references in one code", "An `{S:}` code holding several references separated by spaces; "
            "each is linked.", ["Entry", "Code"], [(entry(w), c) for w, c in stats["several_references_in_one_code"]])
    section("Links to other resources", "Links to a UBS resource that isn't part of this dictionary; the text "
            "stays, unlinked.", ["Entry", "Link"], [(entry(w), f"`{l}`") for w, l in stats["link_elsewhere"]])
    section("Compound Strong's codes", "A name made of two Strong's words; reachable by its entry key only.",
            ["Entry", "Code"], [(f"{i} {l}", c) for i, l, c in stats["compound_strong_code"]])
    section("Empty Strong's codes", "An empty string among the codes; the entry has no Strong's key.", ["Entry"],
            [(f"{i} {l}",) for i, l in stats["empty_strong_code"]])
    section("Strong's keys shared by several entries", "The key holds all of them, entries with only this number "
            "first.", ["Key", "Entries"], [(k, ", ".join(ls)) for k, ls in stats["shared"]])
    return "\n\n".join(out)
