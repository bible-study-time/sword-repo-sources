# Abbott-Smith's Manual Greek Lexicon, STEPBible edition

STEPBible publishes its brief Greek lexicon as a table (TSV) whose articles
are written in an HTML-like markup meant for its own site. This module
packages it as a SWORD module, so any SWORD reader can open it, and says what
each part of an article is (gloss, sense, reference). It also corrects faults
of the table, such as references opened inside one another ([FIXES.md](FIXES.md)).

A Greek-English lexicon of the New Testament and the Septuagint, keyed by
Strong's number, in SWORD format (`[AbbottSmithSTEP]`, zLD, TEI entries,
`Feature=GreekDef`). CC BY-SA 4.0.

The text is STEPBible's brief Greek lexicon (TBESG, "Translators Brief
lexicon of Extended Strongs for Greek"), made at Tyndale House, Cambridge:
G. Abbott-Smith's *A Manual Greek Lexicon of the New Testament* (1922) with
its abbreviations written out, the Middle Liddell (1889) for words
Abbott-Smith lacks, and STEPBible's own short definitions for the rest.
CrossWire's `AbbottSmith` and `AbbottSmithStrongs` are another edition of
the first of these, without the others and without the extended numbers.

## An entry

Key `04102` (Strong's number, five digits; `G4102` links to it, see the
README's note on linked keys). Shortened:

```xml
<entryFree n="04102"><form><orth>πίστις</orth>, <foreign xml:lang="grc">-εως, ἡ</foreign></form> <lb/><pron>pistis</pron> · <pos norm="G:N-F">feminine noun</pos> <lb/>Strong's <idno type="strong">G4102G</idno> · <gloss>faith</gloss> <lb/>Strong's <idno type="strong">G4102H</idno> · <gloss>faith: faithfulness</gloss> (a meaning of <ref target="04102">πίστις</ref> G4102G) <lb/><sense>…<sense n="1">…<gloss>faith, belief, trust</gloss>…</sense> <bibl>(Abbott-Smith)</bibl></sense></entryFree>
```

- `<form>`: the headword (`<orth>`) with its endings and article as the
  lexicon prints them.
- `<pron>` the transliteration; `<pos>` the part of speech in words, with
  STEPBible's code in `norm`.
- A line for each extended Strong's number STEPBible gives the word: the
  number (`<idno type="strong">`), its `<gloss>`, its relation to another
  number (with a link to that word), and the word itself where it differs
  from the headword.
- The article in `<sense>`, its numbered senses nested inside it
  (`<sense n="1">`), with `<gloss>` for the meanings, `<ref osisRef>` for
  each verse, `<foreign>` for Greek and Hebrew, `<re>` for a note on
  synonyms, and `<bibl>` for an author cited and, at the end, the article's source.
- `<def>`: a definition of STEPBible's own, where it says more than the
  gloss.
- `<hom>`: one of two different articles under one number.

Extra keys, each a link to the entry: `G` and the number (`G4102`,
`G20077`), and every extended number (`G4102H`).

The plain-text form of the whole module is `abbottsmith.tei.xml`, one entry
per line; the SWORD files are built from it.

## Sources

Fetched by the build and checked by sha256 (`module.toml`).

| File | From | Contributes |
|---|---|---|
| `TBESG.txt` | STEPBible/STEPBible-Data, commit 5de0a47f | all of the text |
| `abbott-smith.tei.xml` | translatable-exegetical-tools/Abbott-Smith, commit 8c00cb24 | which words of Abbott-Smith's articles are glosses |

STEPBible asks that its data file not be posted elsewhere, so that its own
copy stays the one that is up to date: it isn't in this repository, and the
module, a changed edition, is not a replacement for it.

## Merge rules (merge.py)

1. One entry per Strong's number, stored under its five digits. Rows of one
   number that share an article give one entry with a line for each
   extended number; rows with different articles (0001, 2424, 2501) give a
   `<hom>` each.
2. The article's opening line, when it starts with the row's own headword,
   is the entry's `<form>`; otherwise the row's headword is, and the opening
   line stays in the article (compounds printed with a hyphen, ἀνα-φέρω, are
   the usual case).
3. A meaning is a `<gloss>` only where a source marks it as one.
   STEPBible's file has one kind of bold for meanings, headings ("Of divine
   love"), Greek forms and quoted phrases. In an Abbott-Smith article the
   words are compared with the public-domain edition of the same entry, and
   what that marks as a gloss is marked here, but for the glosses in its
   etymologies ("(< στέφω, to encircle)"), which are another word's. In a Middle Liddell article
   every bold phrase is a translation, as in the printed book's italics, and
   is marked. Any other bold text stays bold
   (`<hi rend="bold">` in the TEI file, which is so the list of them).
4. Senses are nested by the style of their labels, in the order the styles
   first appear in the entry (I. > 1. > (a) in most, but not all).
5. Each verse is a reference of its own, with its book, chapter and verse
   written out in `osisRef` and the book's usual abbreviation in the text;
   the verses of the source's hidden value and of its printed text must
   agree, or the build stops. A psalm or chapter the Septuagint numbers
   differently keeps both numbers in the text ("Ps 44(45):15") and links to
   the second, the English Bible's.
6. 3rd and 4th Kingdoms, where STEPBible keeps the Septuagint's numbering
   (`3Ki`, `4Ki`), are marked as Septuagint references without a link:
   their chapters and verses differ in places from 1 and 2 Kings.
7. An article that only repeats the gloss is left out.
8. Parts of speech and relations through the tables in `module.toml`; a
   code, relation, book, sense label or tag not known stops the build.

## Counts

<!-- counts: generated by swordtools.build -->
- rows: 11035
- entries: 10847
- lettered numbers: 295
- glosses: 21655
- senses: 9412
- articles from abbott-smith: 5519
- verse references: 48377
- numbers with two articles: 3
- septuagint: 64
- articles from middle liddell: 2303
- articles by stepbible: 552
- article only repeats the gloss: 2476
- classical citations: 36
- glosses not found in the article: 76
- bold text not marked as a gloss: 1225
<!-- /counts -->

## Source quirks

What the merge puts right in STEPBible's file, every instance, and the
articles that name no source: [FIXES.md](FIXES.md).

## License and credits

Creative Commons Attribution-ShareAlike 4.0. STEPBible's data: created by
Tyndale House, Cambridge, and STEPBible.org, CC BY 4.0,
https://STEPBible.github.io/STEPBible-Data. The Middle Liddell articles come
from the Perseus Digital Library's text, which is CC BY-SA, so the module is
too. Abbott-Smith's lexicon and its TEI edition are in the public domain.
Built by the Bible Study Time project, which made the changes listed here;
neither Tyndale House nor STEPBible has reviewed them.
