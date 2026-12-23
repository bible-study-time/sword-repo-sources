# UBS Dictionary of Biblical Hebrew

The United Bible Societies publish this dictionary as a JSON file, and
CrossWire has no module of it. This module packages it as a SWORD module that
opens by Strong's number. It also corrects faults of the file, such as wrong
Strong's numbers and links that lead nowhere ([FIXES.md](FIXES.md)).

A Hebrew and Aramaic-English dictionary of the Old Testament arranged by
meaning, in SWORD format (`[UBSHebrew]`, zLD, TEI entries,
`Feature=HebrewDef`), keyed by Strong's number. Licensed CC BY-SA 4.0.

It is the United Bible Societies' open edition of the Semantic Dictionary
of Biblical Hebrew (Reinier de Blois and others), version 0.9.3: still in
progress, covering about 99% of the Old Testament's words.

**Version numbers.** The first three numbers are UBS's own version of the
dictionary (0.9.3); the fourth counts this module's revisions of it. 0.9.3.1 is
the first revision of the module made from UBS's 0.9.3. The fourth number
follows a dot, not a hyphen, because SWORD compares versions number by number
between dots and would take 0.9.3-1 for 0.9.3.

## An entry

Key `H0398`, text (references and notes shortened):

```xml
<entryFree n="00398|00399|H0398|H0399|SDBH000372"><orth>אכל</orth> <pos norm="verb">verb</pos> · Strong's <idno type="strong">H0398</idno>, <idno type="strong">A0399</idno><lb/><sense n="1"><hi rend="italic"><usg type="dom" n="002001001025">Ingest</usg></hi> (<gramGrp><pos norm="verb">verb</pos> <gram type="stem" norm="qal">qal</gram></gramGrp>, <gramGrp><pos norm="verb">verb</pos> <gram type="stem" norm="niphal">nif</gram></gramGrp>) <gloss>to eat</gloss>: <def>= action by which someone consumes food; with or without explicit object</def><lb/><xr type="syn"><lbl>Synonyms:</lbl> <ref target="02963">טרף</ref></xr><lb/><xr type="occurrences"><ref osisRef="Gen.2.16">Gen 2:16</ref>, <ref osisRef="Gen.2.17">17</ref>; <ref osisRef="Gen.3.1">3:1</ref>, …</xr></sense>…<lb/><bibl type="resp">Entry by <author>Enio R. Mueller</author>.</bibl></entryFree>
```

- The header line: the headword (`<orth>`), alternate headwords, the part
  of speech spelled out (`<pos>`), and the Strong's numbers as the
  dictionary writes them (`A0399` marks an Aramaic word's number).
- An entry with several base forms (798 entries, e.g. a noun that is also
  a name) has a lettered part for each (**A.**, **B.**) with its part of
  speech.
- Each meaning is a `<sense n="1">`, numbered `1`, `2`, and `2.1`, `2.1.1`
  for the dictionary's indented sub-meanings: its semantic domains in
  italics, the verb stems or forms it occurs in (`verb qal, verb nif`), a
  construction where given (`[v (X) (ל-X)]`), the glosses (`<gloss>`), the
  definition (`<def>`, in the dictionary's notation: `=` the core meaning,
  `►` and `◄` its context, `≈` associations). Then collocations, synonyms
  and antonyms, a place's coordinates (`Location: 31.70, 35.20`), and on a
  line of its own every Old Testament reference of the meaning.
- References are compact, as a printed lexicon writes them: the book once,
  the chapter once per run of verses (`Gen 2:16, 17; 3:1`). Each verse is
  its own `<ref osisRef>` link. **Verse numbers are Hebrew**, the
  dictionary's own: in places they differ from English Bibles (Psalm
  titles count as verse 1; Joel 3–4, Malachi 3–4, and others), so a front
  end showing a KJV-numbered Bible can land a verse off there. The conf
  says so in `Versification=Leningrad`, SWORD's numbering for the
  Westminster Leningrad Codex, which every reference fits (a dictionary
  isn't keyed by verse, so most front ends ignore the field). A
  reference's word position is dropped (no SWORD Bible marks it) and
  references to the same verse are merged.
- In the text: links to other entries are `<ref target>` (to the entry's
  key), references `<ref osisRef>`, the versions a textual note cites
  (`MT`, `LXX`, `NIV`, `NJPS`…) as written, an `<abbr>`
  where the dictionary marks it as one; `module.toml`'s
  `[abbreviation]` lists them all, including 12 the dictionary's README
  doesn't (ABD, ABYD, BCE, BHS, ESV, HOTTP, Hope, KJV, NIDB, OG, TOB,
  Wildberger).
- Then related words and names, cross-references ("See …"), and the
  entry's author. Notes are footnotes (`<note>`) where the text calls
  them (a note on a verse names it); notes nothing calls end the entry.

The plain-text form of the whole module is `ubshebrew.tei.xml`, one entry
per line; the SWORD files are built from it.

## Tags

