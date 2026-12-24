# Bible Study Time: sources of the SWORD modules

SWORD modules, built from pinned sources by Python tooling (standard
library only, Python 3.11+). Made for the Bible Study Time app, usable in
any SWORD front end.

## Layout

```
swordtools/            the build tooling
  build.py             python3 -m swordtools.build [module ...] [--check]
  zld.py               SWORD zLD dictionary files (write, and read for tests)
  ztext.py             SWORD zText Bible files, and zCom commentaries (the same)
  versification.py     how many verses each chapter has, by numbering
  conf.py              .conf files
  tei.py               the TEI text a dictionary is built from
  osis.py              the OSIS text a Bible or a commentary is built from
  repo.py              the repository tree in repo/
  publish.py           python3 -m swordtools.publish stable|beta <clone>: one
                       branch of the public repository
                       (github.com/bible-study-time/sword-repo), its modules
                       listed in publish.toml
  publish_sources.py   python3 -m swordtools.publish_sources stable|beta: a
                       branch of the public sources, with only the modules
                       publish.toml lists for it
  extension.py         extension packs: modules that carry files (fonts)
                       for a front end, with no text of their own
  sources.py           the pinned inputs: checked, or fetched and cached
  check_sources.py     python3 -m swordtools.check_sources: has any pinned
                       source changed upstream? (run weekly on GitHub by
                       .github/workflows/check-sources.yml, which opens
                       an issue when one has)
modules/ubs.py         the merge UBSGreek and UBSHebrew share
modules/<module>/      one directory per module
  module.toml          build configuration: conf fields, driver, pinned sources
  MODULE.md            why the module exists and what is in it (its counts
                       are kept up to date by the build)
  FIXES.md             (most modules) what was wrong in the sources and what
                       the build does about it, every instance (the build
                       writes most of the list)
  sources/             the pinned inputs, sha256-checked against module.toml
                       (inputs too large to commit are marked fetch = true
                       and downloaded on first use into .cache/sources/)
  merge.py             sources -> the module's plain-text XML
  audit.py             (some modules) checks the sources for errors: writes
                       the error lists to report upstream and the
                       corrections merge.py applies
  <module>.tei.xml     the module in plain text (committed, diffable; a
                       Bible's is <module>.osis.xml); the SWORD files are
                       built from it
repo/                  the published SWORD repository: mods.d.tar.gz and
                       zip/<Module>.zip (the zip-per-module layout, as
                       AndBible reads it)
tests/                 python3 -m unittest discover -s tests -t .
```

