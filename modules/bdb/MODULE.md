# Brown-Driver-Briggs Hebrew and English Lexicon

BDB is printed by root, so the article on one word sits inside a longer one,
and the open edition of its text follows the print. This module packages that
edition (BibleAquifer's JSON) as a SWORD module that opens at the word itself,
by Strong's number. It also corrects the edition's faults: wrong Strong's
numbers, misread headwords and references, Hebrew letters stored in the wrong
order ([FIXES.md](FIXES.md)).

The full text of Brown, Driver and Briggs, *A Hebrew and English Lexicon of
the Old Testament* (1906), with its Biblical Aramaic part, keyed by Strong's
number, in SWORD format (`[BDB]`, zLD, TEI entries, `Feature=HebrewDef`).
CC BY 4.0 (see License).

The text is BibleAquifer's edition, which descends from Sefaria's
digitization as converted by James Cuénod. BDB is arranged by root: an
article is a root and the words under it, so one Strong's number's word
sits inside a larger article. This module gives each Strong's number its
own key holding just its sub-entries, adds OpenScriptures' lettered
Strong's numbers (H1254a, H1254b, where Strong's one number covers several
BDB words), TWOT numbers, transliterations and one-line glosses, and
corrects the errors of the digitization listed in FIXES.md. The references follow
the Hebrew Bible's verse numbers, as BDB prints them (`Versification=
Leningrad`).

## An entry

Key `H1254A` (Strong's number, four digits, then the OpenScriptures letter
in capitals, as SWORD stores keys), text:

```xml
<entryFree n="H1254A"><hom n="BDB01431.0"><hi rend="bold"><idno type="strong" subtype="openscriptures">H1254a</idno></hi> <pron>bārāʾ</pron> · <gloss>shape</gloss> · TWOT <idno type="twot">278</idno><lb/><lbl type="allCited">†</lbl> <lbl type="homograph" n="1">I.</lbl> <orth><foreign xml:lang="he">בָּרָא</foreign></orth><measure type="occurrences" quantity="53">:53</measure> <hi rend="bold"><pos norm="verb">vb.</pos></hi> <gloss>shape</gloss>, <gloss>create</gloss> (cf. Ar. … <sense><hi rend="bold"><gram type="stem" norm="qal">Qal</gram></hi> … <ref osisRef="Gen.1.1">Gn 1:1</ref> <measure type="more-occurrences" quantity="19">+ 19 t.</measure> …</sense></hom></entryFree>
```

- Each sub-entry is a `<hom>`, `n` its id: the article's and its place in
  it (`BDB00018.1`), the same under every number it is filed under.
- A header line: the key's own Strong's number in bold (lettered where
  OpenScriptures letters it) with the word's transliteration, OpenScriptures'
  one-line gloss and the TWOT number; the sub-entry's other Strong's numbers
  after `also`; and, when it isn't its article's first, `under` and a link
  to the article (`under <ref target="BDB00018">אבה</ref>`). How each field
  is tagged: see Tags below.
- The sub-entry's text as BDB prints it. The number after a headword
  (`בָּרָא:53`) is BDB's count of occurrences. Bible references are
  `<ref osisRef="Gen.1.1">`, links to other articles `<ref
  target="BDB00018">`, Hebrew, Aramaic, Arabic, Syriac, Ethiopic and other
  scripts `<foreign xml:lang="…">`.

Three kinds of key:

- `H` and four digits (`H0001`): every sub-entry that carries that Strong's
  number, separated by a blank line: the one BDB counts most often first
  (H1004: house, 2034 times, before between), then the uncounted, those
  OpenScriptures files under the number before the rest, each in BDB order.
  A number BDB treats as several words (H1254: בָּרָא create, cut down, fat)
  shows them all.
- `H`, four digits and a letter (`H1254A`): only the sub-entries
  OpenScriptures gives that lettered number.
- `BDB` and five digits (`BDB00018`), BibleAquifer's article id: the
  article's sub-entries without a Strong's number in full (roots,
  cross-references such as `אָב v. II. אבה`), and for the others the
  headword and links to their `H` keys. These are the targets of BDB's
  "v." (see) links to a root, or to a word that shares its number with
  others; a link to any other word leads to that word's `H` key.

An `H` key's entry is stored under the number as five digits (`00001`),
and the `H0001` key links to it; links between entries (`<ref
target="00001">`) point at the five-digit key too. See the README's note
on linked keys.

The plain-text form of the whole module is `bdb.tei.xml`, one entry per
line; the SWORD files are built from it.

## Tags

Each field BDB marks has its own TEI element, with its normalized value in
an attribute (merge rules 8 to 10). The text stays inside the elements,
and BDB's bold stays around its labels (`<hi rend="bold"><pos
norm="noun.m">n.m.</pos></hi>`), so SWORD and JSword front ends show the
text as before.

| Field | Element | Example |
|---|---|---|
| sub-entry | `hom n` | `<hom n="BDB00018.1">` |
| Strong's number | `idno type="strong"`, a lettered one with `subtype="openscriptures"` (the letter is its own) | `<idno type="strong" subtype="openscriptures">H1254a</idno>` |
| transliteration | `pron` | `<pron>bārāʾ</pron>` |
| OpenScriptures' one-line gloss | `gloss` in the header line | `<gloss>shape</gloss>` |
| TWOT number | `idno type="twot"` | `TWOT <idno type="twot">278</idno>` |
| the article a sub-entry is under | `xr type="article"` | `<xr type="article">under <ref target="BDB00018">אבה</ref></xr>` |
| all passages cited (BDB's dagger) | `lbl type="allCited"` | `<lbl type="allCited">†</lbl>` |
| homograph number | `lbl type="homograph" n` (several: `n="1 2"`) | `<lbl type="homograph" n="1">I.</lbl>` |
| headword | `orth`, further ones `orth type="alt"` | `<orth><foreign xml:lang="he">בָּרָא</foreign></orth>` |
| occurrence count | `measure type="occurrences" quantity` | `<measure type="occurrences" quantity="53">:53</measure>` |
| count of further occurrences (`+ 19 t.`: 19 times more) | `measure type="more-occurrences" quantity` | `<measure type="more-occurrences" quantity="19">+ 19 t.</measure>` |
| part of speech | `pos norm` (codes below) | `<pos norm="name.m">n.pr.m.</pos>` |
| verb stem | `gram type="stem" norm` (the codes UBSHebrew uses) | `<gram type="stem" norm="hiphil">Hiph.</gram>` |
| verb form | `gram type="verbform" norm` | `<gram type="verbform" norm="infinitive.construct">Inf. cstr.</gram>` |
| gender, number, state (alone) | `gen norm`, `number norm`, `gram type="state" norm` | `<gen norm="f">f.</gen>` |
| other qualifier (alone) | `gram norm` | `<gram norm="coll">coll.</gram>` |
| sense number (nested numbers joined by dots) | `lbl type="sense" n` | `<lbl type="sense" n="2.b">2 b</lbl>` |
| gloss | one `gloss` per gloss: the glosses in bold, and OpenScriptures' glosses found in the text (rule 11) | `<gloss>shut up</gloss>, <gloss>stop up</gloss>` |
| sense and its nesting | `sense` (no `n`), nested: a stem's sense holds its numbered senses, `1` holds `a` (rule 12, best effort) | `<sense><hi rend="bold"><gram type="stem" norm="qal">Qal</gram></hi> … <sense><hi rend="bold"><lbl type="sense" n="1">1.</lbl></hi> …</sense></sense>` |
| other labels | `lbl type n`: `see` (v.), `qere` (Qr), `idem` (id.), `compare` (cf.), `lang n="NH"`, `source n="P"` | `<lbl type="qere">Qr</lbl>` |
| verse reference | `ref osisRef` | `<ref osisRef="Gen.1.1">Gn 1:1</ref>` |
| link to another entry | `ref target` (the entry's key) | `<ref target="BDB00018">אבה</ref>` |

A part-of-speech code is the word class (`noun`, `verb`, `adj`, `adv`,
`prep`, `conj`, `pron`, `part`, `intj`, and `name` for a proper noun),
then what the label adds, in this order: what a name names (`place`,
`gent`, `land`, `mount`, `river`, `god`, `goddess`, `spring`, `city`,
`tribe`, `month`, `rock`, `tree`, `person`), qualifiers (`denom`, `coll`,
`abstr`, `intens`, `indecl`, `num`, `ord`, `verbal`, `quadril`, `dem`,
`int`, `rel`, `indf`, `hypoth`, `acc`, `temp`, `intrans`, `passive`,
`unit`, `epithet`), person (`1`-`3`), gender (`m`, `f`, `mf`, `c`), number
(`sg`, `pl`, `du`), state (`absolute`, `construct`, `emphatic`):
`n.pr.loc.` → `name.place`, `n.f.pl.` → `noun.f.pl`, `pron. 3 pl. masc.` →
`pron.3.m.pl`. A gender BDB brackets as inferred (`n.[m.]`) gets the same
code as a printed one. `module.toml`'s `[bold_label]` has every label.

Not tagged: the etymologies, the glosses OpenScriptures doesn't mark
(and the 739 it marks that aren't found, listed in FIXES.md), and the verb
forms, gender and number printed in italics within a sense. The nesting
of senses is best effort (rule 12). SWORD's XHTML filter starts each
sense on a new line; its HTMLHREF and plain filters show the text as before.

## Sources

Too large to commit: fetched from their commit URLs on first use and
checked by sha256 (`module.toml` has URLs and sums).

| File | From | Contributes |
|---|---|---|
| `aquifer-hebrew-000…022.content.json` | BibleAquifer/BDBHebrewLexicon, commit 09fbdf34, `eng/json/` (CC0) | the Hebrew part's text, and Strong's numbers |
| `aquifer-aramaic-000…022.content.json` | BibleAquifer/BDBAramaicLexicon, commit 7ccfaf4e, `eng/json/` (CC0) | the Aramaic part's text, and Strong's numbers |
| `openscriptures-BrownDriverBriggs.xml` | openscriptures/HebrewLexicon, commit 21c9add1 (CC BY 4.0) | BDB's entries in print order with their headwords, homograph numerals, glosses and links, for pairing; seven entries Aquifer lacks |
| `openscriptures-LexicalIndex.xml` | same commit | Strong's numbers (lettered ones too), TWOT numbers, transliteration and one-line gloss per BDB entry |

## Merge rules (merge.py)

1. Articles: every Aquifer item whose `content_id` is `BDB` and digits,
   sorted by that number (the JSON files aren't in print order). An
   article's sub-entries are its opening paragraph and then each
   `<blockquote>`, numbered from 0 (`BDB00018.1`).
2. Corrections to a sub-entry's HTML, applied before anything else reads
   it: the hand-written ones in `module.toml`'s `[[fix]]`, then those in
   `fixes.toml`, written by the audit (`audit.py`, below) for the errors
   it finds. In each, the first occurrence of `find` becomes `replace`, and
   a fix that no longer matches stops the build. Each says why; all are
   listed in FIXES.md.
3. Hebrew with parenthesised optional letters, split into several spans
   around the parenthesis, is stored in visual order (`רַשְׁתִּי(וֺ)מ` for
   `מ(וֺ)רַשְׁתִּי`); the pieces are put back in reading order as one span.
4. Strong's numbers come from Aquifer's `[Str …]` label (which is then
   dropped from the text): a comma-separated list, ranges (`168–69`)
   expanded. Anything else, a range that runs backwards, or one longer than
   five numbers (the longest genuine one) stops the build.
5. Pairing with OpenScriptures, separately for Hebrew and Aramaic: the two
   editions' headword consonants (points, accents and final forms ignored)
   are aligned in print order; inside each stretch that doesn't align
   exactly, sub-entries are paired by near-identical headwords or a shared
   Strong's number. A lettered number and a TWOT number are taken from the
   paired OpenScriptures entry only where its LexicalIndex gives that same
   Strong's number.
6. Aquifer's HTML becomes TEI: `<i>`, `<b>`, `<sup>` → `<hi rend="italic|bold|super">`;
   script spans → `<foreign xml:lang>` (he, grc, ar, syr, gez, smp, fa);
   Bible references → `<ref osisRef>` holding their text; links to
   articles → `<ref target>`; paragraphs → `<lb/>` between them; HTML
   comments (commented-out markup of the digitization) dropped. A
   reference Aquifer couldn't resolve (`<span class="ref">`) and the
   digitization's leftover tags keep their text as plain text. Any other
   tag or class stops the build.
7. Keys as described above. A link to a key that doesn't exist stops the
   build.
8. A sub-entry's opening is tagged where it has the usual form: BDB's
   dagger (`†`, all passages cited) → `lbl type="allCited"`; homograph
   numerals (`II.`, `I, II.`) → `lbl type="homograph" n="2"` (`n="1 2"`);
   the headword → `orth`, further headwords after a comma → `orth
   type="alt"`; BDB's count (`:53`) → `measure type="occurrences"
   quantity="53"`. A numeral the digitization read as a digit (`1.`,
   `11.` before the headword) is read, and printed, as `I.`, `II.` where
   OpenScriptures' paired entry has that numeral (otherwise it is left
   alone, as a sense number). Numerals are compared with OpenScriptures'
   `entry@mod`; the tag follows Aquifer's text either way, and every
   difference is listed in FIXES.md. An opening of another form is left as it
   is, and listed.
9. Every bold label of the text is split into tokens: each is a label of
   `module.toml`'s `[bold_label]` (`[bold_label_aramaic]` over it in the
   Aramaic part), a misprint of one (`[bold_label_typo]`), a sense number
   (`2`, `b`, `II`, `3b`, also `1 b` nested) or a word of a gloss. A word
   ending in a dot that is none of these, or an unexpected character,
   stops the build. The tokens are tagged inside the bold (see Tags):
   a part of speech with what follows it in one `pos` (`n.pr.m.` →
   `pos norm="name.m"`), stems, verb forms, gender, number, state, sense
   numbers, other labels, glosses. A bare `m` or `f` after a part of
   speech or `[` is a gender (`n.pr.m`, `n.[f]`), a bare letter before a
   word is part of the gloss (`n.f. a cutting`), a digit 1-3 after a
   pronoun its person (`pron. 3 pl.`). Bold text that isn't a label is
   listed in the table with kind `text` and left as it is.
10. The header: Strong's numbers `idno type="strong"`, the TWOT number
    `idno type="twot"`, the link to the article `xr type="article"`; the
    transliteration (`pron`) and one-line gloss (`gloss`) from the row
    OpenScriptures' LexicalIndex has for the paired entry and that number,
    or, where the pairing gives none, the number's only row when it is the
    same word. A cross-reference cut off at the end of a gloss ("Bamah. See
    also") is dropped.
11. Glosses: the `<def>`s of the paired OpenScriptures entry, in order,
    each tagged `gloss` around the same words in Aquifer's text (a whole
    word or phrase, any case, outside a tag and outside a gloss already
    tagged); each is looked for after the last one found. One that is
    already a gloss in bold counts as found; one not found is listed in FIXES.md
    and left untagged.
12. Senses, best effort: nested `sense` elements built from BDB's own stem
    and sense labels (OpenScriptures marks senses in too few entries to be
    the source: 1,988 of the 3,634 sub-entries that print sense numbers).
    A label starts a sense when it stands at the top level of the
    sub-entry as a heading: at the start; after `—`, `;`, `:`, `)`, `†`,
    `?` or "only"; after a full stop that doesn't end `v.`, `cf.`, `sub.`,
    `q.v.`, `id.`; right beside the part of speech, gender, number or
    headword (`n.pr.m. 1.`); beside the stem it follows (`Hiph. 1.`); or
    before a verb form or a meaning (`Pi. overlay: Pf.`), but not after
    what makes it a reference (`cf. Qal 2`, `= 3`, `pass. of Hiph.`). Its
    numbers must continue the order: a stem not seen before in the
    sub-entry (in a list, `only Niph. Hiph.`, the last), or each number
    the first of its kind (`1`, `a`, `I`, `A`) under its parent or the next after its sibling. A stem's sense holds
    the numbered senses after it; numbers nest by kind (roman, capital,
    digit, letter). Any other label (references such as `cf. Qal 2 b`,
    numbers out of order) stays where it is inside the current sense; a
    bold `f.` after a sense `e` is the next sense, not a gender;
    the counts give how many. Of the 3,145 stem sections OpenScriptures
    has, 75 have no section of their own here (their text is there, under
    the stem before), so some nesting is wrong. A sense has no
    `n`: SWORD's plain-text filter would print it before BDB's own
    number; the path is the nesting, and each number is in its `lbl n`.

13. Seven BDB entries that Aquifer's text lacks are added from
    OpenScriptures' BDB (`module.toml`'s `[[added]]`), each after the
    sub-entry it follows in print, under that one's id and a letter
    (`BDB00830.6a`).
    Three verb stems both digitizations leave out (the Piel of כלה, the
    Niphal of נשא, the Hiphil of הס) are put in the same way, as `[[fix]]`,
    marked "[abridged]".
14. A Strong's number OpenScriptures files a sub-entry under and Aquifer
    doesn't is added to it, unless a word of the same article with the same
    consonants has the number already.
15. Verse numbers are those BDB prints, the Hebrew Bible's. Aquifer linked
    some references under the numbers of English Bibles (`Jo 4:14` as Joel
    3:14): where the printed chapter and verse differ from the link's and
    the Hebrew Bible has that verse, the link takes the printed ones; a
    verse printed alone (`4:14, 21`) takes the chapter printed before it.
    References to verses the Hebrew Bible doesn't have are listed in FIXES.md.
16. BDB's `+ 19 t.` (the form occurs 19 times more) → `measure
    type="more-occurrences"`. A bare `+` (and elsewhere) gives no number
    and stays text.
17. Links between entries. One of Aquifer's (to an article) leads to the
    word it names: its consonants, with the homograph numeral printed
    before it, single out one sub-entry, whose number is its alone. One
    only OpenScriptures has is put on the same Hebrew word; else, after
    `v.`, on a word one misread letter away; else on the words that stand
    for it (`id.`, `foregoing`, `p. 34`, `above`). Where a misread letter
    led Aquifer's link to the wrong article, `module.toml`'s `[[link]]`
    gives the right one.
18. Three pieces that Aquifer cut off an article and filed under other
    words' numbers are joined to it again (`module.toml`'s `[[join]]`), and
    one wrong pairing of rule 5 is put right by hand (`[[pair]]`: ראה *see*).
19. The words under one Strong's number stand in this order: BDB's own
    count of occurrences, highest first; then those OpenScriptures files
    under the number, by its letter (a before b); then print order.

## Counts

<!-- counts: generated by swordtools.build -->
- fixes: 198
- entries: 12417
- strongs keys: 8674
- lettered keys: 1130
- article keys: 2613
- sub entries: 11511
- sub entries without strongs: 862
- paired with openscriptures: 11490
- with twot: 6371
- with transliteration: 10182
- with index gloss: 10183
- unresolved references: 754
- stray tags: 4
- paren run count: 682
- headwords: 11453
- homograph numerals: 1876
- occurrence counts: 562
- parts of speech: 9304
- stems: 4224
- sense numbers: 14064
- glosses: 20737
- senses: 15453
- counts of more occurrences: 4526
- links aimed at a word: 549
- links added: 1171
- sense numbers not nested: 2948
<!-- /counts -->

## Source quirks

Every correction, and what the merge found and left as it is: [FIXES.md](FIXES.md).

## The audit (audit.py)

`python3 -m modules.bdb.audit` compares Aquifer's text with OpenScriptures'
BDB and checks both against Strong's dictionary and the OpenScriptures
Hebrew Bible; `AQUIFER_ERRORS.md` describes the method. It writes
`AQUIFER_ERRORS.md`, `OPENSCRIPTURES_ERRORS.md` and `fixes.toml`; `--check`
fails if any of them is stale. Its extra inputs are pinned in
`module.toml`'s `[[audit_sources]]` and fetched like the sources: Strong's
dictionary (`HebrewStrong.xml`, openscriptures/HebrewLexicon 21c9add1),
the Hebrew Bible (`wlc/*.xml`, openscriptures/morphhb 3d15126f), and James
Cuénod's converter with Sefaria's digitization (jcuenod/BDB 96a25009),
which it runs to see which errors predate BibleAquifer. Rerun it when a
source changes, then rebuild. Corrections it can't derive (unreadable
Strong's values, misread ranges, a few headwords) are tables in
`audit.py`; a new case missing from them stops it. It takes about six
minutes and 300 MB.

## License and credits

BDB (1906) is public domain. BibleAquifer's edition is CC0; the lettered
Strong's numbers and TWOT numbers are from the Open Scriptures Hebrew
Lexicon, CC BY 4.0, so the module is distributed under CC BY 4.0. The
merge work and corrections are CC0. Built by the Bible Study Time project.