Every field has its own TEI element, holding the text a reader sees; where
the field has a code, an attribute holds it (`n` for a number or code taken
from the dictionary, `norm` for a normalized value from `module.toml`'s
tables). Only standard TEI dictionary elements are used, and the text
stays inside them, so SWORD front ends and JSword show it: SWORD 1.9 renders
`orth`, `pos`, `gram`, `gen`, `number`, `usg`, `def` as spans and
shows other elements' text; JSword's stylesheet (`html5.xsl`) does the
same.

| Field | Element | Example |
|---|---|---|
| headword | `orth` (the entry's first, no `type`) | `<orth>אכל</orth>` |
| alternate headword | `orth type="alt"` | `(also <orth type="alt">…</orth>)` |
| lettered part (a base form) | `lbl type="base" n="A"` | `<lbl type="base" n="A"><hi rend="bold">A.</hi></lbl>` |
| part of speech | `pos norm` (codes from `[part_of_speech]`, see `module.toml`) | `<pos norm="noun.m">masculine noun</pos>` |
| a meaning's forms: part of speech, verb stem, gender, number, verb form, state | `gramGrp` holding `pos norm`, `gram type="stem" norm`, `gen norm`, `number norm`, `gram type="verbform" norm`, `gram type="state" norm` (each word through `[form_token]`; stem names are the same as BDB's) | `<gramGrp><pos norm="verb">verb</pos> <gram type="stem" norm="piel">pi</gram> <gram type="verbform" norm="participle.active">ptc.act</gram></gramGrp>` |
| construction | `gram type="construction"` | `[<gram type="construction">v X</gram>]` |
| a place's coordinates | `geo` | `Location: <geo>31.70, 35.20</geo>` |
| Strong's number (one with a homograph letter, UBS's own, is `subtype="ubs"`) | `idno type="strong"` | `<idno type="strong">H0398</idno>` |
| sense, its number and nesting | `sense n` (a sub-meaning `2.1` is a `sense` inside sense `2`) | `<sense n="1">` |
| semantic domain | `usg type="dom" n` (UBS's domain code), several separated by semicolons, inside the italics | `<hi rend="italic"><usg type="dom" n="002001001025">Ingest</usg></hi>` |
| gloss | one `gloss` per gloss | `<gloss>to eat</gloss>` |
| definition | `def` | `<def>…</def>` |
| collocations, synonyms, antonyms | `xr type="colloc"`, `"syn"`, `"ant"`, label in `lbl` | `<xr type="syn"><lbl>Synonyms:</lbl> <ref target="02963">טרף</ref></xr>` |
| related words, related names | `xr type="related"`, `"name"` | `<xr type="related"><lbl>Related words:</lbl> <ref target="00009">אֲבֵדָה</ref></xr>` |
| cross-reference ("See …") | `xr type="see"` | `<xr type="see"><lbl>See</lbl> <ref target="00062">אָבֵל בֵּית מַעֲכָה</ref></xr>` |
| a word in a related-word list | `ref target` where it is a headword of this module (rule 12), else `term` | `<term>…</term>` |
| verse reference | `ref osisRef` | `<ref osisRef="Gen.2.16">Gen 2:16</ref>` |
| link to another entry | `ref target` (the entry's key) | `<ref target="02963">טרף</ref>` |
| note | `note n` where it is first called; a later call of the same note `ptr type="note" target`, to the note's `xml:id`; a note nothing calls at the end of the entry | `<note n="1">…</note>` |
| a meaning's comment | `note type="comment"`, no `n` | `<note type="comment">…</note>` |
| a meaning's Scripture references | `xr type="occurrences"` around them | `<xr type="occurrences"><ref osisRef="Gen.2.16">Gen 2:16</ref>, …</xr>` |
| one of several entries under a shared number | `hom n` (its entry key) | `<hom n="SDBH000001">…</hom>` |
| entry's authors | `bibl type="resp"`, each `author` | `<bibl type="resp">Entry by <author>…</author>.</bibl>` |

SWORD's plain-text filter ends a line only after a sense, so there a
sub-meaning follows the last reference of its meaning on the same line
(its HTML filters, which front ends use, start each sense on a new line).

A comment is a note too (`type="comment"`), apart from the numbered notes, so
a front end can fold it away.

A note is a footnote: SWORD 1.9 front ends and JSword's stylesheet show its
marker, not its text, in a dictionary entry; front ends that render TEI
notes themselves show the text.

UBS has no homograph numbers (every headword is its own) and no occurrence
counts, so the module has none.

## Keys

- `H` and four digits (`H0001`): the entry with that Strong's number,
  Hebrew or Aramaic (UBS's `A0399` is key `H0399`). When several entries
  share it, the key holds them all, one after another, entries with only
  that number first (H0001: אָב, then the name אֲבִיעַד, which UBS numbers
  H0001 and H5703), each in a `<hom>` named by its entry key.
- `H`, four digits and a letter (`H2148A`): UBS's lettered numbers. The
  plain key `H2148` holds the entries numbered exactly H2148 first, then
  all the lettered ones. UBS's letters are its own: for the 388
  lettered numbers that also exist in BDB (from OpenScriptures), 52 name a
  different word (H2148a and H2148b are swapped between the two), so the
  same lettered key can mean different words in the two modules.
- `SDBH` and six digits (`SDBH000372`): every entry, by its UBS number.
  This is how the 39 entries without a Strong's key (6 with no code, 26
  with an empty one, 7 compound names) are found.

Each entry is stored once, under its first key that is its own: an
unshared Strong's number as five digits (`00398`, the form CrossWire's
Strong's lexicons use), else its lettered or `SDBH` key. Its other keys,
the `H`-prefixed number included, are SWORD links to it, and links
between entries point at the five-digit key too. See the README's note on
linked keys: SWORD 1.9 front ends show the link text instead of the entry.

## Sources

Pinned in `module.toml` by sha256; fetched from its commit URL into
`.cache/sources/` (too large to commit).

| File | From | Contributes |
|---|---|---|
| `UBSHebrewDic-v0.9.3-en.JSON` | ubsicap/ubs-open-license, commit 33dcc8c6, `dictionaries/hebrew/JSON/` | everything |

The lexical- and contextual-domain files aren't used: each meaning
carries its domain names, and no entry refers to a contextual domain.

## Merge rules (modules/ubs.py, shared with UBSGreek)

1. One entry per UBS entry (`MainId`), in key order. Text is written in
   Unicode NFC, as CrossWire's tei2mod stores it (the source mostly isn't).
2. English only: other languages' items (Portuguese, Chinese…) are left
   out; an unknown language code stops the build. Every field the merge
   doesn't know, and every field it doesn't render that has a value, stops
   the build. A sense marked AI-generated would stop it too (none is).
3. Strong's numbers from `StrongCodes`, after `module.toml`'s
   `[strong_codes]` corrections; keys as described above. A compound code
   (`H0410+H1285`, El-Berith) gives no Strong's key.
4. Parts of speech spelled out, with their codes, from `module.toml`'s
   `[part_of_speech]` table; a label missing there stops the build. Each
   word of a meaning's forms (`verb hif ptc.act`) is tagged through
   `[form_token]`; a word missing there stops the build too.
5. Inline codes: `{S:}` reference, `{L:}` link, `{N:}` note call, `{A:}`
   abbreviation (must be in `[abbreviation]`). Any other code, or a stray
   brace, stops the build. Text stored HTML-escaped is unescaped first.
6. A link leads to the entry whose headword it names (after Unicode NFC
   normalization, no-break spaces read as spaces, direction marks and
   surrounding spaces dropped), else to the entry that lists it as an
   alternate headword, else as `module.toml`'s `[link_target]` says. A link
   none of these resolve stops the build. Links to UBS's other resources
   (`BT-OT`) keep their text.
7. `module.toml`'s `[[fix]]` corrects the source text before anything
   reads it; a fix that no longer matches exactly once stops the build.
8. References of a meaning: merged by verse, sorted, written compactly,
   each verse linked. A 17-digit reference code is read by its book,
   chapter and verse. A note call attached to a reference follows it.
9. A note call whose note doesn't exist is left out; empty and placeholder
   notes (`NEW NOTE`, `NEW NOTE en`) are left out. A note is placed
   where it is first called (calls in a note's own references included);
   a later call points to it.
10. Domains with neither code nor name are left out. Links to UBS's realia,
    flora and fauna articles and to SAHD (`LEXLinks`, `MainLinks`,
    `BaseFormLinks`) are left out: nothing in the module can open them.
11. A sub-meaning indented more than one level below the meaning before
    it is numbered one level below. A sub-meaning's sense is inside its
    meaning's.
12. Tags as listed above. A word in a related-word, synonym, antonym or
    collocation list is linked when it is a headword (after the same
    normalization as links), else it is a `<term>`. A single word that is no
    headword as written is also linked to the one entry that lists it as an
    alternate headword, or else to the one whose headword it is without
    vowel points and accents; where several entries fit, none is
    chosen: the word stays a `<term>`, listed in FIXES.md.

## Counts

<!-- counts: generated by swordtools.build -->
- entries: 7941
- strong keys: 9292
- shared strong keys: 355
- entries without strongs: 39
- meanings: 16573
- verse links: 257821
- external links left out: 6707
- links normalized: 11
- paragraph bars: 0
- related words linked: 14640
<!-- /counts -->

## Source quirks

Every instance, with what the merge does about it: [FIXES.md](FIXES.md).

## License and credits

UBS Dictionary of Biblical Hebrew © United Bible Societies, 2023. Adapted
from Semantic Dictionary of Biblical Hebrew © 2000-2023 United Bible
Societies. Licensed CC BY-SA 4.0; so is this module, our merge work
included. Each entry names its author. Built by the Bible Study Time
project.
