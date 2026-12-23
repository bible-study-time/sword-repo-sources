# UBS Dictionary of New Testament Greek

The United Bible Societies publish this dictionary as a JSON file, and
CrossWire has no module of it. This module packages it as a SWORD module that
opens by Strong's number. It also corrects faults of the file, such as wrong
Strong's numbers and links that lead nowhere ([FIXES.md](FIXES.md)).

A Greek-English dictionary of the New Testament arranged by meaning, in
SWORD format (`[UBSGreek]`, zLD, TEI entries, `Feature=GreekDef`), keyed by
Strong's number. Licensed CC BY-SA 4.0.

It is the United Bible Societies' open edition of the Semantic Dictionary
of Biblical Greek, a revision of Louw and Nida's *Greek-English Lexicon of
the New Testament Based on Semantic Domains* (1988), with an exhaustive
list of New Testament references for each meaning, made by SIL.

**Version numbers.** The first three numbers are UBS's own version of the
dictionary (1.0, written 1.0.0); the fourth counts this module's revisions of it. 1.0.0.1
is the first revision of the module made from UBS's 1.0. The fourth number
follows a dot, not a hyphen, because SWORD compares versions number by number
between dots and would take 1.0.0-1 for 1.0.0.

## An entry

Key `G0025`, text (references shortened):

```xml
<entryFree n="00025|G0025|SDBG000025"><orth>ἀγαπάω</orth> <pos norm="verb">verb</pos> · Strong's <idno type="strong">G0025</idno><lb/><sense n="1"><hi rend="italic"><usg type="dom" n="025">Attitudes and Emotions</usg> › <usg type="subdom" n="025003">Love, Affection, Compassion</usg></hi> <usg type="ln" n="25.43">LN 25.43</usg> <gloss>to love</gloss>; <gloss>to regard with affection</gloss>; …: <def>to have love for someone or something, based on sincere appreciation and high regard</def> <note type="comment">Though some persons … <ref target="00026" n="a">ἀγάπη[a]</ref> …</note><lb/><xr type="occurrences"><ref osisRef="Matt.5.43">Matt 5:43</ref>, <ref osisRef="Matt.5.44">44</ref>, <ref osisRef="Matt.5.46">46</ref>; <ref osisRef="Matt.6.24">6:24</ref>; …</xr></sense>…</entryFree>
```

- The header line: the headword (`<orth>`), its genitive ending or article
  and "indeclinable" where the dictionary gives them (`στάδιον, -ου`),
  alternate headwords, the part of speech spelled out (`<pos>`), and the
  Strong's numbers.
- An entry with several base forms (20 entries, e.g. an adjective also
  used as an adverb) has a lettered part for each (**A.**, **B.**), with
  its own headword form and part of speech.
- "From ἀ- + βάρος": the parts the word is formed from, where given.
- Each meaning is a `<sense n="1">`: its semantic domain and subdomain in
  italics, the Louw-Nida number (`LN 25.43`), the glosses (`<gloss>`), the
  definition (`<def>`), and the comment (`<note type="comment">`). Then the forms it occurs in, if
  only some (`ἀδυνατεῖ`), collocations and antonyms where given, and on a
  line of its own every New Testament reference of the meaning.