Dictionaries go through TEI (CrossWire's tei2mod input), Bibles through
OSIS (osis2mod's input); a Bible's files hold exactly what osis2mod makes
of its OSIS text (tests/test_ztext.py).

In UBSGreek and UBSHebrew every field of an entry has its own TEI element,
with its normalized value (a code, an OSIS reference or an entry key) in
an attribute where it has one: domains, Louw-Nida numbers, parts of speech,
verb stems, inflections, glosses, nested senses, related words by
relation, notes. A reader can use a field without parsing text. Each
module's MODULE.md lists its tags. Only standard TEI dictionary elements
are used, and the text stays inside them, so SWORD and JSword front ends
show the entry's text; notes are TEI footnotes (`<note>`), which SWORD 1.9
and JSword's own stylesheet show as markers only.

BDB is tagged the same way where its text marks a field: Strong's and TWOT
numbers, the headword, homograph number and occurrence count, and every
bold label (parts of speech, verb stems and forms, sense numbers, glosses
in bold), each through a table in `module.toml`; OpenScriptures' glosses
where they are found in the text; and its senses, nested from BDB's own
numbers as far as they can be ordered (best effort, see its MODULE.md).

## Building

    python3 -m swordtools.build            # rebuild everything, rewrite repo/
    python3 -m swordtools.build --check    # fail if anything committed is stale
    python3 -m unittest discover -s tests -t .

Two tests read the published modules with real front-end libraries and
are skipped where those aren't installed: `tests/test_sword_tools.py`
(SWORD's `mod2imp`) and `tests/test_jsword.py` (JSword, the library of
AndBible; set `JSWORD_CLASSPATHS` to one or more JSword classpaths,
separated by `;`).

Rebuilding an unchanged module leaves every file byte-identical, so a
commit shows exactly what changed: the TEI diff for the content, and new
binaries in repo/.

A module with an `audit.py` (BDB) has its own source check, run when a
source changes, before rebuilding:

    python3 -m modules.bdb.audit            # rewrite the error lists and fixes.toml
    python3 -m modules.bdb.audit --check    # fail if they are stale
    BDB_AUDIT=1 python3 -m unittest tests.test_bdb_audit   # the same, as a test

Its extra inputs are pinned in `module.toml`'s `[[audit_sources]]`, fetched
and checked like the sources. See the module's MODULE.md.

## Adding a module

1. `modules/<name>/sources/`: the inputs; record URL, commit and sha256 in
   `module.toml`'s `[[sources]]` (plus `latest`, the URL of the current
   version, when the update check can't derive it from `url`). An input too
   large to commit gets `fetch = true` instead of a file in `sources/`.
2. `module.toml`: `[module]` (name, conf file, driver, data path, TEI or
   OSIS file name) and `[conf]` (the .conf fields). `in_repo = false` keeps a module
   offered from the public repository only out of `repo/`; its zip is
   written to `.cache/draft/`.
3. `merge.py`: `merge(module_dir, config)` returning the entries
   `[(keys, inner XML)]` and a stats dict (its integer values fill
   MODULE.md's counts block; a `quirks_md` string, if given, fills
   FIXES.md's quirks block). A Bible's returns its verses, `[(osisID, before,
   inner XML)]`, `before` what stands ahead of the verse's own text (a psalm's
   superscription).
4. `MODULE.md`, opening with why the module exists, with a counts block;
   `FIXES.md`, linked from it, for the list of corrections. Then build and
   add tests.

## Linked keys

A dictionary entry is stored once; its other keys are SWORD links,
`@LINK <key>`, the form CrossWire's own converters (`tei2mod`, `imp2ld`)
write. In a zLD module that link is stored in the compressed entry text.
JSword (AndBible and other Java front ends) follows it there; SWORD
1.9.0's C++ library follows a zLD link only where its index holds one, so
front ends built on it (diatheke, Xiphos, BibleTime) show `@LINK 02206`
for a linked key instead of the entry. No zLD layout works in both, so
the modules keep the converters' form, which needs no copies of the data,
until SWORD follows it.

In a Strong's lexicon (`Feature=GreekDef` or `HebrewDef`) the entry is
stored under the bare five-digit number (`02206`), the form CrossWire's
StrongsGreek and StrongsHebrew use, and the `G2206` key, like every other
extra key (G-K numbers, lettered numbers, UBS entry numbers), links to
it; links between entries point at the five-digit key too. The build does
this for every such module (`strongs_number_keys` in `swordtools/tei.py`)
because of how JSword (checked in CrossWire's and AndBible's, 2026) looks
up a Strong's number: it spells the request `G0025` or `00025` depending
on whether the first key its binary search reads (about the middle of the
index) looks like `G1234`, and it does the same to a link's target. With
entries stored under `G0025`, a module whose extra keys outnumber its
Strong's keys found no entry by Strong's number, and a link from `00025`
to `G0025` would loop forever. A five-digit key is never rewritten, so
both spellings now reach the entry. SWORD pads a request to the same two
forms (`25` to `00025`, `G25` to `G0025`); the first finds the entry, the
second the link text.

## Modules

| Module | Type | Version |
|---|---|---|
| [EssentialEnglishFonts](modules/essentialenglishfonts/MODULE.md) | Extension pack: thirteen fonts for English text | 1.1 |
| [CulmusFonts](modules/culmusfonts/MODULE.md) | Extension pack: six Hebrew fonts with cantillation | 1.0 |
| [SBLFonts](modules/sblfonts/MODULE.md) | Extension pack: SBL Hebrew, SBL Greek and SBL BibLit | 1.0 |
| [GFSFonts](modules/gfsfonts/MODULE.md) | Extension pack: Greek Font Society fonts, Doulos SIL and Charis SIL | 1.0 |
| [AbbottSmithSTEP](modules/abbottsmith/MODULE.md) | Abbott-Smith's Greek-English lexicon, STEPBible edition (Strong's); not in `repo/` | 1.0.0 |
| [StrongsGreek](modules/strongsgreek/MODULE.md) | Strong's Greek dictionary (Strong's); not in `repo/` | 2.1.0 |
| [StrongsHebrew](modules/strongshebrew/MODULE.md) | Strong's Hebrew dictionary (Strong's); not in `repo/` | 3.1.0 |
| [BDB](modules/bdb/MODULE.md) | Hebrew and Aramaic-English lexicon (Strong's) | 1.0.2 |
| [Dodson](modules/dodson/MODULE.md) | Greek-English lexicon (Strong's) | 1.0.2 |
| [LSJ](modules/lsjfull/MODULE.md) | Liddell-Scott-Jones Greek-English Lexicon, complete, by headword | 1.1 |
| [UBSGreek](modules/ubsgreek/MODULE.md) | UBS Dictionary of New Testament Greek, by meaning (Strong's) | 1.0.0.1 |
| [UBSHebrew](modules/ubshebrew/MODULE.md) | UBS Dictionary of Biblical Hebrew, by meaning (Strong's) | 0.9.3.1 |
