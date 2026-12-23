# OpenScriptures HebrewLexicon: errors found

Errors found in the OpenScriptures Hebrew Lexicon's BDB data while comparing it with
BibleAquifer's BDB (see `AQUIFER_ERRORS.md` for the method), collected so they can be
reported upstream. The module takes TWOT numbers and lettered Strong's numbers from
this data. Written by `audit.py`.

Audited version:

- HebrewLexicon at `21c9add13bc727d3a951361778e97e3ff7afd1ce` (2019-09-02)

Each finding names the entry's `id` in `BrownDriverBriggs.xml`, and where BibleAquifer
has the same entry, for reference.

## Wrong letters in headwords (11)

The `<w>` headword of the entry. "Correct" is BibleAquifer's spelling (in
OpenScriptures' vowel signs), backed by the evidence named.

| Entry | Headword | Correct | Evidence | Aquifer |
|---|---|---|---|---|
| `a.du.ah` | אַמָּם | אַמָּה | Strong's 520; Strong's 521; Strong's 522 | BDB00567/7 |
| `b.bf.af` | בחיחיו | בחיניו | Strong's 971 | BDB01110/5 |
| `e.az.by` | יוֹשָׁפָת | יוֹשָׁפָט | Strong's 3146 | BDB02311/50 |
| `h.fv.ag` | הֶרמוֹנִים | חֶרְמוֹנִים | Strong's 2769 | BDB03452/6 |
| `m.ai.bb` | מַשְׁבִישׁ | מַגְבִּישׁ | Strong's 4019 | BDB04999/17 |
| `m.cm.am` | מָנוֹר | מָנוֹד | Strong's 4493 | BDB05399/11 |
| `o.au.ae` | סִתָה | סִרָה | Strong's 5626 | BDB06504/4 |
| `s.bz.aa` | ומשׂ | קמשׂ | section ק | BDB08605/2 |
| `t.et.ag` | רִשְׁאָתַיִם | רִשְׁעָתַיִם | Bible text | BDB09313/6 |
| `v.fx.ad` | שַׁרְבִֿתט | שַׁרְבַּיט | Strong's 8275 | BDB10332/3 |
| `v.gb.ac` | שֵׁרָשׁ | שֵׁרָה | Strong's 8285 | BDB10341/2 |

## Broken markup (1)

| Entry | Headword | Correct |
|---|---|---|
| `p.dt.ad` | `<w>]עֵת] קָצִין</w>`: two closing brackets | `[עֵת] קָצִין` |

## Wrong Strong's numbers (0)

None confirmed so far. Some of the cases under "Needs review" in `AQUIFER_ERRORS.md`
may turn out to be OpenScriptures errors once checked by hand.

## Not reported

- Entries still marked as unfinished (`status` other than `done`), and the word
  "Arabic" standing in for Arabic script: the project says the BDB transcription is
  a work in progress.