- References are compact, as a printed lexicon writes them: the book once,
  the chapter once per run of verses (`Matt 5:43, 44; 6:24; Mark 12:30`).
  Each verse is its own `<ref osisRef>` link, in the Greek New Testament's
  verse numbering. It differs from the KJV's (SWORD's default) only at
  3 John 1:15 (the KJV's 1:14b) and Rev 12:18 (its 13:1a), which a front
  end reading KJV-numbered Bibles won't find. The conf says so in
  `Versification=NRSV`, SWORD's numbering that matches these references (a
  dictionary isn't keyed by verse, so most front ends ignore the field).
  A reference's word position
  is dropped (it counts parts of words, which no SWORD Bible marks) and
  references to the same verse are merged.
- In the text: links to other entries are `<ref target>` (to the entry's
  key), Louw-Nida numbers `LN 6.149` (`<xr type="ln">`), references `<ref osisRef>` (a range
  `Heb 5:11–6:12` as an osisRef range). The letters in square brackets
  after a Greek word (`ἀγάπη[a]`) are Louw and Nida's: which of the word's
  meanings is meant. They are kept as written, and given
  as `n` on the word's element (see Tags).
- Then related words. Notes are footnotes (`<note>`), where the text
  calls them.

The plain-text form of the whole module is `ubsgreek.tei.xml`, one entry
per line; the SWORD files are built from it.

## Tags

Every field has its own TEI element, holding the text a reader sees; where
the field has a code, an attribute holds it (`n` for a number or code taken
from the dictionary, `norm` for a normalized value from `module.toml`'s
tables). Only standard TEI dictionary elements are used, and the text
stays inside them, so SWORD front ends and JSword show it: SWORD 1.9 renders
`orth`, `pos`, `gram`, `gen`, `number`, `usg`, `def`, `etym` as spans and
shows other elements' text; JSword's stylesheet (`html5.xsl`) does the
same, except that it starts a new line after a `form`. SWORD writes an
`etym` in square brackets (`[From ἀ- + βάρος]`).

| Field | Element | Example |
|---|---|---|
| headword | `orth` (the entry's first, no `type`) | `<orth>ἀγαπάω</orth>` |
| alternate headword | `orth type="alt"` | `(also <orth type="alt">…</orth>)` |
| base form of a lettered part | `lbl type="base" n="A"`, then `orth type="base"` | `<lbl type="base" n="A"><hi rend="bold">A.</hi></lbl>` |
| part of speech | `pos norm` (codes from `[part_of_speech]`, see `module.toml`) | `<pos norm="noun.f">feminine noun</pos>` |
| inflection (genitive ending, article) | `form type="inflected"` | `<orth>ἀγάπη</orth>, <form type="inflected">-ης</form>` |
| what the inflected form is | `lbl` before it | `<orth>ἄγω</orth>, <lbl>aor.</lbl> <form type="inflected">ἤγαγον</form>; <lbl>inf.</lbl> …` |
| comment on the inflection | `form type="inflected" n` (code from `[inflection_comment]`) | `(<form type="inflected" n="indecl">indeclinable</form>)` |
| Louw-Nida number of the meaning | `usg type="ln" n` | `<usg type="ln" n="25.43">LN 25.43</usg>` |
| Louw-Nida number in the text | `xr type="ln" n` | `(<xr type="ln" n="25.33">LN 25.33</xr>)` |
| Louw and Nida's letter after a word (which of its meanings) | in the word's element, as `n`: `ref target n`, or `mentioned n` where the word isn't linked | `<ref target="00026" n="a">ἀγάπη[a]</ref>` |
| a form the meaning occurs in | `gram type="form"` (its letter as `n`) | `(<gram type="form" n="a">ἀπωθέομαι[a]</gram>)` |
| Strong's number (one with a homograph letter, UBS's own, is `subtype="ubs"`) | `idno type="strong"` | `<idno type="strong">G0025</idno>` |
| sense, its number and nesting | `sense n` | `<sense n="1">` |
| semantic domain | `usg type="dom" n` (UBS's domain code), subdomain `usg type="subdom" n`, inside the italics | `<hi rend="italic"><usg type="dom" n="025">Attitudes and Emotions</usg> › <usg type="subdom" n="025003">Love, Affection, Compassion</usg></hi>` |
| gloss | one `gloss` per gloss | `<gloss>to love</gloss>; <gloss>to regard with affection</gloss>` |
| definition | `def` | `<def>…</def>` |
| collocations, antonyms | `xr type="colloc"`, `"ant"`, label in `lbl` | `<xr type="colloc"><lbl>Collocations:</lbl> <term>ὁ κόλπος Ἀβραάμ</term></xr>` |
| related words | `xr type="related"`; a word's meaning `gloss` | `<xr type="related"><lbl>Related words:</lbl> <term>ὠθέω</term> ‘<gloss>push</gloss>’</xr>` |
| a word in a related-word list | `ref target` where it is a headword of this module (rule 12), else `term` | `<term>…</term>` |
| what a word is formed from | `etym` | `<etym>From <term>ἀ-</term> + <ref target="00922">βάρος</ref></etym>` |
| verse reference | `ref osisRef` | `<ref osisRef="Matt.5.43">Matt 5:43</ref>` |
| link to another entry | `ref target` (the entry's key) | `<ref target="00026">ἀγάπη</ref>` |
| note | `note n` where it is first called; a later call of the same note `ptr type="note" target`, to the note's `xml:id`; a note nothing calls at the end of the entry | `<note n="1">…</note>` |
| a meaning's comment | `note type="comment"`, no `n` | `<note type="comment">…</note>` |
| a meaning's Scripture references | `xr type="occurrences"` around them | `<xr type="occurrences"><ref osisRef="Matt.5.43">Matt 5:43</ref>, …</xr>` |
| one of several entries under a shared number | `hom n` (its entry key) | `<hom n="SDBG001753">…</hom>` |
| entry's authors | `bibl type="resp"`, each `author` | `<bibl type="resp">Entry by <author>…</author>.</bibl>` |

A comment is a note too (`type="comment"`), apart from the numbered notes, so
a front end can fold it away.

A note is a footnote: SWORD 1.9 front ends and JSword's stylesheet show its
marker, not its text, in a dictionary entry; front ends that render TEI
notes themselves show the text.

UBS has no homograph numbers (every headword is its own) and no occurrence
counts, so the module has none.

## Keys

- `G` and four digits (`G0025`): the entry with that Strong's number. When
  several entries share it (88 numbers, e.g. G1653 ἐλεάω and ἐλεέω), the key
  holds them all, one after another, each in a `<hom>` named by its entry
  key, entries with only that number first.
- `G`, four digits and a letter (`G0095A`): UBS's lettered numbers. UBS
  uses letters for words Strong's has no number of their own for, filed
  next to a nearby number (Ἀδμίν G0095a beside ἀδίκως G0095). A text
  tagged with the plain number may mean either, so the plain key `G0095`
  holds both, the entry numbered exactly G0095 first. This differs from
  BDB, whose OpenScriptures letters split one Strong's word into
  homographs.
- `SDBG` and six digits (`SDBG000025`): every entry, by its UBS number.
  This is how the 110 entries without a Strong's number (the letters β,
  γ…, many names) are found, and where a shared key's entries can be read
  one at a time.

Each entry is stored once, under its first key that is its own: an
unshared Strong's number as five digits (`00025`, the form CrossWire's
Strong's lexicons use), else its lettered or `SDBG` key. Its other keys,
the `G`-prefixed number included, are SWORD links to it, and links
between entries point at the five-digit key too. See the README's note on
linked keys: SWORD 1.9 front ends show the link text instead of the entry.

## Sources

Pinned in `module.toml` by sha256; fetched from its commit URL into
`.cache/sources/` (too large to commit).

| File | From | Contributes |
|---|---|---|
| `UBSGreekNTDic-v1.0-en.JSON` | ubsicap/ubs-open-license, commit 33dcc8c6, `dictionaries/greek/JSON/` | everything |

The repository also has a `v1.1-en` file. It was added in July 2025 and
left behind when UBS updated `v1.0-en` in March 2026 (and deleted the
v1.1 XML); `v1.0-en` is the later English text. It spells the parts of
speech out (`noun, f.`, `prep. (with gen.)`), fills in 1,866 verbs' empty
part of speech, moves two glosses' "(often left untranslated)" into the
comment, corrects "tread on" to "trodden on" (ἀλοάω) and drops the stray
Chinese text v1.1 has. It also lost all the meanings of εἰμί and μήτι,
which v1.1 still has. This module uses `v1.0-en` only.

The lexical-domain files aren't used: each meaning carries its domain
names.

## Merge rules (modules/ubs.py, shared with UBSHebrew)

1. One entry per UBS entry (`MainId`), in key order. Text is written in
   Unicode NFC, as CrossWire's tei2mod stores it (the source mostly isn't).
2. English only: other languages' items are left out; an unknown language
   code stops the build. Every field the merge doesn't know, and every
   field it doesn't render that has a value, stops the build.
3. Strong's numbers from `StrongCodes`, after `module.toml`'s
   `[strong_codes]` corrections; keys as described above.
4. Parts of speech spelled out, with their codes, from `module.toml`'s
   `[part_of_speech]` table; a label missing there stops the build. So
   does an inflection comment missing from `[inflection_comment]`.
5. Inline codes: `{S:}` reference(s), `{L:}` link, `{D:}` Louw-Nida
   number, `{N:}` note call. Any other code, or a stray brace, stops the
   build.
6. A link leads to the entry whose headword it names (after Unicode NFC
   normalization, no-break spaces read as spaces), else to the entry that
   lists it as an alternate headword (3 links), else as `module.toml`'s
   `[link_target]` says. A link none of these resolve stops the build.
7. `module.toml`'s `[[fix]]` corrects the source text before anything
   reads it; a fix that no longer matches exactly once stops the build.
8. References of a meaning: merged by verse, sorted, written compactly,
   each verse linked. Verse 0 (a letter's title, under α, β, γ) is written
   as text ("1 Cor 1 (title)"). A note call attached to a reference
   follows it.
9. A note call whose note doesn't exist is left out; a placeholder note
   (`NEW NOTE en`) is left out. A note is placed where it is first
   called (calls in a note's own references included); a later call
   points to it.
11. Tags as listed above. A word in a related-word or collocation list
    is linked when it is a headword (after the same
    normalization as links), else it is a `<term>`. A single word that is no
    headword as written is also linked to the one entry that lists it as an
    alternate headword, or else to the one whose headword it is without
    accents and breathings; where several entries fit, none is
    chosen: the word stays a `<term>`, listed in FIXES.md. Louw and Nida's letters are taken
    only right after a Greek word or a link; the 3 that stand alone
    ("see [a]", meaning one of the entry's own meanings) stay text.
10. Links to UBS's realia, flora and fauna articles (`LEXLinks`) are left
    out: nothing in the module can open them.
12. A `|` in a comment or a note is a paragraph break (`<lb/>`); anywhere
    else but in a headword ("ἄχρι | ἄχρις") it stops the build.

## Counts

<!-- counts: generated by swordtools.build -->
- entries: 5507
- strong keys: 5494
- shared strong keys: 88
- entries without strongs: 110
- meanings: 9160
- verse links: 106087
- external links left out: 428
- links normalized: 11
- paragraph bars: 513
- related words linked: 7602
<!-- /counts -->

## Source quirks

Every instance, with what the merge does about it: [FIXES.md](FIXES.md).

## License and credits

UBS Dictionary of New Testament Greek, © United Bible Societies, 2023.
Adapted from Semantic Dictionary of Biblical Greek: © United Bible
Societies 2018-2023, which is adapted from Greek-English Lexicon of the
New Testament: Based on Semantic Domains, Eds. J P Louw, Eugene Albert
Nida © United Bible Societies 1988, 1989. References by SIL. Licensed
CC BY-SA 4.0; so is this module, our merge work included. Built by the
Bible Study Time project.
