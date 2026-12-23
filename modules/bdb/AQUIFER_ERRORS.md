# BibleAquifer BDB: errors found

Errors found in BibleAquifer's Brown-Driver-Briggs JSON, the base of the BDB
module, collected so they can be reported upstream. BibleAquifer asks for an
issue in the repository, with fixes made to the JSON files (`eng/json/*.content.json`),
from which its other formats are generated. Errors found in the OpenScriptures data
along the way are in `OPENSCRIPTURES_ERRORS.md`. Written by `audit.py`; the
module corrects these errors with `fixes.toml`.

Audited versions:

- BDBHebrewLexicon at `09fbdf34f82c2e020f772cb578a2bcc0383f5a32` (2026-09-18)
- BDBAramaicLexicon at `7ccfaf4e5cd62763d5481e58d6a2dcfea8527c99` (2026-09-18)

Each finding names the JSON file ("Hebrew 001" is BDBHebrewLexicon's
`eng/json/001.content.json`), the article's `content_id`, and the sub-entry: 0 is the
article's opening paragraph, 1 and up its `<blockquote>` sub-entries in order.

Every wrong Strong's number below, and 7 of the 8 unreadable values, are also in
James Cuénod's HTML edition (jcuenod/BDB at `96a250094944cc439a8f7f7c56812eed90370fd8`), so they come from the
underlying digitization rather than from BibleAquifer's processing. The "Cuénod"
columns say the same for the other errors.

## How they were found

- Aquifer's 11,507 sub-entries were sorted by `content_id` (the JSON files don't keep
  print order) and aligned with the OpenScriptures BDB (`BrownDriverBriggs.xml`) by
  headword consonants; all but 27 were paired.
- Strong's numbers were compared with OpenScriptures' `LexicalIndex.xml`. Where they
  differ, each side was checked against the OpenScriptures Hebrew Bible (morphhb at `3d15126fb1ef74867fc1434be1942e837932691f`,
  `wlc/`): which number is tagged in the verses the entry itself cites. Strong's own
  dictionary (`HebrewStrong.xml`) supplied the headword and language of each number.
  A number counts as wrong only when the verses tag the other number and never this
  one (or at least ten times as often), or when its Strong's headword doesn't match
  and the other's does.
- Headwords were compared by consonants, ignoring ו/י spelling variants and
  parenthesised optional letters. A difference is judged by, in order: the Strong's
  spelling of either side's number, the dictionary section (initial letter) the entry
  is filed under, whether the form occurs in the Bible text, and Aquifer's own article
  title. A headword counts as wrong only when the first witness that distinguishes them
  supports the other spelling, and the two differ by at most two letters.
- Anything less certain is under "Needs review".

## Wrong Strong's numbers (54)

"Verses" counts the cited verses where the OpenScriptures Hebrew Bible tags the
correct number, then Aquifer's number.

| File | Article | Sub | Headword | Aquifer | Correct (Strong's headword) | Verses |
|---|---|---|---|---|---|---|
| `Aramaic 002` | BDB10701 | 0 | חַד | 259 (אֶחָד) | 2298 (חַד) | 15 / 1 |
| `Aramaic 014` | BDB11139 | 5 | מָרֵא | 4576 (מַעְדֵּר) | 4756 (מָרֵא) | 4 / 0 |
| `Aramaic 017` | BDB11283 | 2 | עֲשַב | 6611 (פְּתַחְיָה), 6212 (עֶשֶׂב) | 6211 (עָשׁ) | 4 / 0 |
| `Aramaic 021` | BDB11411 | 2 | שָֽהֲדוּ | 7717 (שָׂהֵד), 7717 (שָׂהֵד), 5707 (עֵד) | 3026 (יְגַר שַׂהֲדוּתָא) | 1 / 0 |
| `Hebrew 001` | BDB00579 | 1 | אֲמֵלָל | 536 (אֻמְלַל) | 537 (אֲמֵלָל) | 1 / 0 |
| `Hebrew 001` | BDB00579 | 2 | אֻמְלַל | 537 (אֲמֵלָל) | 536 (אֻמְלַל) | 1 / 0 |
| `Hebrew 001` | BDB00611 | 0 | אָמֵץ | 541 (אָמַן), 533 (אַמִּיץ) | 553 (אָמַץ) | 62 / 0 |
| `Hebrew 001` | BDB00704 | 8 | מוֺסֵרָה | 4147 (מוֹסֵר) | 4149 (מוֹסֵרָה) | 1 / 0 |
| `Hebrew 001` | BDB00813 | 3 | אַרְיֵה | 744 (אַרְיֵה) | 738 (אֲרִי) | 50 / 0 |
| `Hebrew 002` | BDB00999 | 0 | בָּאַשׁ | 807 (אַשִׁימָא) | 887 (בָּאַשׁ) | 30 / 0 |
| `Hebrew 002` | BDB01339 | 2 | בַּ֫עַל | 1167 (בַּעַל), 1192 (בַּעֲלַת בְּאֵר) | 1168 (בַּעַל) | 4 / 0 |
| `Hebrew 002` | BDB01366 | 2 | תַּבְעֵרָה | 8407 (תִּגְלַת פִּלְאֶסֶר) | 8404 (תַּבְעֵרָה) | 3 / 0 |
| `Hebrew 003` | BDB01855 | 4 | תַּגְמוּל | 1583 (גַּמְלִיאֵל) | 8408 (תַּגְמוּל) | 1 / 0 |
| `Hebrew 003` | BDB01855 | 5 | גַּמְלִיאֵל | 1581 (גָּמָל) | 1583 (גַּמְלִיאֵל) | 5 / 0 |
| `Hebrew 004` | BDB02070 | 2 | דּוּמָה | 1748 (דּוּמָם) | 1746 (דּוּמָה) | 4 / 0 |
| `Hebrew 005` | BDB02454 | 6 | תַּהְפֻּכָה | 5419 (נְתַן־מֶלֶךְ) | 8419 (תַּהְפֻּכָה) | 13 / 0 |
| `Hebrew 007` | BDB02530 | 3 | מִזְבֵּחַ | 4096 (מִדְרָךְ) | 4196 (מִזְבֵּחַ) | 222 / 0 |
| `Hebrew 007` | BDB02586 | 1 | זָרָא | 2114 (זוּר) | 2214 (זָרָא) | 1 / 0 |
| `Hebrew 008` | BDB02983 | 3 | חַטָּאָה | 2402 (חַטָּאָה) | 2403 (חַטָּאָה) | 2 / 0 |
| `Hebrew 009` | BDB03685 | 2 | טַלְמֹן | 2829 (חֶשְׁמוֹן) | 2929 (טַלְמוֹן) | 5 / 0 |
| `Hebrew 010` | BDB03935 | 7 | מוֺלֶ֫דֶת | 4038 (מַגָּל) | 4138 (מוֹלֶדֶת) | 26 / 0 |
| `Hebrew 010` | BDB03994 | 1 | יִסְכָּה | 3253 (יִסְמַכְיָהוּ) | 3252 (יִסְכָּה) | 1 / 0 |
| `Hebrew 010` | BDB04177 | 7 | יָרְקְעָם | 3412 (יַרְמוּת) | 3421 (יׇרְקְעָם) | 1 / 0 |
| `Hebrew 010` | BDB04286 | 14 | מוֺתָר | 3195 (יְטוּר) | 4195 (מוֹתָר) | 4 / 0 |
| `Hebrew 013` | BDB04340 | 3 | מַכְבֵּר | 4345 (מַכְבֵּר) | 4346 (מַכְבָּר) | 1 / 0 |
| `Hebrew 013` | BDB04340 | 4 | מִכְבָּר | 4346 (מַכְבָּר) | 4345 (מַכְבֵּר) | 6 / 0 |
| `Hebrew 013` | BDB04526 | 0 | כֵּן | 4366 (מִכְמְתָת) | 3651 (כֵּן) | 401 / 0 |
| `Hebrew 015` | BDB05075 | 1 | מַהֵר | 4116 (מָהַר) | 4118 (מַהֵר) | 1 / 0 |
| `Hebrew 016` | BDB06102 | 1 | נָא | 4994 (נָא) | 4995 (נָא) | 1 / 0 |
| `Hebrew 016` | BDB06210 | 1 | נַ֫עַר | 5288 (נַעַר) | 5289 (נַעַר) | 1 / 0 |
| `Hebrew 016` | BDB06213 | 1 | נַ֫עַר | 5289 (נַעַר) | 5288 (נַעַר) | 80 / 1 |
| `Hebrew 016` | BDB06362 | 0 | נָשָׁה | 5378 (נָשָׁא) | 5383 (נָשָׁה) | 19 / 1 |
| `Hebrew 017` | BDB06517 | 0 | סָחַר | 5502 (סָחַף) | 5503 (סָחַר) | 35 / 0 |
| `Hebrew 018` | BDB06738 | 3 | עֵיבָל | 5658 (עַבְדוֹן) | 5858 (עֵיבָל) | 2 / 0 |
| `Hebrew 018` | BDB06738 | 4 | עֵיבָל | 5658 (עַבְדוֹן) | 5858 (עֵיבָל) | 3 / 0 |
| `Hebrew 018` | BDB06745 | 12 | עָבוּר | 5666 (עָבָה) | 5668 (עָבוּר) | 43 / 0 |
| `Hebrew 018` | BDB06761 | 0 | עָבַת | 5666 (עָבָה) | 5686 (עָבַת) | 1 / 0 |
| `Hebrew 018` | BDB06761 | 1 | עָבוֺת | 5887 (עֵין תַּפּוּחַ) | 5687 (עָבֹת) | 4 / 0 |
| `Hebrew 018` | BDB06812 | 3 | עֵ֫דֶן | 5729 (עֶדֶן) | 5731 (עֵדֶן) | 2 / 0 |
| `Hebrew 018` | BDB07406 | 0 | עָרַג | 6166 (עֲרָד) | 6165 (עָרַג) | 3 / 0 |
| `Hebrew 011` | BDB08303 | 1 | צֶ֫פַע | 6448 (פָּסַג) | 6848 (צֶפַע) | 1 / 0 |
| `Hebrew 019` | BDB08437 | 1 | קֹ֫דֶשׁ | 6994 (קָטֹן), 6946 (קָדֵשׁ) | 6944 (קֹדֶשׁ) | 250 / 0 |
| `Hebrew 019` | BDB08767 | 2 | קֶ֫סֶת | 7183 (קַשָּׁב) | 7083 (קֶסֶת) | 3 / 0 |
| `Hebrew 012` | BDB08829 | 11 | ראֹשׁ | 7220 (רֹאשׁ) | 7218 (רֹאשׁ) | 3 / 0 |
| `Hebrew 021` | BDB09396 | 1 | שָחִיף | 7624 (שְׁבַח) | 7824 (שָׁחִיף) | 1 / 0 |
| `Hebrew 021` | BDB09927 | 2 | שָׁכוּל | 7909 (שַׁכּוּל) | 7921 (שָׁכֹל) | 1 / 0 |
| `Hebrew 021` | BDB10223 | 1 | שַׁ֫עַר | 8160 (שָׁעָה) | 8180 (שַׁעַר) | 1 / 0 |
| `Hebrew 021` | BDB10376 | 0 | שִׁשֵּׁא | 8339 (שֵׁשְׁבַּצַּר) | 8338 (שָׁשָׁא) | 1 / 0 |
| `Hebrew 021` | BDB10376 | 1 | שֶׁשְׁבַּצַּר | 8329 (שֶׁרֶשׁ) | 8339 (שֵׁשְׁבַּצַּר) | 3 / 0 |
| `Hebrew 022` | BDB10570 | 5 | תִּימָרָה | 8470 (תַּחֲנִי) | 8490 (תִּימָרָה) | 1 / 0 |
| `Hebrew 022` | BDB10582 | 0 | תָּנָה | 3496 (יַתְנִיאֵל) | 8567 (תָּנָה) | 2 / 0 |
| `Hebrew 022` | BDB10584 | 1 | תְּנוּךְ | 8751 (?) | 8571 (תְּנוּךְ) | 8 / 0 |
| `Hebrew 022` | BDB10584 | 3 | תַּנּוּר | 8751 (?) | 8574 (תַּנּוּר) | 21 / 0 |
| `Hebrew 022` | BDB10640 | 13 | תֶּ֫רַח | 8648 (תְּרֵין) | 8646 (תֶּרַח) | 13 / 0 |

## Unreadable Strong's values (8)

| File | Article | Sub | Headword | Aquifer | Problem |
|---|---|---|---|---|---|
| `Hebrew 001` | BDB00850 | 4 | ארנבן | `1835+,3120` | free text ("+", "etc") instead of a list of numbers |
| `Hebrew 004` | BDB02217 | 3 | דַּרְכְּמוֺן | `150,187l` | letter l for the digit 1 (should be 150,1871) |
| `Hebrew 010` | BDB03854 | 2 | יו | `3068,3097, etc` | free text ("+", "etc") instead of a list of numbers |
| `Hebrew 013` | BDB04434 | 0 | כִּי | `3588,3588+,518` | free text ("+", "etc") instead of a list of numbers |
| `Hebrew 013` | BDB04434 | 1 | כִּי עַל כֵּן | `3588+5921+3651` | free text ("+", "etc") instead of a list of numbers |
| `Hebrew 015` | BDB05066 | 1 | מְהוּמָה | `4106–04` | range runs backwards |
| `Aramaic 014` | BDB11100 | 0 | מָא | `3964,410l` | letter l for the digit 1 (should be 3964,4101) |
| `Aramaic 015` | BDB11178 | 0 | נְטַר | `5202,534l,5201` | letter l for the digit 1 (should be 5202,5341,5201) |

## Misread Strong's ranges (5)

Ranges longer than five numbers; every genuine range in Aquifer is five or fewer.

| File | Article | Sub | Headword | Aquifer | Correct | Problem |
|---|---|---|---|---|---|---|
| `Hebrew 015` | BDB05735 | 5 | מַשְׁחִית | `4889,4882–93` | `4889,4892–93` | 4882 (מְשׁוּסָה) for 4892 (מַשְׁחֵת): a range of twelve |
| `Hebrew 019` | BDB08510 | 1 | קוּשָׁיָ֫הוּ | `6984–7029` | `6984,7029` | two numbers (קוּשָׁיָהוּ, and קִישִׁי which the entry equates) joined by a dash: a range of 46 |
| `Hebrew 012` | BDB08962 | 9 | מַת | `7418,7437,7434,7418,1192–7418` | `7418,7437,7434,1192` | 1192 בַּעֲלַת בְּאֵר and 7418 רָמוֹת (Jos 19:8) joined by a dash: a range of 6,227; 7418 also repeated |
| `Hebrew 021` | BDB09871 | 7 | שִׁטִּים | `7851–63` | `7851,63` | two numbers (שִׁטִּים and אָבֵל הַשִּׁטִּים) joined by a dash: a range of 13 |
| `Hebrew 022` | BDB10584 | 4 | תַּנְחוּם | `8751–76` | `8575–76` | 8751 for 8575, the transposition this article has throughout: a range of 26 |

## Wrong letters in headwords (113)

Most are the old Hebrew font's ambiguous letters converted wrongly: ח where the word
has צ (often in roots, "√ of foll."), ה for ח, ך for ח, ר for ו or י, or a stray
letter. "Correct" has the OpenScriptures consonants in Aquifer's pointing, backed by
the evidence named.

Not listed, as not errors: 7 Aramaic headwords where Aquifer has BDB's final ה and
OpenScriptures has the final א of Strong's dictionary, a spelling the Bible text doesn't
have (אִגְּרָה, אַרְכַָה, יְקֵדָה, יַרְכָה, נִפְקָה, נִשְׁמָה, שְׁאֵלָה).

| File | Article | Sub | Aquifer | Correct | Evidence | Cuénod |
|---|---|---|---|---|---|---|
| `Hebrew 002` | BDB01286 | 7 | בֶּן־זוֺהֵת | בֶּן־זוֺחֵת | Strong's 1132 | yes |
| `Hebrew 003` | BDB01789 | 6 | גִּיגַת | גִּינַת | Strong's 1527 | yes |
| `Hebrew 007` | BDB02554 | 1 | זִר | זִו | Strong's 2099 | yes |
| `Hebrew 008` | BDB02902 | 3 | צום | חום | section ח | yes |
| `Hebrew 008` | BDB02921 | 8 | הִירָה | חִירָה | Strong's 2437 | yes |
| `Hebrew 008` | BDB03065 | 4 | מַהֲלוּי | מַחֲלוּי | Strong's 4251 | yes |
| `Hebrew 008` | BDB03360 | 0 | חָצַן | חָצַץ | Strong's 2686 | yes |
| `Hebrew 008` | BDB03368 | 0 | חחר | חצר | Strong's 2691 | yes |
| `Hebrew 008` | BDB03384 | 0 | חחר | חצר | Bible text | yes |
| `Hebrew 008` | BDB03492 | 0 | חרחב | חרצב | Aquifer title | yes |
| `Hebrew 013` | BDB04618 | 1 | פר:כֹּ֫ | כֹּ֫פֶר | Strong's 3724 | yes |
| `Hebrew 015` | BDB05102 | 4 | מרן | מון | Strong's 4327 | yes |
| `Hebrew 015` | BDB05566 | 0 | מחח | מצח | Bible text | yes |
| `Hebrew 015` | BDB05566 | 4 | מְחֻלָה | מְצֻלָה | Strong's 4688 | yes |
| `Hebrew 015` | BDB05575 | 3 | מְחֻקָה | מְצֻקָה | Strong's 4691 | yes |
| `Hebrew 015` | BDB05649 | 6 | מְרָיוֺה | מְרָיוֺת | Strong's 4812 | yes |
| `Hebrew 015` | BDB05671 | 1 | מְרֻחָה | מְרֻצָה | Strong's 4794; Strong's 4835 | yes |
| `Hebrew 015` | BDB05697 | 26 | מִשְׁאֶָלָת | מִשְׁאֶ֫רֶת | Strong's 4863 | yes |
| `Hebrew 016` | BDB06086 | 0 | נָעַץ | נָטַע | Strong's 5193 | yes |
| `Hebrew 016` | BDB06291 | 0 | נחץ | נצץ | Aquifer title | yes |
| `Hebrew 019` | BDB07226 | 0 | [עֵה] | [עֵת] | Strong's 6278 | yes |
| `Hebrew 018` | BDB07410 | 1 | עָרָהע | עָרָה | Strong's 6169 | yes |
| `Hebrew 018` | BDB07418 | 5 | מַּעֲרֶ֫נֶת | מַּעֲרֶ֫כֶת | Strong's 4635 | yes |
| `Hebrew 020` | BDB07571 | 7 | פְּדָהחוּר | פְּדָהצוּר | Strong's 6301 | yes |
| `Hebrew 020` | BDB07626 | 3 | פַּ֫הַד | פַּ֫חַד | Strong's 6344 | yes |
| `Hebrew 020` | BDB07726 | 1 | פַּלָּחוּת | פַּלָּצוּת | Strong's 6427 | yes |
| `Hebrew 020` | BDB07788 | 1 | פִּחְלָה | פִּצְלָה | Strong's 6479 | yes |
| `Hebrew 020` | BDB07790 | 0 | פָּחַם | פָּצַם | Strong's 6480 | yes |
| `Hebrew 020` | BDB07796 | 1 | פְּחִירָה | פְּצִירָה | Strong's 6477 | yes |
| `Hebrew 020` | BDB07876 | 3 | פַּרְחִי | פַּרְצִי | Strong's 6558 | yes |
| `Hebrew 020` | BDB07921 | 8 | פִּתְאֹס | פִּתְאֹם | Strong's 6597 | yes |
| `Hebrew 011` | BDB07982 | 4 | חבב | צבב | section צ | yes |
| `Hebrew 011` | BDB07982 | 6 | חבב | צבב | section צ | yes |
| `Hebrew 011` | BDB07991 | 2 | חבה | צבה | section צ | yes |
| `Hebrew 011` | BDB07991 | 4 | חבה | צבה | section צ | yes |
| `Hebrew 011` | BDB08010 | 2 | חבת | צבת | section צ | yes |
| `Hebrew 011` | BDB08010 | 4 | חדד | צדד | section צ | yes |
| `Hebrew 011` | BDB08034 | 8 | חוא | צוא | section צ | yes |
| `Hebrew 011` | BDB08048 | 10 | חוד | צוד | section צ | yes |
| `Hebrew 011` | BDB08066 | 2 | חול | צול | section צ | yes |
| `Hebrew 011` | BDB08092 | 2 | חור | צור | section צ | yes |
| `Hebrew 011` | BDB08101 | 3 | חור | צור | section צ | yes |
| `Hebrew 011` | BDB08113 | 5 | חצן | צחן | section צ | yes |
| `Hebrew 011` | BDB08120 | 3 | חחר | צחר | section צ | yes |
| `Hebrew 011` | BDB08155 | 1 | חלח | צלח | section צ | yes |
| `Hebrew 011` | BDB08169 | 7 | חלל | צלל | section צ | yes |
| `Hebrew 011` | BDB08169 | 9 | חלם | צלם | section צ | yes |
| `Hebrew 011` | BDB08206 | 3 | חמם | צמם | section צ | yes |
| `Hebrew 011` | BDB08212 | 2 | חמר | צמר | section צ | yes |
| `Hebrew 011` | BDB08225 | 1 | חנן | צנן | section צ | yes |
| `Hebrew 011` | BDB08225 | 5 | חנן | צנן | section צ | yes |
| `Hebrew 011` | BDB08225 | 7 | חנן | צנן | section צ | yes |
| `Hebrew 011` | BDB08225 | 10 | חְנָן | צְנָן | Strong's 6799 | yes |
| `Hebrew 011` | BDB08238 | 4 | חנק | צנק | section צ | yes |
| `Hebrew 011` | BDB08283 | 1 | חִפּוּי | צִפּוּי | Strong's 6826 | yes |
| `Hebrew 011` | BDB08293 | 9 | צָֽפְנַת פַּעְנֵהַ | צָֽפְנַת פַּעְנֵחַ | Strong's 6847 | yes |
| `Hebrew 011` | BDB08312 | 1 | חפר | צפר | section צ | yes |
| `Hebrew 011` | BDB08312 | 4 | חִפֹּרָה | צִפֹּרָה | Strong's 6855 | yes |
| `Hebrew 011` | BDB08312 | 5 | חפר | צפר | section צ | yes |
| `Hebrew 011` | BDB08312 | 7 | חפר | צפר | section צ | yes |
| `Hebrew 011` | BDB08312 | 8 | חִםפֹּ֫רֶן | צִפֹּ֫רֶן | Strong's 6856 | yes |
| `Hebrew 011` | BDB08312 | 9 | חפר | צפר | section צ | yes |
| `Hebrew 011` | BDB08342 | 1 | חרה | צרה | section צ | yes |
| `Hebrew 011` | BDB08347 | 1 | חרח | צרח | section צ | yes |
| `Hebrew 011` | BDB08347 | 6 | חרע | צרע | section צ | yes |
| `Hebrew 011` | BDB08372 | 4 | חרר | צרר | section צ | yes |
| `Hebrew 012` | BDB08933 | 4 | מַרְהֵבָה | מַדְהֵבָה | Strong's 4062 | yes |
| `Hebrew 012` | BDB08958 | 0 | רָרַח | רָוַח | Strong's 7304 | yes |
| `Hebrew 012` | BDB09271 | 0 | רחף | רצף | Bible text | yes |
| `Hebrew 021` | BDB09420 | 5 | שֵׁךְַ | שֵׂחַ | Strong's 7808 | yes |
| `Hebrew 021` | BDB09558 | 4 | ששרֵק | שֹׂרֵק | Strong's 7796 | yes |
| `Hebrew 021` | BDB10128 | 14 | שִׁמְוֺנִי | שִׁמְרֹנִי | Strong's 8117 | yes |
| `Hebrew 021` | BDB10285 | 11 | שֶׁ֫חֶף | שֶׁ֫צֶף | Strong's 8241 | yes |
| `Hebrew 022` | BDB10447 | 2 | תַּחְפֻּכָה | תַּהְפֻּכָה | Strong's 8419 | yes |
| `Hebrew 022` | BDB10458 | 12 | תוקחת | תוקהת | Strong's 8445 | yes |
| `Hebrew 022` | BDB10541 | 3 | תּוֺלָיִ | תּוֺלָעִי | Strong's 8440 | yes |
| `Hebrew 022` | BDB10541 | 6 | מְתַלְּיוֺת | מְתַלְּעוֺת | Bible text | yes |
| `Hebrew 022` | BDB10640 | 12 | תִּרְוָה | תִּרְזָה | Strong's 8645 | yes |
| `Hebrew 022` | BDB10640 | 23 | תַּרְשִׁרשׁ | תַּרְשִׁישׁ | Strong's 8659 | yes |
| `Aramaic 001` | BDB10702 | 1 | אַךְ | אַח | Strong's 252 | yes |
| `Aramaic 003` | BDB10807 | 0 | בְּבָה | בְּנָה | Strong's 1129 | yes |
| `Aramaic 004` | BDB10832 | 4 | דְָֽבְרַיָּא | גְּדָֽבְרַיָּא | section ג | yes |
| `Aramaic 005` | BDB10837 | 0 | דְַד | גְּדַד | Strong's 1414 | yes |
| `Aramaic 004` | BDB10839 | 0 | גֵּרָה | גֵּוָה | Strong's 1467 | yes |
| `Aramaic 005` | BDB10885 | 0 | דְּבַר | דְּכַר | Strong's 1798 | yes |
| `Aramaic 002` | BDB10968 | 2 | תֵלֶם | חֵלֶם | Strong's 2472; Strong's 2493 | yes |
| `Aramaic 002` | BDB10971 | 3 | חֲמָר | חֲמָא | Strong's 2528 | yes |
| `Aramaic 002` | BDB10993 | 0 | חשׁף | חשׁך | Strong's 2822 | yes |
| `Aramaic 010` | BDB11006 | 0 | פְעֵם | טְעֵם | Strong's 2940; Strong's 2941; Strong's 2942 | yes |
| `Aramaic 011` | BDB11015 | 0 | יְדַל | יְדַע | Strong's 3045; Strong's 3046 | yes |
| `Aramaic 011` | BDB11037 | 3 | יְרַךְ | יְרַח | Strong's 3391; Strong's 3393 | yes |
| `Aramaic 012` | BDB11070 | 0 | כְּפַחת | כְּפַת | Strong's 3729 | yes |
| `Aramaic 012` | BDB11070 | 1 | לְּרָא | כְּרָא | Strong's 3735 | yes |
| `Aramaic 012` | BDB11070 | 3 | כָּרוֺו | כָּרוֺז | Strong's 3744 | yes |
| `Aramaic 013` | BDB11093 | 1 | לֵרָי | לֵוָי | Strong's 3878; Strong's 3879 | yes |
| `Aramaic 014` | BDB11101 | 3 | עמגִלָּה | מְגִלָּה | Strong's 4040 | yes |
| `Aramaic 014` | BDB11116 | 1 | מִרשָׁאֵל | מִישָׁאֵל | Strong's 4332; Strong's 4333 | yes |
| `Aramaic 014` | BDB11136 | 2 | מִנְרָן | מִנְיָן | Strong's 4510 | yes |
| `Aramaic 014` | BDB11139 | 9 | טְרַט | מְרַט | Strong's 4803; Strong's 4804 | yes |
| `Aramaic 015` | BDB11155 | 1 | נְבִרא | נְבִיא | Strong's 5029; Strong's 5030 | yes |
| `Aramaic 015` | BDB11178 | 1 | נִרחוֺךְַ | נִיחוֺחַ | Strong's 5207; Strong's 5208 | yes |
| `Aramaic 015` | BDB11182 | 0 | נְסַךְ | נְסַח | Strong's 5255; Strong's 5256 | yes |
| `Aramaic 015` | BDB11187 | 0 | נְכַּק | נְפַּק | Strong's 5312 | yes |
| `Aramaic 015` | BDB11194 | 4 | נִשְׁתְּרָן | נִשְׁתְּוָן | Strong's 5406; Strong's 5407 | yes |
| `Aramaic 016` | BDB11216 | 2 | כַרְבָּל | סַרְבָּל | Strong's 5622 | yes |
| `Aramaic 017` | BDB11286 | 7 | פֶּצָר | פֶּחָר | Strong's 6353 | yes |
| `Aramaic 010` | BDB11308 | 2 | פַּרְסַר | פַּרְסַי | Strong's 6543 | yes |
| `Aramaic 018` | BDB11324 | 2 | צַא | צַד | Strong's 6654; Strong's 6655 | yes |
| `Aramaic 019` | BDB11350 | 4 | פיתרס | קיתרס | Strong's 7030 | yes |
| `Aramaic 019` | BDB11359 | 2 | קְחָת | קְצָת | Strong's 7118 | yes |
| `Aramaic 021` | BDB11411 | 1 | שַגִּרא | שַגִּיא | Strong's 7690 | yes |
| `Aramaic 021` | BDB11427 | 0 | שְׁבַךְ | שְׁבַח | Strong's 7623; Strong's 7624 | yes |
| `Aramaic 022` | BDB11519 | 0 | תְּוַל | תְּקַל | Strong's 8625 | yes |

## Hebrew stored in visual order (682)

Hebrew split into several spans around parenthesised optional letters is stored in
visual order, the pieces as they appear left to right: `<span class="hebrew">רַשְׁתִּי</span>(<span
class="hebrew">וֺ</span>)<span class="hebrew">מ</span>` for מ(וֺ)רַשְׁתִּי. In a left-to-right
paragraph a browser lays the pieces out so that they look right, but the text reads
wrongly when copied, searched, read aloud or shown right to left. The fix is one span
in reading order. 682 of the 682 are also in Cuénod's edition.

Headwords (20):

| File | Article | Sub | Stored | Read as | Cuénod |
|---|---|---|---|---|---|
| `Hebrew 012` | BDB04194 | 0 | רַשְׁתִּי(וֺ)מ | מ(וֺ)רַשְׁתִּי | yes |
| `Hebrew 015` | BDB05516 | 18 | בשֶׁת(י)מְפִ | מְפִ(י)בשֶׁת | yes |
| `Hebrew 018` | BDB06796 | 4 | (וּ)עֲדָיָ֫ה | עֲדָיָ֫ה(וּ) | yes |
| `Hebrew 018` | BDB07529 | 1 | (וּ)עֲתַלְיָ֫ה | עֲתַלְיָ֫ה(וּ) | yes |
| `Hebrew 011` | BDB08293 | 7 | (וּ)צְפַנְיָה | צְפַנְיָה(וּ) | yes |
| `Hebrew 012` | BDB08962 | 9 | מַת(א)רָ | רָ(א)מַת | yes |
| `Hebrew 012` | BDB08962 | 10 | מוֺת(א)רָ | רָ(א)מוֺת | yes |
| `Hebrew 012` | BDB09006 | 8 | (וּ)רְחַבְיָ֫ה | רְחַבְיָ֫ה(וּ) | yes |
| `Hebrew 012` | BDB09120 | 2 | (וּ)יִרְמְיָ֫ה | יִרְמְיָ֫ה(וּ) | yes |
| `Hebrew 006` | BDB09534 | 0 | (וּ)שְרָיָה | שְרָיָה(וּ) | yes |
| `Hebrew 021` | BDB09648 | 2 | (וּ)שְׁבַנְיָה | שְׁבַנְיָה(וּ) | yes |
| `Hebrew 021` | BDB09665 | 2 | ת(וֺ)מִשְׁבְּצ | מִשְׁבְּצ(וֺ)ת | yes |
| `Hebrew 021` | BDB09940 | 4 | (וּ)שְׁכַנְיָ֫ה | שְׁכַנְיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB10001 | 25 | (וּ)שֶׁלֶמְיָה | שֶׁלֶמְיָה(וּ) | yes |
| `Hebrew 021` | BDB10032 | 6 | שׁ(י)שָׁלִ | שָׁלִ(י)שׁ | yes |
| `Hebrew 021` | BDB10098 | 18 | (וּ)שְׁמַעְיָ֫ה | שְׁמַעְיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB10098 | 22 | (וּ)יִשְׁמַעְיָ֫ה | יִשְׁמַעְיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB10128 | 9 | (וּ)שְׁמַרְיָ֫ה | שְׁמַרְיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB10246 | 5 | (וּ)שְׁפַטְיָה | שְׁפַטְיָה(וּ) | yes |
| `Hebrew 022` | BDB10447 | 5 | קַ֫יִן(־)תּוּבַל | תּוּבַל(־)קַ֫יִן | yes |

<details><summary>All of them</summary>

| File | Article | Sub | Stored | Read as | Cuénod |
|---|---|---|---|---|---|
| `Hebrew 001` | BDB00080 | 2 | בֶן צָן(אֲ) | (אֲ)בֶן צָן | yes |
| `Hebrew 001` | BDB00129 | 1 | א(הָ)בְּנֵי | בְּנֵי(הָ)א | yes |
| `Hebrew 001` | BDB00221 | 13 | צענים(ב) | (ב)צענים | yes |
| `Hebrew 001` | BDB00288 | 1 | ז(א)הַלָּ | הַלָּ(א)ז | yes |
| `Hebrew 001` | BDB00291 | 8 | יזַנְיָהוּ(וִ) | (וִ)יזַנְיָהוּ | yes |
| `Hebrew 001` | BDB00291 | 8 | יזַנְיָה(וִ) | (וִ)יזַנְיָה | yes |
| `Hebrew 001` | BDB00317 | 31 | חִיאֵל(אֲ) | (אֲ)חִיאֵל | yes |
| `Hebrew 001` | BDB00361 | 3 | (ל)בֶּן אִישׁ חַיִ | בֶּן אִישׁ חַיִ(ל) | yes |
| `Hebrew 001` | BDB00371 | 6 | אַ(הָ) | (הָ)אַ | yes |
| `Hebrew 001` | BDB00371 | 6 | דּוֺר(הַ) | (הַ)דּוֺר | yes |
| `Hebrew 001` | BDB00371 | 6 | אַחֲרֹנִים(הָ) | (הָ)אַחֲרֹנִים | yes |
| `Hebrew 001` | BDB00399 | 2 | (ו)איך תאמר | איך תאמר(ו) | yes |
| `Hebrew 001` | BDB00416 | 0 | אֹיְבִי(אוֺיְבִי) | (אוֺיְבִי)אֹיְבִי | yes |
| `Hebrew 001` | BDB00473 | 0 | גִּיל(אֱלֵ־י)אֶ־ל | אֶ־ל(אֱלֵ־י)גִּיל | yes |
| `Hebrew 001` | BDB00480 | 3 | אלהים(ה)בני | בני(ה)אלהים | yes |
| `Hebrew 001` | BDB00480 | 3 | נכר(ה)אלהי | אלהי(ה)נכר | yes |
| `Hebrew 001` | BDB00480 | 3 | אלהים(ה)גן | גן(ה)אלהים | yes |
| `Hebrew 001` | BDB00480 | 3 | (ברית)ארון | ארון(ברית) | yes |
| `Hebrew 001` | BDB00548 | 3 | ם(י)אֵלִ | אֵלִ(י)ם | yes |
| `Hebrew 001` | BDB00590 | 2 | (ו)אָמֵן | אָמֵן(ו) | yes |
| `Hebrew 001` | BDB00620 | 0 | אֲמֹר(הַ) | (הַ)אֲמֹר | yes |
| `Hebrew 001` | BDB00678 | 1 | אִשָּׁה(הָ)בַּעַל | בַּעַל(הָ)אִשָּׁה | yes |
| `Hebrew 001` | BDB00825 | 1 | (הַ)אַרְזֵי | אַרְזֵי(הַ) | yes |
| `Hebrew 001` | BDB00879 | 0 | אֵשׁ(הָ)עַמּוּד | עַמּוּד(הָ)אֵשׁ | yes |
| `Hebrew 001` | BDB00879 | 0 | (לְ)הֶעֱבִיר בֵּן בָּאֵשׁ | הֶעֱבִיר בֵּן בָּאֵשׁ(לְ) | yes |
| `Hebrew 001` | BDB00879 | 1 | אשׁתם(מ) | (מ)אשׁתם | yes |
| `Hebrew 001` | BDB00879 | 2 | (הוא)אשׁה | אשׁה(הוא) | yes |
| `Hebrew 001` | BDB00888 | 4 | אַשְׁדּוֺדִים(הָ) | (הָ)אַשְׁדּוֺדִים | yes |
| `Hebrew 001` | BDB00929 | 1 | אִישׁ(הָ) | (הָ)אִישׁ | yes |
| `Hebrew 002` | BDB00979 | 1 | מַיִם(ה)בְּאֵר | בְּאֵר(ה)מַיִם | yes |
| `Hebrew 002` | BDB01007 | 10 | בַּדִּים(הַ)לבושׁ | לבושׁ(הַ)בַּדִּים | yes |
| `Hebrew 002` | BDB01088 | 3 | פָּנִים(ה)בּשֶׁת | בּשֶׁת(ה)פָּנִים | yes |
| `Hebrew 002` | BDB01159 | 0 | בַּ֫יְתָה(ה) | (ה)בַּ֫יְתָה | yes |
| `Hebrew 002` | BDB01220 | 5 | כרי(ב) | (ב)כרי | yes |
| `Hebrew 002` | BDB01241 | 7 | בליעל(ה) | (ה)בליעל | yes |
| `Hebrew 002` | BDB01286 | 0 | הִנֹּם(בני)בֶּ־ן | בֶּ־ן(בני)הִנֹּם | yes |
| `Hebrew 002` | BDB01286 | 0 | יּוֺנָה(הַ)בְּנֵי | בְּנֵי(הַ)יּוֺנָה | yes |
| `Hebrew 002` | BDB01286 | 0 | חַיִל(בני)בֶּ־ן | בֶּ־ן(בני)חַיִל | yes |
| `Hebrew 002` | BDB01286 | 19 | מֶּלֶךְ(הַ)בַּ־ת | בַּ־ת(הַ)מֶּלֶךְ | yes |
| `Hebrew 002` | BDB01332 | 1 | (הֵסֵח)שוּח | שוּח(הֵסֵח) | yes |
| `Hebrew 002` | BDB01366 | 0 | (מישראל)ובערת הרע מקרבך | ובערת הרע מקרבך(מישראל) | yes |
| `Hebrew 002` | BDB01366 | 8 | (וּ)מַעֲשֵיָה | מַעֲשֵיָה(וּ) | yes |
| `Hebrew 002` | BDB01395 | 9 | (ערי)עיר | עיר(ערי) | yes |
| `Hebrew 002` | BDB01416 | 4 | יבק(ה)מַעֲבַר | מַעֲבַר(ה)יבק | yes |
| `Hebrew 002` | BDB01427 | 2 | (מוֺסָרוֺ)נַשְּׁקוּ מוֺסֵרוֺ | נַשְּׁקוּ מוֺסֵרוֺ(מוֺסָרוֺ) | yes |
| `Hebrew 003` | BDB01578 | 5 | גבול(ה) | (ה)גבול | yes |
| `Hebrew 003` | BDB01603 | 4 | גִּבְעָ֫תָה(הַ) | (הַ)גִּבְעָ֫תָה | yes |
| `Hebrew 003` | BDB01615 | 5 | צָבָא(ה) | (ה)צָבָא | yes |
| `Hebrew 003` | BDB01651 | 4 | גָּדֹל(הַ)דָּבָר | דָּבָר(הַ)גָּדֹל | yes |
| `Hebrew 003` | BDB01651 | 4 | אִישׁ גָּדוֺל(הָ) | (הָ)אִישׁ גָּדוֺל | yes |
| `Hebrew 003` | BDB01651 | 4 | גְּדוֺלִים(הַ) | (הַ)גְּדוֺלִים | yes |
| `Hebrew 003` | BDB01651 | 4 | גְּדֹלָיו(כָּ־ל) | (כָּ־ל)גְּדֹלָיו | yes |
| `Hebrew 003` | BDB01651 | 4 | גָּדוֺל(הַ)אֵל | אֵל(הַ)גָּדוֺל | yes |
| `Hebrew 003` | BDB01651 | 4 | מִקָּטֹן וְעַד גָּדוֺל(לְ) | (לְ)מִקָּטֹן וְעַד גָּדוֺל | yes |
| `Hebrew 003` | BDB01651 | 4 | כְּנָפַיִם(הַ)גְּדֹל | גְּדֹל(הַ)כְּנָפַיִם | yes |
| `Hebrew 003` | BDB01734 | 2 | (אַרְיֵה)גּוּר | גּוּר(אַרְיֵה) | yes |
| `Hebrew 003` | BDB01785 | 0 | גִיחו(בְּ) | (בְּ)גִיחו | yes |
| `Hebrew 003` | BDB01843 | 2 | תִּשְׁבֵּה ג(מִ) | (מִ)תִּשְׁבֵּה ג | yes |
| `Hebrew 003` | BDB01847 | 0 | גָּֽלִשׁוּ(שֶׁ) | (שֶׁ)גָּֽלִשׁוּ | yes |
| `Hebrew 003` | BDB01847 | 0 | (הר)מ | מ(הר) | yes |
| `Hebrew 003` | BDB01855 | 0 | רע(ה) | (ה)רע | yes |
| `Hebrew 003` | BDB01896 | 1 | (חֶרֶס)תִּמְנַת־סֶרַח | תִּמְנַת־סֶרַח(חֶרֶס) | yes |
| `Hebrew 003` | BDB01950 | 1 | (וּמִשַּׁמְנָהּ)מִגִּרְשָהּ | מִגִּרְשָהּ(וּמִשַּׁמְנָהּ) | yes |
| `Hebrew 004` | BDB02002 | 0 | ישׁרים(מ) | (מ)ישׁרים | yes |
| `Hebrew 004` | BDB02002 | 0 | (ים)שׁקר | שׁקר(ים) | yes |
| `Hebrew 004` | BDB02002 | 0 | דבר פי(י) | (י)דבר פי | yes |
| `Hebrew 004` | BDB02002 | 0 | (כל)אל | אל(כל) | yes |
| `Hebrew 004` | BDB02002 | 0 | (אֵת הַקּוֺל)שָׁמַע | שָׁמַע(אֵת הַקּוֺל) | yes |
| `Hebrew 004` | BDB02002 | 1 | מֶּלֶח(הַ) | (הַ)מֶּלֶח | yes |
| `Hebrew 004` | BDB02002 | 1 | (היה)אמת | אמת(היה) | yes |
| `Hebrew 004` | BDB02002 | 1 | (לא)דבר | דבר(לא) | yes |
| `Hebrew 004` | BDB02002 | 1 | (ה)שִּׁירָ | שִּׁירָ(ה) | yes |
| `Hebrew 004` | BDB02002 | 1 | (הַ)דִּבְרֵי | דִּבְרֵי(הַ) | yes |
| `Hebrew 004` | BDB02002 | 1 | סֵפֶר(ה) | (ה)סֵפֶר | yes |
| `Hebrew 004` | BDB02002 | 1 | שׁקר(ה) | (ה)שׁקר | yes |
| `Hebrew 004` | BDB02002 | 1 | (י)דבר | דבר(י) | yes |
| `Hebrew 004` | BDB02081 | 3 | (דּוֺר)עֵין־דֹּר | עֵין־דֹּר(דּוֺר) | yes |
| `Hebrew 004` | BDB02109 | 10 | (ים)נשיא | נשיא(ים) | yes |
| `Hebrew 004` | BDB02157 | 0 | (אל)נָתַן דָּם על | נָתַן דָּם על(אל) | yes |
| `Hebrew 004` | BDB02158 | 1 | (אֵשׁ)דְּמוּת כְּמַרְאֵה | דְּמוּת כְּמַרְאֵה(אֵשׁ) | yes |
| `Hebrew 004` | BDB02233 | 0 | אלהים(ה)דרשׁ | דרשׁ(ה)אלהים | yes |
| `Hebrew 005` | BDB02311 | 5 | שׁ להבת יה(א) | (א)שׁ להבת יה | yes |
| `Hebrew 005` | BDB02311 | 6 | הוּא(י) | (י)הוּא | yes |
| `Hebrew 005` | BDB02385 | 0 | הֵיכָל(הַ) | (הַ)הֵיכָל | yes |
| `Hebrew 005` | BDB02401 | 0 | הָֽלְכוּא(הֶ) | (הֶ)הָֽלְכוּא | yes |
| `Hebrew 005` | BDB02401 | 0 | הִתְהַלֵּךְ(לְ) | (לְ)הִתְהַלֵּךְ | yes |
| `Hebrew 005` | BDB02428 | 0 | מִָים הָהֵמָּה(הַ)בַּ | בַּ(הַ)מִָים הָהֵמָּה | yes |
| `Hebrew 005` | BDB02444 | 5 | בֶן־ה(גֵּיא)גֵּי | גֵּי(גֵּיא)בֶן־ה | yes |
| `Hebrew 005` | BDB02487 | 1 | הר(ה) | (ה)הר | yes |
| `Hebrew 007` | BDB02530 | 1 | תּוֺדָה(הַ) | (הַ)תּוֺדָה | yes |
| `Hebrew 007` | BDB02530 | 3 | נחשׁת(ה) | (ה)נחשׁת | yes |
| `Hebrew 007` | BDB02621 | 0 | י(אלהים) | (אלהים)י | yes |
| `Hebrew 007` | BDB02621 | 0 | הַזְכְּיר(ל) | (ל)הַזְכְּיר | yes |
| `Hebrew 007` | BDB02621 | 4 | זְכָרִים(ה) | (ה)זְכָרִים | yes |
| `Hebrew 007` | BDB02621 | 4 | זכרים(ה) | (ה)זכרים | yes |
| `Hebrew 007` | BDB02621 | 4 | רם(כ)אנתַים פאו דַ | אנתַים פאו דַ(כ)רם | yes |
| `Hebrew 007` | BDB02621 | 8 | זכרון(ה)מִנְחַת | מִנְחַת(ה)זכרון | yes |
| `Hebrew 007` | BDB02654 | 0 | אֲזַמְּרָה(וַ) | (וַ)אֲזַמְּרָה | yes |
| `Hebrew 007` | BDB02654 | 1 | (י)זִמְרָתִ | זִמְרָתִ(י) | yes |
| `Hebrew 007` | BDB02675 | 0 | אשׁה(ה) | (ה)אשׁה | yes |
| `Hebrew 007` | BDB02675 | 0 | נות(ו)ז | ז(ו)נות | yes |
| `Hebrew 007` | BDB02675 | 0 | נה(ו)ז | ז(ו)נה | yes |
| `Hebrew 007` | BDB02701 | 1 | (ך)פאת זקנ | פאת זקנ(ך) | yes |
| `Hebrew 007` | BDB02701 | 6 | בֵּן לִזְקֻנָיו(ילדה) | (ילדה)בֵּן לִזְקֻנָיו | yes |
| `Hebrew 007` | BDB02722 | 7 | (י)הַיִּזְרָחִ | הַיִּזְרָחִ(י) | yes |
| `Hebrew 007` | BDB02722 | 9 | שׁמשׁ(ה) | (ה)שׁמשׁ | yes |
| `Hebrew 007` | BDB02735 | 1 | (יך)צֶאֱצָא | צֶאֱצָא(יך) | yes |
| `Hebrew 007` | BDB02748 | 0 | מזבה(ה)על | על(ה)מזבה | yes |
| `Hebrew 007` | BDB02750 | 0 | י(ה)זְרִירוֺ | זְרִירוֺ(ה)י | yes |
| `Hebrew 008` | BDB02818 | 1 | מצות(ה)חג | חג(ה)מצות | yes |
| `Hebrew 008` | BDB02818 | 1 | ף(י)חג האס | חג האס(י)ף | yes |
| `Hebrew 008` | BDB02818 | 1 | ת(ו)חג הסכ | חג הסכ(ו)ת | yes |
| `Hebrew 008` | BDB02825 | 1 | סלע(ה) | (ה)סלע | yes |
| `Hebrew 008` | BDB02889 | 0 | חוּל(לָ) | (לָ)חוּל | yes |
| `Hebrew 008` | BDB02889 | 1 | חול יַמִּים(מ) | (מ)חול יַמִּים | yes |
| `Hebrew 008` | BDB02902 | 1 | ח(הַ)גִּבּוֺר | גִּבּוֺר(הַ)ח | yes |
| `Hebrew 008` | BDB02902 | 1 | ח(הַ)גִּבּוֺרֵי | גִּבּוֺרֵי(הַ)ח | yes |
| `Hebrew 008` | BDB02902 | 1 | חֲיָלִים(הַ) | (הַ)חֲיָלִים | yes |
| `Hebrew 008` | BDB02902 | 1 | ח(הַ)בֶּ־ן | בֶּ־ן(הַ)ח | yes |
| `Hebrew 008` | BDB02902 | 1 | ח(הַ)בְּנֵי | בְּנֵי(הַ)ח | yes |
| `Hebrew 008` | BDB02902 | 6 | ס על(ו)תח | תח(ו)ס על | yes |
| `Hebrew 008` | BDB02917 | 2 | (ך)אֵשֶׁח חיק | אֵשֶׁח חיק(ך) | yes |
| `Hebrew 008` | BDB02946 | 0 | (יס)דבר | דבר(יס) | yes |
| `Hebrew 008` | BDB02946 | 2 | (ים)נבא | נבא(ים) | yes |
| `Hebrew 008` | BDB02946 | 3 | (ים)דבר | דבר(ים) | yes |
| `Hebrew 008` | BDB02946 | 6 | (א)גּי | גּי(א) | yes |
| `Hebrew 008` | BDB02946 | 6 | לַיְלָה(וֺת)חֶזְיוֺנ | חֶזְיוֺנ(וֺת)לַיְלָה | yes |
| `Hebrew 008` | BDB03007 | 1 | (אַתֶּם)האדמה כל־הימים אשׁר הֵם | האדמה כל־הימים אשׁר הֵם(אַתֶּם) | yes |
| `Hebrew 008` | BDB03007 | 1 | חַיִים(ה)אֶרֶץ | אֶרֶץ(ה)חַיִים | yes |
| `Hebrew 008` | BDB03007 | 3 | יער(ב)חיתו | חיתו(ב)יער | yes |
| `Hebrew 008` | BDB03007 | 6 | (רוּחַ)נִשְׁמַת | נִשְׁמַת(רוּחַ) | yes |
| `Hebrew 008` | BDB03007 | 6 | חַיִּים(ה)עֵץ | עֵץ(ה)חַיִּים | yes |
| `Hebrew 008` | BDB03007 | 6 | חַיִּים(ה) | (ה)חַיִּים | yes |
| `Hebrew 008` | BDB03051 | 2 | (י)חלד | חלד(י) | yes |
| `Hebrew 008` | BDB03082 | 3 | (ו)קָרַע לוֺ חַלּוֺנָי | קָרַע לוֺ חַלּוֺנָי(ו) | yes |
| `Hebrew 008` | BDB03279 | 1 | חֶסֶד(הַ)שׁמר הַבְּרִית וְ | שׁמר הַבְּרִית וְ(הַ)חֶסֶד | yes |
| `Hebrew 008` | BDB03286 | 0 | חוסים בו(כל ה)מגן הוא ל | מגן הוא ל(כל ה)חוסים בו | yes |
| `Hebrew 008` | BDB03324 | 0 | (לא)בחר באשׁר | בחר באשׁר(לא) | yes |
| `Hebrew 008` | BDB03324 | 0 | (ים)זבח | זבח(ים) | yes |
| `Hebrew 008` | BDB03366 | 1 | ח(הֶ) | (הֶ)ח | yes |
| `Hebrew 008` | BDB03393 | 1 | (ים)דבר | דבר(ים) | yes |
| `Hebrew 008` | BDB03393 | 2 | (ם)הגוי | הגוי(ם) | yes |
| `Hebrew 008` | BDB03393 | 2 | ח(ו)מצות | מצות(ו)ח | yes |
| `Hebrew 008` | BDB03429 | 2 | אַף(הָ)חֳרִי | חֳרִי(הָ)אַף | yes |
| `Hebrew 008` | BDB03452 | 0 | (י)וְהַחֲרַמְתְּ | וְהַחֲרַמְתְּ(י) | yes |
| `Hebrew 008` | BDB03476 | 1 | (ן)חַרפ | חַרפ(ן) | yes |
| `Hebrew 008` | BDB03536 | 0 | (ה)רע | רע(ה) | yes |
| `Hebrew 008` | BDB03536 | 1 | ד(ו)האפ | האפ(ו)ד | yes |
| `Hebrew 008` | BDB03536 | 8 | (ו)חשׁביה | חשׁביה(ו) | yes |
| `Hebrew 008` | BDB03561 | 1 | מִשְׁפָּט(ה)חשֶׁן | חשֶׁן(ה)מִשְׁפָּט | yes |
| `Hebrew 008` | BDB03571 | 4 | חֵת(־)בְּנוֺת | בְּנוֺת(־)חֵת | yes |
| `Hebrew 008` | BDB03571 | 5 | (ם)הַחִתִּי | הַחִתִּי(ם) | yes |
| `Hebrew 008` | BDB03583 | 3 | ח(־)דֶּרֶח | דֶּרֶח(־)ח | yes |
| `Hebrew 008` | BDB03587 | 0 | (גַּל)גַּן | גַּן(גַּל) | yes |
| `Hebrew 009` | BDB03635 | 0 | (ות)מֵעונ | מֵעונ(ות) | yes |
| `Hebrew 009` | BDB03635 | 0 | ת(ו)מִטּמא | מִטּמא(ו)ת | yes |
| `Hebrew 009` | BDB03640 | 1 | טוב בע(ה) | (ה)טוב בע | yes |
| `Hebrew 009` | BDB03640 | 1 | הטוב(כ) | (כ)הטוב | yes |
| `Hebrew 009` | BDB03640 | 1 | הישׁר בע(כ)ו | ו(כ)הישׁר בע | yes |
| `Hebrew 009` | BDB03640 | 1 | דבר(ה)טוב | טוב(ה)דבר | yes |
| `Hebrew 009` | BDB03640 | 1 | טובה על(ה)יד | יד(ה)טובה על | yes |
| `Hebrew 009` | BDB03640 | 1 | טובה(ה)רוחךָ | רוחךָ(ה)טובה | yes |
| `Hebrew 009` | BDB03640 | 1 | (ים)הטוב | הטוב(ים) | yes |
| `Hebrew 009` | BDB03640 | 1 | (ים)הדבר | הדבר(ים) | yes |
| `Hebrew 009` | BDB03640 | 1 | (ים)טוב | טוב(ים) | yes |
| `Hebrew 009` | BDB03640 | 1 | (ה)טוב | טוב(ה) | yes |
| `Hebrew 009` | BDB03640 | 1 | (ה)דֶּרֶח | דֶּרֶח(ה) | yes |
| `Hebrew 009` | BDB03640 | 2 | ת(ו)ברכ | ברכ(ו)ת | yes |
| `Hebrew 009` | BDB03640 | 4 | (ב)טוּב לב | טוּב לב(ב) | yes |
| `Hebrew 009` | BDB03640 | 5 | ט(ה) | (ה)ט | yes |
| `Hebrew 009` | BDB03688 | 1 | ט(ה)הודיע בין | הודיע בין(ה)ט | yes |
| `Hebrew 009` | BDB03698 | 0 | טֹעֲיָה(כְּ) | (כְּ)טֹעֲיָה | yes |
| `Hebrew 010` | BDB03744 | 0 | (־)יוּבַל | יוּבַל(־) | yes |
| `Hebrew 010` | BDB03744 | 1 | מָיִם(־)יִבְלֵי | יִבְלֵי(־)מָיִם | yes |
| `Hebrew 010` | BDB03744 | 7 | בלים(ו)י | י(ו)בלים | yes |
| `Hebrew 010` | BDB03744 | 7 | (ה)שׁוֺפרוֺת | שׁוֺפרוֺת(ה) | yes |
| `Hebrew 010` | BDB03765 | 0 | יבשׁ(בִּ) | (בִּ)יבשׁ | yes |
| `Hebrew 010` | BDB03765 | 1 | יבֵשִׁים(וִ) | (וִ)יבֵשִׁים | yes |
| `Hebrew 010` | BDB03775 | 1 | יגוֺנְָ(מִ) | (מִ)יגוֺנְָ | yes |
| `Hebrew 010` | BDB03797 | 0 | (וֺ)יַד־יְמִינ | יַד־יְמִינ(וֺ) | yes |
| `Hebrew 010` | BDB03797 | 0 | (וֺ)יַד שְמאֹל | יַד שְמאֹל(וֺ) | yes |
| `Hebrew 010` | BDB03797 | 0 | (יו)ורגל | ורגל(יו) | yes |
| `Hebrew 010` | BDB03797 | 0 | (יו)יד | יד(יו) | yes |
| `Hebrew 010` | BDB03797 | 0 | ם(כ)מִשְׁלַח יד | מִשְׁלַח יד(כ)ם | yes |
| `Hebrew 010` | BDB03797 | 0 | (ים)נשא יד | נשא יד(ים) | yes |
| `Hebrew 010` | BDB03797 | 0 | זְרוֺעַ נְטוּיָה(בִ)יָד חֲזָקָה וּ | יָד חֲזָקָה וּ(בִ)זְרוֺעַ נְטוּיָה | yes |
| `Hebrew 010` | BDB03797 | 0 | (ו)עלי | עלי(ו) | yes |
| `Hebrew 010` | BDB03797 | 0 | (יו)טוֺבָה על | טוֺבָה על(יו) | yes |
| `Hebrew 010` | BDB03797 | 0 | (יו)אלה | אלה(יו) | yes |
| `Hebrew 010` | BDB03797 | 0 | (י)עַל־יד | עַל־יד(י) | yes |
| `Hebrew 010` | BDB03797 | 0 | (היאר)עַל־יַד | עַל־יַד(היאר) | yes |
| `Hebrew 010` | BDB03797 | 0 | (אדום)עַל־יְדֵי | עַל־יְדֵי(אדום) | yes |
| `Hebrew 010` | BDB03809 | 0 | ת(ו)הוד | הוד(ו)ת | yes |
| `Hebrew 010` | BDB03809 | 2 | ת(ה)זבח | זבח(ה)ת | yes |
| `Hebrew 010` | BDB03809 | 2 | (י)זבת זבח | זבת זבח(י) | yes |
| `Hebrew 010` | BDB03809 | 2 | (ם)מבאי | מבאי(ם) | yes |
| `Hebrew 010` | BDB03862 | 0 | (מִלֻּאֵיכֶם)יְמֵי | יְמֵי(מִלֻּאֵיכֶם) | yes |
| `Hebrew 010` | BDB03862 | 0 | אַחֲרִית(ב) | (ב)אַחֲרִית | yes |
| `Hebrew 010` | BDB03862 | 0 | יוֺם מָחָר(בְּ) | (בְּ)יוֺם מָחָר | yes |
| `Hebrew 010` | BDB03862 | 0 | יום(ה)עַד | עַד(ה)יום | yes |
| `Hebrew 010` | BDB03866 | 1 | יוֺנִים(ה)בְּנֵי | בְּנֵי(ה)יוֺנִים | yes |
| `Hebrew 010` | BDB03890 | 8 | (וּ)יְחִזְקִיָּה | יְחִזְקִיָּה(וּ) | yes |
| `Hebrew 010` | BDB03910 | 3 | ייחר(ו) | (ו)ייחר | yes |
| `Hebrew 010` | BDB03918 | 0 | אשׁר דבּרוּ(כל)הֵטִיבוּ | הֵטִיבוּ(כל)אשׁר דבּרוּ | yes |
| `Hebrew 010` | BDB03918 | 0 | נַגֵּן(לְ) | (לְ)נַגֵּן | yes |
| `Hebrew 010` | BDB03931 | 3 | (וּ)יְכָנְיָח | יְכָנְיָח(וּ) | yes |
| `Hebrew 010` | BDB03935 | 0 | (יֹום)יֵלֶד | יֵלֶד(יֹום) | yes |
| `Hebrew 010` | BDB03962 | 1 | (לָלֶכֶת)נטה | נטה(לָלֶכֶת) | yes |
| `Hebrew 010` | BDB03962 | 5 | (ם)יד | יד(ם) | yes |
| `Hebrew 010` | BDB03962 | 5 | (ם)רגל | רגל(ם) | yes |
| `Hebrew 010` | BDB03997 | 0 | (לי)לך | לך(לי) | yes |
| `Hebrew 010` | BDB04000 | 0 | סּוֺר(י)יִ | יִ(י)סּוֺר | yes |
| `Hebrew 010` | BDB04005 | 1 | ע(ה)נְשִיאֵי | נְשִיאֵי(ה)ע | yes |
| `Hebrew 010` | BDB04005 | 2 | (ימי)יוֺם | יוֺם(ימי) | yes |
| `Hebrew 010` | BDB04044 | 1 | עֵצָה(יְ) | (יְ)עֵצָה | yes |
| `Hebrew 010` | BDB04049 | 1 | יער(ה)עֲצֵי | עֲצֵי(ה)יער | yes |
| `Hebrew 010` | BDB04083 | 0 | הִתְיַצֵּב(מֵ) | (מֵ)הִתְיַצֵּב | yes |
| `Hebrew 010` | BDB04094 | 0 | י(ה)כְּלִי | כְּלִי(ה)י | yes |
| `Hebrew 010` | BDB04094 | 1 | (ב)ת לב | ת לב(ב) | yes |
| `Hebrew 010` | BDB04094 | 1 | (ו)יצר מחשׁב | יצר מחשׁב(ו) | yes |
| `Hebrew 010` | BDB04120 | 0 | (־נָא)תִּיקַר | תִּיקַר(־נָא) | yes |
| `Hebrew 010` | BDB04120 | 2 | אִישׁ(הָ) | (הָ)אִישׁ | yes |
| `Hebrew 010` | BDB04130 | 0 | ראו וי(י) | (י)ראו וי | yes |
| `Hebrew 010` | BDB04130 | 0 | (אלהים)מלפני | מלפני(אלהים) | yes |
| `Hebrew 010` | BDB04130 | 0 | אלהים(ה) | (ה)אלהים | yes |
| `Hebrew 010` | BDB04130 | 0 | נוראות(ה) | (ה)נוראות | yes |
| `Hebrew 010` | BDB04130 | 0 | גָּדוֺל(ה) | (ה)גָּדוֺל | yes |
| `Hebrew 010` | BDB04130 | 0 | נוֺרָא(ה)ו | ו(ה)נוֺרָא | yes |
| `Hebrew 010` | BDB04130 | 2 | (ה)רעד | רעד(ה) | yes |
| `Hebrew 010` | BDB04130 | 4 | (ים)גּדול | גּדול(ים) | yes |
| `Hebrew 010` | BDB04130 | 4 | מ(ה) | (ה)מ | yes |
| `Hebrew 010` | BDB04140 | 0 | (אֵשׁ)תֵּ֫רֶד | תֵּ֫רֶד(אֵשׁ) | yes |
| `Hebrew 010` | BDB04140 | 0 | רְדָה(מֵ) | (מֵ)רְדָה | yes |
| `Hebrew 010` | BDB04140 | 0 | יֹּרֶ֫דֶת(הַ) | (הַ)יֹּרֶ֫דֶת | yes |
| `Hebrew 010` | BDB04140 | 0 | תוֺרִדֵנִי(הֲ) | (הֲ)תוֺרִדֵנִי | yes |
| `Hebrew 010` | BDB04140 | 0 | ל(וֺ)שְׁא | שְׁא(וֺ)ל | yes |
| `Hebrew 010` | BDB04144 | 0 | ת(וֺ)לִיר | לִיר(וֺ)ת | yes |
| `Hebrew 010` | BDB04144 | 0 | רִים(וֺ)י | י(וֺ)רִים | yes |
| `Hebrew 010` | BDB04166 | 3 | מוֺת(א)רָ | רָ(א)מוֺת | yes |
| `Hebrew 010` | BDB04186 | 0 | רְשִׁים(וֺ)י | י(וֺ)רְשִׁים | yes |
| `Hebrew 010` | BDB04186 | 0 | יּוֺרֵשׁ(הַ) | (הַ)יּוֺרֵשׁ | yes |
| `Hebrew 010` | BDB04186 | 0 | רֶשׁ(וֺ)וִיּ֫ | וִיּ֫(וֺ)רֶשׁ | yes |
| `Hebrew 012` | BDB04194 | 0 | רַשְׁתִּי(וֺ)מ | מ(וֺ)רַשְׁתִּי | yes |
| `Hebrew 010` | BDB04201 | 0 | שׁב(וֺ)י | י(וֺ)שׁב | yes |
| `Hebrew 010` | BDB04201 | 0 | שֶׁבֶת(וֺ)י | י(וֺ)שֶׁבֶת | yes |
| `Hebrew 010` | BDB04201 | 0 | שָׁבֶת(וֺ)י | י(וֺ)שָׁבֶת | yes |
| `Hebrew 010` | BDB04201 | 0 | שֶׁבֶת֯י(וֺ)י | י(וֺ)שֶׁבֶת֯י | yes |
| `Hebrew 010` | BDB04201 | 0 | (י)לִימִינוֺ | לִימִינוֺ(י) | yes |
| `Hebrew 010` | BDB04201 | 0 | כְּרוּבִים(הַ)ישֵׁב | ישֵׁב(הַ)כְּרוּבִים | yes |
| `Hebrew 010` | BDB04201 | 0 | שַׁבְתִּים(וֺ)וְה | וְה(וֺ)שַׁבְתִּים | yes |
| `Hebrew 010` | BDB04201 | 0 | שִׁיבוּ(וֺ)ה | ה(וֺ)שִׁיבוּ | yes |
| `Hebrew 010` | BDB04201 | 0 | שִׁיב(וֺ)ה | ה(וֺ)שִׁיב | yes |
| `Hebrew 010` | BDB04222 | 1 | יִשַׁי(וְ) | (וְ)יִשַׁי | yes |
| `Hebrew 010` | BDB04222 | 1 | ד(י)דָּוִ | דָּוִ(י)ד | yes |
| `Hebrew 010` | BDB04222 | 3 | (וּ)יִשִּׁיָּה | יִשִּׁיָּה(וּ) | yes |
| `Hebrew 010` | BDB04226 | 4 | (וּ)יִשְׁמַעְיָה | יִשְׁמַעְיָה(וּ) | yes |
| `Hebrew 010` | BDB04238 | 0 | משע(ב) | (ב)משע | yes |
| `Hebrew 010` | BDB04238 | 6 | שׁוּעַ(אֲבִי) | (אֲבִי)שׁוּעַ | yes |
| `Hebrew 010` | BDB04238 | 6 | שׁוּעַ(אֱלִי) | (אֱלִי)שׁוּעַ | yes |
| `Hebrew 010` | BDB04259 | 1 | ישׁר בעיני(ה) | (ה)ישׁר בעיני | yes |
| `Hebrew 010` | BDB04259 | 1 | ישׁר בעיוי(ה)טוב ו | טוב ו(ה)ישׁר בעיוי | yes |
| `Hebrew 010` | BDB04259 | 1 | יָשָׁר(ה) | (ה)יָשָׁר | yes |
| `Hebrew 010` | BDB04259 | 2 | (ו)בישׁר | בישׁר(ו) | yes |
| `Hebrew 010` | BDB04259 | 6 | מ(ב) | (ב)מ | yes |
| `Hebrew 010` | BDB04259 | 7 | (ים)הר | הר(ים) | yes |
| `Hebrew 013` | BDB04318 | 0 | (ב)לב | לב(ב) | yes |
| `Hebrew 013` | BDB04318 | 2 | יֹתֶרֶת(ה) | (ה)יֹתֶרֶת | yes |
| `Hebrew 013` | BDB04318 | 5 | נְכָסִים וְכ(וּ)עשֶׁר | עשֶׁר(וּ)נְכָסִים וְכ | yes |
| `Hebrew 013` | BDB04335 | 2 | ארץ(ה)כִּבְרַת | כִּבְרַת(ה)ארץ | yes |
| `Hebrew 013` | BDB04367 | 1 | בָּמוֺת(הַ) | (הַ)בָּמוֺת | yes |
| `Hebrew 013` | BDB04367 | 1 | כהנים(ה) | (ה)כהנים | yes |
| `Hebrew 013` | BDB04367 | 1 | כהנים(ה) | (ה)כהנים | yes |
| `Hebrew 013` | BDB04367 | 1 | מִשְׁנֶה כֹּהֵן(ה) | (ה)מִשְׁנֶה כֹּהֵן | yes |
| `Hebrew 013` | BDB04431 | 0 | (בָּהּ)יְכַ֫חֶשּׁ | יְכַ֫חֶשּׁ(בָּהּ) | yes |
| `Hebrew 013` | BDB04438 | 1 | (ך)אשׁר ביד | אשׁר ביד(ך) | yes |
| `Hebrew 013` | BDB04452 | 1 | כ(ה)בֵּית | בֵּית(ה)כ | yes |
| `Hebrew 013` | BDB04465 | 9 | (כֵּלָיו)נשֵֹׁא כֵלִים | נשֵֹׁא כֵלִים(כֵּלָיו) | yes |
| `Hebrew 013` | BDB04465 | 9 | שִּׁיר(הַ) | (הַ)שִּׁיר | yes |
| `Hebrew 013` | BDB04465 | 9 | (ליהוה)בִּכְלֵי עֹז | בִּכְלֵי עֹז(ליהוה) | yes |
| `Hebrew 013` | BDB04465 | 9 | יּוֺצֵר(הַ) | (הַ)יּוֺצֵר | yes |
| `Hebrew 013` | BDB04542 | 1 | בָּד(הַ)מִכְנְסֵי | מִכְנְסֵי(הַ)בָּד | yes |
| `Hebrew 013` | BDB04544 | 2 | (־)אֶרֶץ | אֶרֶץ(־) | yes |
| `Hebrew 013` | BDB04544 | 4 | כְּנַעֲנִי(הַ) | (הַ)כְּנַעֲנִי | yes |
| `Hebrew 013` | BDB04544 | 4 | כְּנַעֲנִים(הַ) | (הַ)כְּנַעֲנִים | yes |
| `Hebrew 013` | BDB04544 | 4 | (י)עֲמָלֵקִ | עֲמָלֵקִ(י) | yes |
| `Hebrew 013` | BDB04544 | 5 | כְנַעֲנִיֵּי(לִ) | (לִ)כְנַעֲנִיֵּי | yes |
| `Hebrew 013` | BDB04544 | 5 | כֵן עֲנִיֵּי(לָ) | (לָ)כֵן עֲנִיֵּי | yes |
| `Hebrew 013` | BDB04551 | 1 | צִפּוֺר כָּל־כ(עֵיט) | (עֵיט)צִפּוֺר כָּל־כ | yes |
| `Hebrew 013` | BDB04554 | 1 | (א)כינאר | כינאר(א) | yes |
| `Hebrew 013` | BDB04592 | 1 | כּ(הַ)כִּכַּר | כִּכַּר(הַ)כּ | yes |
| `Hebrew 013` | BDB04596 | 0 | סֵנִי(י)הַכְעִ | הַכְעִ(י)סֵנִי | yes |
| `Hebrew 013` | BDB04596 | 0 | (יו)יד | יד(יו) | yes |
| `Hebrew 013` | BDB04596 | 0 | (י)במעש | במעש(י) | yes |
| `Hebrew 013` | BDB04596 | 0 | (ה)בכל מעש | בכל מעש(ה) | yes |
| `Hebrew 013` | BDB04596 | 0 | (ו)להכעיס | להכעיס(ו) | yes |
| `Hebrew 013` | BDB04596 | 0 | (ה)עשה הרע | עשה הרע(ה) | yes |
| `Hebrew 013` | BDB04596 | 0 | (ים)אשׁר הכעיס כעס | אשׁר הכעיס כעס(ים) | yes |
| `Hebrew 013` | BDB04610 | 0 | כְּפוּפִים(הַ) | (הַ)כְּפוּפִים | yes |
| `Hebrew 013` | BDB04613 | 3 | כ(ה)יוֺם | יוֺם(ה)כ | yes |
| `Hebrew 013` | BDB04658 | 7 | (וּוָן)אַרְגָּמָן | אַרְגָּמָן(וּוָן) | yes |
| `Hebrew 013` | BDB04668 | 1 | (יו)כרע | כרע(יו) | yes |
| `Hebrew 013` | BDB04668 | 1 | (ה)ו | ו(ה) | yes |
| `Hebrew 013` | BDB04668 | 1 | (ו)קרב | קרב(ו) | yes |
| `Hebrew 013` | BDB04679 | 0 | ת(וֺ)כְּרֻת | כְּרֻת(וֺ)ת | yes |
| `Hebrew 013` | BDB04679 | 0 | גּוֺיִם(הַ) | (הַ)גּוֺיִם | yes |
| `Hebrew 013` | BDB04704 | 0 | (ות)עַל־לוּח | עַל־לוּח(ות) | yes |
| `Hebrew 013` | BDB04704 | 0 | (אֶ־ל)ספר וישׁלח | ספר וישׁלח(אֶ־ל) | yes |
| `Hebrew 013` | BDB04704 | 0 | (א)רִבּוֺ | רִבּוֺ(א) | yes |
| `Hebrew 014` | BDB04730 | 0 | (ך)לאהליו | לאהליו(ך) | yes |
| `Hebrew 014` | BDB04730 | 0 | (לנגיד)משׁח למלך | משׁח למלך(לנגיד) | yes |
| `Hebrew 014` | BDB04730 | 0 | (הקים)קום | קום(הקים) | yes |
| `Hebrew 014` | BDB04730 | 0 | (מָה)מִי | מִי(מָה) | yes |
| `Hebrew 014` | BDB04730 | 0 | (הַמַּעְבָּרוֺת)לָכַד הַמַּיִם | לָכַד הַמַּיִם(הַמַּעְבָּרוֺת) | yes |
| `Hebrew 014` | BDB04730 | 0 | (אֵין)יֵשׁ | יֵשׁ(אֵין) | yes |
| `Hebrew 014` | BDB04730 | 0 | (יָמִים)לְקֵץ שָׁנִים | לְקֵץ שָׁנִים(יָמִים) | yes |
| `Hebrew 014` | BDB04730 | 0 | (עֶרֶב)בֹּקֶר | בֹּקֶר(עֶרֶב) | yes |
| `Hebrew 014` | BDB04730 | 0 | (הַ)לִפְנוֺת | לִפְנוֺת(הַ) | yes |
| `Hebrew 014` | BDB04732 | 0 | (הֵמָּה)הֲלאֹ הֵם | הֲלאֹ הֵם(הֵמָּה) | yes |
| `Hebrew 014` | BDB04745 | 1 | אלהים(ה) | (ה)אלהים | yes |
| `Hebrew 014` | BDB04745 | 2 | עֲבֹדָה(הָ) | (הָ)עֲבֹדָה | yes |
| `Hebrew 014` | BDB04760 | 1 | (עִם)שָׁלֵם | שָׁלֵם(עִם) | yes |
| `Hebrew 014` | BDB04760 | 2 | (י)עקּשׁ | עקּשׁ(י) | yes |
| `Hebrew 014` | BDB04760 | 2 | רוּת לֵב(י)שְׁרִ | שְׁרִ(י)רוּת לֵב | yes |
| `Hebrew 014` | BDB04836 | 5 | (־)בְּנֵי | בְּנֵי(־) | yes |
| `Hebrew 014` | BDB04836 | 5 | (־)בְּנֵי | בְּנֵי(־) | yes |
| `Hebrew 014` | BDB04870 | 3 | מ(ה)כְּלֵי | כְּלֵי(ה)מ | yes |
| `Hebrew 014` | BDB04874 | 1 | פָּנִים(הַ) | (הַ)פָּנִים | yes |
| `Hebrew 014` | BDB04874 | 1 | בִּכֻּרִים(הַ) | (הַ)בִּכֻּרִים | yes |
| `Hebrew 014` | BDB04887 | 3 | ללה(ב) | (ב)ללה | yes |
| `Hebrew 015` | BDB04977 | 0 | ת(וֺ)מֵא | מֵא(וֺ)ת | yes |
| `Hebrew 015` | BDB04977 | 0 | מּ(הַ)שָרֵי | שָרֵי(הַ)מּ | yes |
| `Hebrew 015` | BDB05140 | 4 | מוֺתָן(לְ) | (לְ)מוֺתָן | yes |
| `Hebrew 015` | BDB05175 | 0 | מֹחוֺת(לְ) | (לְ)מֹחוֺת | yes |
| `Hebrew 015` | BDB05176 | 1 | מחיו(מ) | (מ)מחיו | yes |
| `Hebrew 015` | BDB05185 | 21 | (ו)חלק | חלק(ו) | yes |
| `Hebrew 015` | BDB05242 | 0 | ם(י)מֵי נִמְרִ | מֵי נִמְרִ(י)ם | yes |
| `Hebrew 015` | BDB05399 | 5 | (הַּ)מְנָתוֺ | מְנָתוֺ(הַּ) | yes |
| `Hebrew 015` | BDB05415 | 1 | עֲלוֺת הַ֫מִּנְחָה(לַ) | (לַ)עֲלוֺת הַ֫מִּנְחָה | yes |
| `Hebrew 015` | BDB05478 | 10 | נָה(וֺ)מְע | מְע(וֺ)נָה | yes |
| `Hebrew 015` | BDB05516 | 18 | בשֶׁת(י)מְפִ | מְפִ(י)בשֶׁת | yes |
| `Hebrew 015` | BDB05575 | 1 | מ(ה)חג | חג(ה)מ | yes |
| `Hebrew 015` | BDB05580 | 1 | (ה)יָדַד מצרימ | יָדַד מצרימ(ה) | yes |
| `Hebrew 015` | BDB05580 | 1 | (ארץ)עָלָה מִ־ן | עָלָה מִ־ן(ארץ) | yes |
| `Hebrew 015` | BDB05580 | 1 | (ארץ)מִ־ן | מִ־ן(ארץ) | yes |
| `Hebrew 015` | BDB05633 | 0 | (את)מרה | מרה(את) | yes |
| `Hebrew 015` | BDB05633 | 1 | מרי(ה)בית | בית(ה)מרי | yes |
| `Hebrew 015` | BDB05747 | 2 | ך(י)מושׁ | מושׁ(י)ך | yes |
| `Hebrew 015` | BDB05758 | 5 | מוֺת(י)מְשִׁלֵּ | מְשִׁלֵּ(י)מוֺת | yes |
| `Hebrew 015` | BDB05758 | 5 | (וּ)מְשֶׁלֶמְיָה | מְשֶׁלֶמְיָה(וּ) | yes |
| `Hebrew 015` | BDB05789 | 0 | הַנָּשִׁים(וְ) | (וְ)הַנָּשִׁים | yes |
| `Hebrew 015` | BDB05802 | 3 | (וּ)מַתַּנְיָה | מַתַּנְיָה(וּ) | yes |
| `Hebrew 015` | BDB05806 | 7 | (וּ)מַתִּתְיָה | מַתִּתְיָה(וּ) | yes |
| `Hebrew 016` | BDB05822 | 1 | צְבָאוֺת(הַ) | (הַ)צְבָאוֺת | yes |
| `Hebrew 016` | BDB05835 | 1 | (ו)עבדי | עבדי(ו) | yes |
| `Hebrew 016` | BDB05872 | 1 | (כל)נגד | נגד(כל) | yes |
| `Hebrew 016` | BDB05903 | 2 | נִּדָּה(הַ)מֵי | מֵי(הַ)נִּדָּה | yes |
| `Hebrew 016` | BDB05923 | 0 | (ה)ויפנ | ויפנ(ה) | yes |
| `Hebrew 016` | BDB05923 | 4 | הִי(נְ) | (נְ)הִי | yes |
| `Hebrew 016` | BDB05936 | 1 | ת(וֺ)נְהָר | נְהָר(וֺ)ת | yes |
| `Hebrew 016` | BDB05957 | 4 | מִּדְבָּר(הַ)נְאוֺת | נְאוֺת(הַ)מִּדְבָּר | yes |
| `Hebrew 016` | BDB05985 | 1 | בִּן־נוּן(יְהוֺשֻׁעַ) | (יְהוֺשֻׁעַ)בִּן־נוּן | yes |
| `Hebrew 016` | BDB06038 | 6 | (ו)נחמיה | נחמיה(ו) | yes |
| `Hebrew 016` | BDB06058 | 1 | נְּחשֶׁת(הַ) | (הַ)נְּחשֶׁת | yes |
| `Hebrew 016` | BDB06139 | 2 | נֵּכָר(הַ) | (הַ)נֵּכָר | yes |
| `Hebrew 016` | BDB06139 | 2 | נֵּכָר(הַ)בֶּ־ן | בֶּ־ן(הַ)נֵּכָר | yes |
| `Hebrew 016` | BDB06139 | 2 | נ(ה)בְּנֵי | בְּנֵי(ה)נ | yes |
| `Hebrew 016` | BDB06187 | 3 | מַנ(וּ)דַּלְתֹתָיו | דַּלְתֹתָיו(וּ)מַנ | yes |
| `Hebrew 016` | BDB06228 | 0 | פַ֫חַת(לָ) | (לָ)פַ֫חַת | yes |
| `Hebrew 016` | BDB06250 | 1 | אדם(ה)נפשׁ | נפשׁ(ה)אדם | yes |
| `Hebrew 016` | BDB06270 | 1 | (אֶ־ת)וְ | וְ(אֶ־ת) | yes |
| `Hebrew 016` | BDB06277 | 0 | דוד(ל) | (ל)דוד | yes |
| `Hebrew 016` | BDB06277 | 0 | אסף(ל) | (ל)אסף | yes |
| `Hebrew 016` | BDB06277 | 0 | בני קרח(ל) | (ל)בני קרח | yes |
| `Hebrew 016` | BDB06324 | 0 | פִים(י)מַקִּ | מַקִּ(י)פִים | yes |
| `Hebrew 016` | BDB06337 | 12 | שֵּתוֺ(מִ) | (מִ)שֵּתוֺ | yes |
| `Hebrew 017` | BDB06555 | 1 | מ(חַ) | (חַ)מ | yes |
| `Hebrew 017` | BDB06580 | 4 | (ות)מִסְעָד | מִסְעָד(ות) | yes |
| `Hebrew 017` | BDB06589 | 1 | רִמּוֺן(הָ) | (הָ)רִמּוֺן | yes |
| `Hebrew 017` | BDB06604 | 1 | סַּמִּים(הַ) | (הַ)סַּמִּים | yes |
| `Hebrew 017` | BDB06607 | 15 | (י)ססמ | ססמ(י) | yes |
| `Hebrew 017` | BDB06665 | 0 | (הַ)יָדַע | יָדַע(הַ) | yes |
| `Hebrew 018` | BDB06712 | 0 | (י)עֹבְדֵ | עֹבְדֵ(י) | yes |
| `Hebrew 018` | BDB06712 | 0 | (ים)הבעל | הבעל(ים) | yes |
| `Hebrew 018` | BDB06712 | 0 | גִּלּוּלִים(הַ) | (הַ)גִּלּוּלִים | yes |
| `Hebrew 018` | BDB06712 | 0 | (ים)פסיל | פסיל(ים) | yes |
| `Hebrew 018` | BDB06712 | 0 | אל(על) | (על)אל | yes |
| `Hebrew 018` | BDB06712 | 1 | (ארץ)ב | ב(ארץ) | yes |
| `Hebrew 018` | BDB06712 | 10 | (ה)כבד | כבד(ה) | yes |
| `Hebrew 018` | BDB06712 | 10 | מִשְׁכָּן(ה) | (ה)מִשְׁכָּן | yes |
| `Hebrew 018` | BDB06712 | 10 | אלהים(ה) | (ה)אלהים | yes |
| `Hebrew 018` | BDB06761 | 2 | עֲבֹתֹת(הָ)שְׁתֵּי | שְׁתֵּי(הָ)עֲבֹתֹת | yes |
| `Hebrew 018` | BDB06761 | 2 | בֵּין עֲבֹתִים(עַ־ל) | (עַ־ל)בֵּין עֲבֹתִים | yes |
| `Hebrew 018` | BDB06791 | 1 | וְֺלָם וָעֶָד(לְ) | (לְ)וְֺלָם וָעֶָד | yes |
| `Hebrew 018` | BDB06791 | 3 | עַד(וְ) | (וְ)עַד | yes |
| `Hebrew 018` | BDB06791 | 3 | ערב(ה)עד | עד(ה)ערב | yes |
| `Hebrew 018` | BDB06791 | 3 | (ם)עַד כַּלּוֺתָ | עַד כַּלּוֺתָ(ם) | yes |
| `Hebrew 018` | BDB06791 | 3 | (לָהֶם)עַד בִּלְתִּי הִשְׁאִיר לוֺ | עַד בִּלְתִּי הִשְׁאִיר לוֺ(לָהֶם) | yes |
| `Hebrew 018` | BDB06791 | 3 | (ם)עַד בֹּאָ | עַד בֹּאָ(ם) | yes |
| `Hebrew 018` | BDB06796 | 4 | (וּ)עֲדָיָ֫ה | עֲדָיָ֫ה(וּ) | yes |
| `Hebrew 018` | BDB06796 | 7 | (א)עִדּוֺ | עִדּוֺ(א) | yes |
| `Hebrew 018` | BDB06796 | 8 | (ו)עֲדָיָה | עֲדָיָה(ו) | yes |
| `Hebrew 018` | BDB06851 | 3 | (ים)עַל־פִּי עֵדִ | עַל־פִּי עֵדִ(ים) | yes |
| `Hebrew 018` | BDB06865 | 1 | (ם)פְּלִילִי | פְּלִילִי(ם) | yes |
| `Hebrew 018` | BDB06865 | 1 | ע(ל)בקשׁ | בקשׁ(ל)ע | yes |
| `Hebrew 018` | BDB06895 | 0 | תָעוּף(הֲ) | (הֲ)תָעוּף | yes |
| `Hebrew 018` | BDB06947 | 15 | יַעֲזִיאֵל(וְ) | (וְ)יַעֲזִיאֵל | yes |
| `Hebrew 018` | BDB06947 | 15 | עֲזִיאֵל(וַ) | (וַ)עֲזִיאֵל | yes |
| `Hebrew 018` | BDB06972 | 4 | סֹּפֵר(ה) | (ה)סֹּפֵר | yes |
| `Hebrew 018` | BDB07022 | 9 | (כַּרְנֵעַ)קָדֵשׁ | קָדֵשׁ(כַּרְנֵעַ) | yes |
| `Hebrew 018` | BDB07043 | 3 | מִקְלָט(הַ) | (הַ)מִקְלָט | yes |
| `Hebrew 018` | BDB07043 | 3 | אֱלֽהִים(הָ) | (הָ)אֱלֽהִים | yes |
| `Hebrew 018` | BDB07043 | 3 | דָּמִים(הַ) | (הַ)דָּמִים | yes |
| `Hebrew 018` | BDB07053 | 11 | זָהָב(ה) | (ה)זָהָב | yes |
| `Hebrew 018` | BDB07084 | 0 | מדבר(ן־ה)מ | מ(ן־ה)מדבר | yes |
| `Hebrew 018` | BDB07084 | 0 | (תּוֺח)מִ | מִ(תּוֺח) | yes |
| `Hebrew 018` | BDB07084 | 0 | שָּׁמַיִם(הַ) | (הַ)שָּׁמַיִם | yes |
| `Hebrew 018` | BDB07084 | 0 | הר(ה)אל | אל(ה)הר | yes |
| `Hebrew 018` | BDB07084 | 0 | (ה)וַתּעל | וַתּעל(ה) | yes |
| `Hebrew 018` | BDB07084 | 0 | בּוֺר(ן הַ)מִ | מִ(ן הַ)בּוֺר | yes |
| `Hebrew 018` | BDB07084 | 0 | עלה(מ)אנכי אַעַלְ ג־ם | אנכי אַעַלְ ג־ם(מ)עלה | yes |
| `Hebrew 018` | BDB07084 | 0 | (ים)פר | פר(ים) | yes |
| `Hebrew 018` | BDB07084 | 0 | (ל)מזבח | מזבח(ל) | yes |
| `Hebrew 018` | BDB07084 | 4 | תָּמִיד(הַ) | (הַ)תָּמִיד | yes |
| `Hebrew 018` | BDB07084 | 4 | חֹדֶשׁ(ה)עֹלַת | עֹלַת(ה)חֹדֶשׁ | yes |
| `Hebrew 018` | BDB07084 | 14 | הַמַּעֲלוֺת(ל) | (ל)הַמַּעֲלוֺת | yes |
| `Hebrew 018` | BDB07084 | 17 | שׁמים מֵעָל(ה) | (ה)שׁמים מֵעָל | yes |
| `Hebrew 018` | BDB07084 | 18 | (נָפַל)מֵעַל הַגָּמָל | מֵעַל הַגָּמָל(נָפַל) | yes |
| `Hebrew 018` | BDB07123 | 1 | (הֵבִיא)נָתַן | נָתַן(הֵבִיא) | yes |
| `Hebrew 018` | BDB07137 | 1 | ע(מֵ)מִן | מִן(מֵ)ע | yes |
| `Hebrew 018` | BDB07137 | 1 | (ים)דבר | דבר(ים) | yes |
| `Hebrew 018` | BDB07137 | 1 | ע(ה) | (ה)ע | yes |
| `Hebrew 018` | BDB07137 | 1 | ע(ה)עד | עד(ה)ע | yes |
| `Hebrew 018` | BDB07137 | 1 | ע(ל) | (ל)ע | yes |
| `Hebrew 018` | BDB07137 | 1 | עולם(ה)עד | עד(ה)עולם | yes |
| `Hebrew 018` | BDB07137 | 1 | (ו)עולם | עולם(ו) | yes |
| `Hebrew 018` | BDB07137 | 1 | (ה)מ | מ(ה) | yes |
| `Hebrew 018` | BDB07151 | 3 | עָנָן(הֶ) | (הֶ)עָנָן | yes |
| `Hebrew 018` | BDB07151 | 3 | אֵשׁ(הָ) | (הָ)אֵשׁ | yes |
| `Hebrew 018` | BDB07168 | 1 | קֹדֶשׁ(ה) | (ה)קֹדֶשׁ | yes |
| `Hebrew 018` | BDB07168 | 1 | עַ מֵעוֺלָם(מִי הִשְׁמִי) | (מִי הִשְׁמִי)עַ מֵעוֺלָם | yes |
| `Hebrew 018` | BDB07170 | 0 | (חִלֵּק)חָלַק | חָלַק(חִלֵּק) | yes |
| `Hebrew 018` | BDB07223 | 2 | עֶרֶב(הָ)לְעֵת | לְעֵת(הָ)עֶרֶב | yes |
| `Hebrew 018` | BDB07223 | 2 | קָצִיר(ה) | (ה)קָצִיר | yes |
| `Hebrew 019` | BDB07226 | 4 | ביען(ו)יען | יען(ו)ביען | yes |
| `Hebrew 018` | BDB07237 | 1 | ארץ(ה)ענוי | ענוי(ה)ארץ | yes |
| `Hebrew 018` | BDB07247 | 1 | (גְּדִי)גְּדָיֵי | גְּדָיֵי(גְּדִי) | yes |
| `Hebrew 018` | BDB07255 | 1 | ע(הֶ) | (הֶ)ע | yes |
| `Hebrew 018` | BDB07281 | 2 | עֳפָלִים(בָּ) | (בָּ)עֳפָלִים | yes |
| `Hebrew 018` | BDB07281 | 2 | טְחֹרִים(ב) | (ב)טְחֹרִים | yes |
| `Hebrew 018` | BDB07313 | 1 | יַעַר(ה)עֲצֵי | עֲצֵי(ה)יַעַר | yes |
| `Hebrew 018` | BDB07313 | 1 | (וֺ)עֵץ חֲנִית | עֵץ חֲנִית(וֺ) | yes |
| `Hebrew 018` | BDB07313 | 1 | אֶרֶז(הָ)עֵץ | עֵץ(הָ)אֶרֶז | yes |
| `Hebrew 018` | BDB07333 | 2 | עצנו(ה) | (ה)עצנו | yes |
| `Hebrew 018` | BDB07342 | 7 | יִרְאַת י(וְ)עֵקֶב עֲנָוָה | עֵקֶב עֲנָוָה(וְ)יִרְאַת י | yes |
| `Hebrew 018` | BDB07399 | 1 | בָּע(־)בָּע | בָּע(־)בָּע | yes |
| `Hebrew 018` | BDB07399 | 1 | ע(הָ)מִנְחַה | מִנְחַה(הָ)ע | yes |
| `Hebrew 018` | BDB07449 | 2 | (ים)עָרִיצִ | עָרִיצִ(ים) | yes |
| `Hebrew 018` | BDB07469 | 4 | יעשו(ו) | (ו)יעשו | yes |
| `Hebrew 018` | BDB07481 | 2 | (ם)שְׁנֵי | שְׁנֵי(ם) | yes |
| `Hebrew 018` | BDB07481 | 2 | (ם)שְׁתֵּי | שְׁתֵּי(ם) | yes |
| `Hebrew 018` | BDB07481 | 2 | (שְמֹנַת)שְׁמֹנָה | שְׁמֹנָה(שְמֹנַת) | yes |
| `Hebrew 018` | BDB07481 | 4 | (עָשר)בֶּעָשוֺר | בֶּעָשוֺר(עָשר) | yes |
| `Hebrew 018` | BDB07481 | 7 | (וֺ)עִשָּר | עִשָּר(וֺ) | yes |
| `Hebrew 018` | BDB07498 | 0 | גָזַל גָּזֵל(וְ)עשֶׁק | עשֶׁק(וְ)גָזַל גָּזֵל | yes |
| `Hebrew 018` | BDB07513 | 4 | (ים)בעל | בעל(ים) | yes |
| `Hebrew 018` | BDB07513 | 6 | ת צאֶֹ +נְ(וֺ)עַשְׁתְּר | עַשְׁתְּר(וֺ)ת צאֶֹ +נְ | yes |
| `Hebrew 018` | BDB07529 | 1 | (וּ)עֲתַלְיָ֫ה | עֲתַלְיָ֫ה(וּ) | yes |
| `Hebrew 020` | BDB07548 | 1 | (ה)פְּאַת קָדִ֫ימ | פְּאַת קָדִ֫ימ(ה) | yes |
| `Hebrew 020` | BDB07548 | 1 | (ה)צָפוֺנ | צָפוֺנ(ה) | yes |
| `Hebrew 020` | BDB07590 | 1 | כִּבְשָׁן(הַ) | (הַ)כִּבְשָׁן | yes |
| `Hebrew 020` | BDB07603 | 0 | (ה)שׁמ | שׁמ(ה) | yes |
| `Hebrew 020` | BDB07669 | 6 | (א)פֶּ֫לִי | פֶּ֫לִי(א) | yes |
| `Hebrew 020` | BDB07711 | 1 | (אֶ־ת)שׁמע | שׁמע(אֶ־ת) | yes |
| `Hebrew 020` | BDB07738 | 0 | בֹּקֶר(הַ) | (הַ)בֹּקֶר | yes |
| `Hebrew 020` | BDB07738 | 1 | (כל)על־פני | על־פני(כל) | yes |
| `Hebrew 020` | BDB07756 | 1 | פ(ה) | (ה)פ | yes |
| `Hebrew 020` | BDB07780 | 1 | (גַּם)הַוּאֹת | הַוּאֹת(גַּם) | yes |
| `Hebrew 020` | BDB07799 | 0 | מֻפְקָדִים(הַ) | (הַ)מֻפְקָדִים | yes |
| `Hebrew 020` | BDB07799 | 1 | ת(וֺ)פְּקֻדּ | פְּקֻדּ(וֺ)ת | yes |
| `Hebrew 020` | BDB07799 | 1 | (שְׁנַת)עֵת | עֵת(שְׁנַת) | yes |
| `Hebrew 020` | BDB07861 | 2 | ת(וֺ)פְּרָס | פְּרָס(וֺ)ת | yes |
| `Hebrew 020` | BDB07883 | 0 | זֵין(וְ) | (וְ)זֵין | yes |
| `Hebrew 020` | BDB07889 | 1 | חַטָאת(הַ)פַּר | פַּר(הַ)חַטָאת | yes |
| `Hebrew 011` | BDB07982 | 1 | צ(ה) | (ה)צ | yes |
| `Hebrew 011` | BDB07982 | 1 | צבא(ה) | (ה)צבא | yes |
| `Hebrew 011` | BDB07982 | 1 | צבאות(ה) | (ה)צבאות | yes |
| `Hebrew 011` | BDB07982 | 1 | צ(ה) | (ה)צ | yes |
| `Hebrew 011` | BDB07982 | 1 | (ְ)תַּחֲלֵף צְבָאֲ | תַּחֲלֵף צְבָאֲ(ְ) | yes |
| `Hebrew 011` | BDB07982 | 1 | צ(ה)אַנְשֵׁי | אַנְשֵׁי(ה)צ | yes |
| `Hebrew 011` | BDB08018 | 1 | צ(ב) | (ב)צ | yes |
| `Hebrew 011` | BDB08022 | 2 | (ים)צַדִּיק | צַדִּיק(ים) | yes |
| `Hebrew 011` | BDB08022 | 2 | (ה)צִדְקַת | צִדְקַת(ה) | yes |
| `Hebrew 011` | BDB08022 | 2 | צ(ל)חשׁב לוֺ | חשׁב לוֺ(ל)צ | yes |
| `Hebrew 011` | BDB08022 | 3 | צַדִּיק(ה) | (ה)צַדִּיק | yes |
| `Hebrew 011` | BDB08034 | 10 | יהם(א)חר | חר(א)יהם | yes |
| `Hebrew 011` | BDB08062 | 2 | מ(ה) | (ה)מ | yes |
| `Hebrew 011` | BDB08097 | 2 | מְצוּרוֺת(הַ)עָרַי | עָרַי(הַ)מְצוּרוֺת | yes |
| `Hebrew 011` | BDB08225 | 8 | צִנָּה(הַ)נשֵֹׁא | נשֵֹׁא(הַ)צִנָּה | yes |
| `Hebrew 011` | BDB08293 | 7 | (וּ)צְפַנְיָה | צְפַנְיָה(וּ) | yes |
| `Hebrew 011` | BDB08312 | 2 | כָּנָף(כָּ־ל) | (כָּ־ל)כָּנָף | yes |
| `Hebrew 011` | BDB08342 | 2 | צְרִי(וּ) | (וּ)צְרִי | yes |
| `Hebrew 011` | BDB08365 | 2 | לִי(־)צַר | צַר(־)לִי | yes |
| `Hebrew 019` | BDB08396 | 0 | קְבֵיל(לִ) | (לִ)קְבֵיל | yes |
| `Hebrew 019` | BDB08405 | 0 | (הם)מקבר | מקבר(הם) | yes |
| `Hebrew 019` | BDB08417 | 0 | (הו)קדמ | קדמ(הו) | yes |
| `Hebrew 019` | BDB08417 | 7 | (הַ)רוּחַ | רוּחַ(הַ) | yes |
| `Hebrew 019` | BDB08417 | 7 | קָּדִים(הַ) | (הַ)קָּדִים | yes |
| `Hebrew 019` | BDB08437 | 1 | (ה)בית | בית(ה) | yes |
| `Hebrew 019` | BDB08437 | 1 | (ה)הר | הר(ה) | yes |
| `Hebrew 019` | BDB08437 | 1 | קדשׁ(ה) | (ה)קדשׁ | yes |
| `Hebrew 019` | BDB08437 | 1 | קדשׁים(ה) | (ה)קדשׁים | yes |
| `Hebrew 019` | BDB08437 | 1 | קדשׁים(ה) | (ה)קדשׁים | yes |
| `Hebrew 019` | BDB08447 | 1 | (ה)בתוך | בתוך(ה) | yes |
| `Hebrew 019` | BDB08447 | 2 | הָעֵדָה(כָּ־ל) | (כָּ־ל)הָעֵדָה | yes |
| `Hebrew 019` | BDB08447 | 9 | (ם)הַקֳּהָתִי | הַקֳּהָתִי(ם) | yes |
| `Hebrew 019` | BDB08476 | 1 | שֹּׁפָר(הַ) | (הַ)שֹּׁפָר | yes |
| `Hebrew 019` | BDB08476 | 1 | צְּעָדָה(הַ) | (הַ)צְּעָדָה | yes |
| `Hebrew 019` | BDB08479 | 0 | (לָח)וְיָ֫קָם | וְיָ֫קָם(לָח) | yes |
| `Hebrew 019` | BDB08479 | 3 | נוּ(י)קָמֵ | קָמֵ(י)נוּ | yes |
| `Hebrew 019` | BDB08524 | 4 | סמים(ה) | (ה)סמים | yes |
| `Hebrew 019` | BDB08524 | 5 | ת(ו)על גג | על גג(ו)ת | yes |
| `Hebrew 019` | BDB08575 | 2 | (א)קָלִי | קָלִי(א) | yes |
| `Hebrew 019` | BDB08656 | 1 | אָרֶץ(הָ) | (הָ)אָרֶץ | yes |
| `Hebrew 019` | BDB08686 | 1 | (־הַ)עֵצ | עֵצ(־הַ) | yes |
| `Hebrew 019` | BDB08686 | 1 | שְצֹרִים(הַ) | (הַ)שְצֹרִים | yes |
| `Hebrew 019` | BDB08706 | 1 | תָּשָׁב נֶפֶשׁ־הַיּלֶד עַל־קִרְבּוֺ(וַ) | (וַ)תָּשָׁב נֶפֶשׁ־הַיּלֶד עַל־קִרְבּוֺ | yes |
| `Hebrew 019` | BDB08710 | 0 | קָרָהוּ(ו) | (ו)קָרָהוּ | yes |
| `Hebrew 019` | BDB08710 | 2 | קֶָרִי(בְּ) | (בְּ)קֶָרִי | yes |
| `Hebrew 019` | BDB08794 | 0 | תְקַשּׁר(הַ) | (הַ)תְקַשּׁר | yes |
| `Hebrew 012` | BDB08804 | 0 | פְּנֵי(אֶ־ת) | (אֶ־ת)פְּנֵי | yes |
| `Hebrew 012` | BDB08804 | 12 | (הַ)יְפוֺת | יְפוֺת(הַ) | yes |
| `Hebrew 012` | BDB08804 | 12 | (הַ)רָעוֺת | רָעוֺת(הַ) | yes |
| `Hebrew 012` | BDB08829 | 0 | (ם)אֲבוֺתָ | אֲבוֺתָ(ם) | yes |
| `Hebrew 012` | BDB08829 | 0 | אָבוֺת לַלְּוִיִם(הָ) | (הָ)אָבוֺת לַלְּוִיִם | yes |
| `Hebrew 012` | BDB08829 | 0 | אָבוֺת(הָ) | (הָ)אָבוֺת | yes |
| `Hebrew 012` | BDB08829 | 0 | (ים)כשמ | כשמ(ים) | yes |
| `Hebrew 012` | BDB08829 | 3 | רִאשֹׁנוֺת(תָ) | (תָ)רִאשֹׁנוֺת | yes |
| `Hebrew 012` | BDB08842 | 6 | (ת)רִבּוּ | רִבּוּ(ת) | yes |
| `Hebrew 012` | BDB08858 | 0 | (מְזֹד)לְהַרְבֵּה | לְהַרְבֵּה(מְזֹד) | yes |
| `Hebrew 012` | BDB08865 | 1 | (א)רִבּוֺ | רִבּוֺ(א) | yes |
| `Hebrew 012` | BDB08870 | 1 | (וְ)יָמִים | יָמִים(וְ) | yes |
| `Hebrew 012` | BDB08870 | 7 | עִים(י)בְּנֵי רְבִ | בְּנֵי רְבִ(י)עִים | yes |
| `Hebrew 012` | BDB08870 | 7 | ת(י)עִ | עִ(י)ת | yes |
| `Hebrew 012` | BDB08870 | 7 | (י)רְבִ | רְבִ(י) | yes |
| `Hebrew 012` | BDB08933 | 0 | ךָ(י)רְהַב רֵעֶ | רְהַב רֵעֶ(י)ךָ | yes |
| `Hebrew 012` | BDB08954 | 1 | קָדִים(ה)רוּחַ | רוּחַ(ה)קָדִים | yes |
| `Hebrew 012` | BDB08954 | 1 | (ו)וַתִּפָּעֶם רוּח | וַתִּפָּעֶם רוּח(ו) | yes |
| `Hebrew 012` | BDB08954 | 1 | תֵן בּוֺ רוּח(וֺ)נ | נ(וֺ)תֵן בּוֺ רוּח | yes |
| `Hebrew 012` | BDB08962 | 0 | שָּׁמַיִם(הַ)עַ־ל | עַ־ל(הַ)שָּׁמַיִם | yes |
| `Hebrew 012` | BDB08962 | 7 | רָמָה(בּ) | (בּ)רָמָה | yes |
| `Hebrew 012` | BDB08962 | 9 | מַת(א)רָ | רָ(א)מַת | yes |
| `Hebrew 012` | BDB08962 | 10 | מוֺת(א)רָ | רָ(א)מוֺת | yes |
| `Hebrew 012` | BDB08962 | 10 | (א)רָ | רָ(א) | yes |
| `Hebrew 012` | BDB08962 | 10 | רָמוֺת(וְ) | (וְ)רָמוֺת | yes |
| `Hebrew 012` | BDB08962 | 16 | (א)רָ | רָ(א) | yes |
| `Hebrew 012` | BDB08988 | 0 | (הָעָם)הָרָצִין | הָרָצִין(הָעָם) | yes |
| `Hebrew 012` | BDB09006 | 0 | (י)הַרְחֵ | הַרְחֵ(י) | yes |
| `Hebrew 012` | BDB09006 | 8 | (וּ)רְחַבְיָ֫ה | רְחַבְיָ֫ה(וּ) | yes |
| `Hebrew 012` | BDB09021 | 2 | (־)קְבֻרַת | קְבֻרַת(־) | yes |
| `Hebrew 012` | BDB09061 | 0 | (בּוֺ)לוֺ | לוֺ(בּוֺ) | yes |
| `Hebrew 012` | BDB09078 | 1 | קִים(י)רֵ | רֵ(י)קִים | yes |
| `Hebrew 012` | BDB09086 | 0 | סוּס(ה) | (ה)סוּס | yes |
| `Hebrew 012` | BDB09086 | 3 | סוּס(ה)רֹכֵב | רֹכֵב(ה)סוּס | yes |
| `Hebrew 012` | BDB09086 | 8 | (ים)סוּס | סוּס(ים) | yes |
| `Hebrew 012` | BDB09096 | 1 | לֵבָב(ה)נח | נח(ה)לֵבָב | yes |
| `Hebrew 012` | BDB09120 | 2 | (וּ)יִרְמְיָ֫ה | יִרְמְיָ֫ה(וּ) | yes |
| `Hebrew 012` | BDB09173 | 0 | רֹעִים(הָ) | (הָ)רֹעִים | yes |
| `Hebrew 012` | BDB09212 | 2 | רָעָה(ה)חָשַׁב מַחֲשֶׁבֶת | חָשַׁב מַחֲשֶׁבֶת(ה)רָעָה | yes |
| `Hebrew 012` | BDB09212 | 2 | דבר הרע(כ)עשה | עשה(כ)דבר הרע | yes |
| `Hebrew 012` | BDB09212 | 2 | רעות(ה)תועבות | תועבות(ה)רעות | yes |
| `Hebrew 012` | BDB09212 | 4 | רעה(ה)באה | באה(ה)רעה | yes |
| `Hebrew 012` | BDB09212 | 4 | רָעָה(הָ)עָשָה | עָשָה(הָ)רָעָה | yes |
| `Hebrew 012` | BDB09221 | 0 | תַרְעִישֶׁנּוּ(הֲ) | (הֲ)תַרְעִישֶׁנּוּ | yes |
| `Hebrew 012` | BDB09262 | 0 | רָצַחְתָּ(הֲ) | (הֲ)רָצַחְתָּ | yes |
| `Hebrew 012` | BDB09276 | 0 | רָצוּץ(הָ)קָּנֶה | קָּנֶה(הָ)רָצוּץ | yes |
| `Hebrew 012` | BDB09313 | 1 | ארץ(ה)רִשְׁעֵי | רִשְׁעֵי(ה)ארץ | yes |
| `Hebrew 012` | BDB09313 | 4 | רָשָׁע(הָ)רִשְׁעַת | רִשְׁעַת(הָ)רָשָׁע | yes |
| `Hebrew 021` | BDB09354 | 0 | א(י)שג | שג(י)א | yes |
| `Hebrew 021` | BDB09364 | 2 | (הַ)חֶלְקַת | חֶלְקַת(הַ) | yes |
| `Hebrew 021` | BDB09445 | 0 | ל(י)הַשְכֵּ | הַשְכֵּ(י)ל | yes |
| `Hebrew 021` | BDB09445 | 0 | מַוְכִּילִים(הַ) | (הַ)מַוְכִּילִים | yes |
| `Hebrew 021` | BDB09486 | 6 | עִזִּים(־)שְעִיר | שְעִיר(־)עִזִּים | yes |
| `Hebrew 021` | BDB09486 | 6 | חַטָּאת(הַ)שְעִיר | שְעִיר(הַ)חַטָּאת | yes |
| `Hebrew 021` | BDB09486 | 10 | שְעֹרִים(הַ)קְצִיר | קְצִיר(הַ)שְעֹרִים | yes |
| `Hebrew 021` | BDB09527 | 1 | (הַ)בִּגְדֵי | בִּגְדֵי(הַ) | yes |
| `Hebrew 021` | BDB09531 | 1 | (וּ)שְרָיָה | שְרָיָה(וּ) | yes |
| `Hebrew 006` | BDB09534 | 0 | (וּ)שְרָיָה | שְרָיָה(וּ) | yes |
| `Hebrew 006` | BDB09542 | 0 | (וּ)שְרָיָה | שְרָיָה(וּ) | yes |
| `Hebrew 021` | BDB09565 | 1 | צבא(ה)שַ־ר | שַ־ר(ה)צבא | yes |
| `Hebrew 021` | BDB09565 | 1 | (הַ)שָרֵי | שָרֵי(הַ) | yes |
| `Hebrew 021` | BDB09565 | 1 | שר(ה) | (ה)שר | yes |
| `Hebrew 021` | BDB09565 | 1 | (ים)עבד | עבד(ים) | yes |
| `Hebrew 021` | BDB09565 | 1 | (מַלְכוּת)שַר | שַר(מַלְכוּת) | yes |
| `Hebrew 021` | BDB09648 | 2 | (וּ)שְׁבַנְיָה | שְׁבַנְיָה(וּ) | yes |
| `Hebrew 021` | BDB09653 | 0 | שֶּׁבַע(הַ)שְׁנַת | שְׁנַת(הַ)שֶּׁבַע | yes |
| `Hebrew 021` | BDB09653 | 6 | ת(וֺ)שָֽׁבֻע | שָֽׁבֻע(וֺ)ת | yes |
| `Hebrew 021` | BDB09653 | 11 | (אַשְׁפָּֽתְךָ)שִבַּעְתָּ | שִבַּעְתָּ(אַשְׁפָּֽתְךָ) | yes |
| `Hebrew 021` | BDB09665 | 2 | ת(וֺ)מִשְׁבְּצ | מִשְׁבְּצ(וֺ)ת | yes |
| `Hebrew 021` | BDB09681 | 2 | (ה)שׁמר | שׁמר(ה) | yes |
| `Hebrew 021` | BDB09681 | 2 | (הארץ)שַׁבְּתוֺתֶיהָ רצה | שַׁבְּתוֺתֶיהָ רצה(הארץ) | yes |
| `Hebrew 021` | BDB09681 | 2 | שָּׁנִים(ה)שֶׁבַע שַׁבְּתתֹ | שֶׁבַע שַׁבְּתתֹ(ה)שָּׁנִים | yes |
| `Hebrew 021` | BDB09717 | 1 | ת(וֺ)שַׁדְמ | שַׁדְמ(וֺ)ת | yes |
| `Hebrew 021` | BDB09723 | 2 | יוֺם הַשִּׁשִּׁי(הַ) | (הַ)יוֺם הַשִּׁשִּׁי | yes |
| `Hebrew 021` | BDB09723 | 8 | (ו)שְרָיָה | שְרָיָה(ו) | yes |
| `Hebrew 021` | BDB09739 | 0 | עָפָר(הֶ)אֶ־ל | אֶ־ל(הֶ)עָפָר | yes |
| `Hebrew 021` | BDB09768 | 3 | (ה)ראה | ראה(ה) | yes |
| `Hebrew 021` | BDB09815 | 0 | (ן)תַור | תַור(ן) | yes |
| `Hebrew 021` | BDB09815 | 1 | אֲשֶׁר(אֶ־ת) | (אֶ־ת)אֲשֶׁר | yes |
| `Hebrew 021` | BDB09832 | 0 | מזבח(ה)לפני | לפני(ה)מזבח | yes |
| `Hebrew 021` | BDB09906 | 1 | שׁיר(ה)כלי | כלי(ה)שׁיר | yes |
| `Hebrew 021` | BDB09919 | 3 | (אִישׁ לְ)יֹדַעַת | יֹדַעַת(אִישׁ לְ) | yes |
| `Hebrew 021` | BDB09940 | 0 | בדד(ל) | (ל)בדד | yes |
| `Hebrew 021` | BDB09940 | 2 | (נוּ)חֶרְפָּה לִשְׁכֵנֵי | חֶרְפָּה לִשְׁכֵנֵי(נוּ) | yes |
| `Hebrew 021` | BDB09940 | 4 | (וּ)שְׁכַנְיָ֫ה | שְׁכַנְיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB09968 | 3 | לָנִי(י)הַשֵּׁ | הַשֵּׁ(י)לָנִי | yes |
| `Hebrew 021` | BDB09973 | 0 | ךְַ(וֺ)שָׁל | שָׁל(וֺ)ךְַ | yes |
| `Hebrew 021` | BDB09973 | 0 | הָעִיר(אֶ־ת)שִׁלַּח | שִׁלַּח(אֶ־ת)הָעִיר | yes |
| `Hebrew 021` | BDB10001 | 1 | אֶָךָ(וֺ)בּ | בּ(וֺ)אֶָךָ | yes |
| `Hebrew 021` | BDB10001 | 1 | (ל)קרא | קרא(ל) | yes |
| `Hebrew 021` | BDB10001 | 1 | אמת(ו) | (ו)אמת | yes |
| `Hebrew 021` | BDB10001 | 12 | (וּ)מְשֶׁלֶמְיָה | מְשֶׁלֶמְיָה(וּ) | yes |
| `Hebrew 021` | BDB10001 | 16 | (וּ)מְשֶׁלֶיָ֫ה | מְשֶׁלֶיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB10001 | 25 | (וּ)שֶׁלֶמְיָה | שֶׁלֶמְיָה(וּ) | yes |
| `Hebrew 021` | BDB10032 | 5 | (בִּ)וְאַחַת שָׁנְה לְ שָׁנָה לְ | וְאַחַת שָׁנְה לְ שָׁנָה לְ(בִּ) | yes |
| `Hebrew 021` | BDB10032 | 6 | שׁ(י)שָׁלִ | שָׁלִ(י)שׁ | yes |
| `Hebrew 021` | BDB10062 | 1 | ן(י)שמ | שמ(י)ן | yes |
| `Hebrew 021` | BDB10062 | 1 | (כָּ־ל)תַּחַת | תַּחַת(כָּ־ל) | yes |
| `Hebrew 021` | BDB10062 | 1 | אָרֶץ(הָ)וְ | וְ(הָ)אָרֶץ | yes |
| `Hebrew 021` | BDB10093 | 1 | (ת)תַמני | תַמני(ת) | yes |
| `Hebrew 021` | BDB10098 | 0 | (ים)דבר | דבר(ים) | yes |
| `Hebrew 021` | BDB10098 | 0 | אֲשֶׁר(כָּ־ל)אֵת | אֵת(כָּ־ל)אֲשֶׁר | yes |
| `Hebrew 021` | BDB10098 | 0 | (ים)דבר | דבר(ים) | yes |
| `Hebrew 021` | BDB10098 | 0 | (ים)דבר | דבר(ים) | yes |
| `Hebrew 021` | BDB10098 | 0 | (י)דבר | דבר(י) | yes |
| `Hebrew 021` | BDB10098 | 0 | (ים)דבר | דבר(ים) | yes |
| `Hebrew 021` | BDB10098 | 0 | (לַמֶּלֶח)כַּדְּבָרִיס הָאֵלֶּה | כַּדְּבָרִיס הָאֵלֶּה(לַמֶּלֶח) | yes |
| `Hebrew 021` | BDB10098 | 18 | (וּ)שְׁמַעְיָ֫ה | שְׁמַעְיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB10098 | 21 | יִשְׁמְעֵאלִים(הַ) | (הַ)יִשְׁמְעֵאלִים | yes |
| `Hebrew 021` | BDB10098 | 22 | (וּ)יִשְׁמַעְיָ֫ה | יִשְׁמַעְיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB10128 | 0 | (לְךָ)הִשָּׁ֫מֶר | הִשָּׁ֫מֶר(לְךָ) | yes |
| `Hebrew 021` | BDB10128 | 0 | אַל(וְ) | (וְ)אַל | yes |
| `Hebrew 021` | BDB10128 | 0 | (לְעוֺלָם)עַוָּלִים | עַוָּלִים(לְעוֺלָם) | yes |
| `Hebrew 021` | BDB10128 | 9 | (וּ)שְׁמַרְיָ֫ה | שְׁמַרְיָ֫ה(וּ) | yes |
| `Hebrew 021` | BDB10168 | 1 | (הַ)תּוֺלַעַת | תּוֺלַעַת(הַ) | yes |
| `Hebrew 021` | BDB10168 | 1 | (הַ)שְׁנִי | שְׁנִי(הַ) | yes |
| `Hebrew 021` | BDB10176 | 4 | הָבְנִים(וְ)שֵׁן | שֵׁן(וְ)הָבְנִים | yes |
| `Hebrew 021` | BDB10246 | 0 | (ים)דל | דל(ים) | yes |
| `Hebrew 021` | BDB10246 | 4 | (ה)דְּבַר | דְּבַר(ה) | yes |
| `Hebrew 021` | BDB10246 | 5 | (וּ)שְׁפַטְיָה | שְׁפַטְיָה(וּ) | yes |
| `Hebrew 021` | BDB10258 | 0 | (הוּ)הַשְׁפִּילֵ | הַשְׁפִּילֵ(הוּ) | yes |
| `Hebrew 021` | BDB10285 | 7 | יּוֺבְלִים(הַ) | (הַ)יּוֺבְלִים | yes |
| `Hebrew 021` | BDB10285 | 7 | (הַ)קוֺל | קוֺל(הַ) | yes |
| `Hebrew 021` | BDB10321 | 3 | שֹׁמֵם(מְ) | (מְ)שֹׁמֵם | yes |
| `Hebrew 021` | BDB10321 | 3 | שֹׁמֵם(מְ) | (מְ)שֹׁמֵם | yes |
| `Hebrew 021` | BDB10327 | 1 | (ל)עשה | עשה(ל) | yes |
| `Hebrew 021` | BDB10327 | 1 | (י)שפת | שפת(י) | yes |
| `Hebrew 022` | BDB10421 | 8 | (־)הַר | הַר(־) | yes |
| `Hebrew 022` | BDB10447 | 5 | קַ֫יִן(־)תּוּבַל | תּוּבַל(־)קַ֫יִן | yes |
| `Hebrew 022` | BDB10458 | 5 | בוֺנָה(י)תִּ | תִּ(י)בוֺנָה | yes |
| `Hebrew 022` | BDB10479 | 11 | תְּחָשִׁים(הַ)עֹרֹת | עֹרֹת(הַ)תְּחָשִׁים | yes |
| `Hebrew 022` | BDB10492 | 0 | (כִּי)עֵקֶב אֲשֶׁר | עֵקֶב אֲשֶׁר(כִּי) | yes |
| `Hebrew 022` | BDB10529 | 1 | עוֺלָם(־)תֵּל | תֵּל(־)עוֺלָם | yes |
| `Hebrew 022` | BDB10536 | 0 | (בִּי)הֵ֫תֶל | הֵ֫תֶל(בִּי) | yes |
| `Hebrew 022` | BDB10541 | 4 | (הַ)שְׁנִי | שְׁנִי(הַ) | yes |
| `Hebrew 022` | BDB10561 | 1 | הלך בַּתֹּם(הת) | (הת)הלך בַּתֹּם | yes |
| `Hebrew 022` | BDB10561 | 4 | (לִפְנֵי)הִתְהַלֵח אֵת | הִתְהַלֵח אֵת(לִפְנֵי) | yes |
| `Hebrew 022` | BDB10561 | 5 | ם(י)עיר מת | עיר מת(י)ם | yes |
| `Hebrew 022` | BDB10595 | 1 | (כ)עשה | עשה(כ) | yes |
| `Hebrew 022` | BDB10640 | 3 | (בְּנֵי)בֶּן | בֶּן(בְּנֵי) | yes |
| `Aramaic 001` | BDB10743 | 1 | נפל(רב)אס | אס(רב)נפל | yes |
| `Aramaic 001` | BDB10750 | 1 | סָֽרְַיָּא(א) | (א)סָֽרְַיָּא | yes |
| `Aramaic 001` | BDB10779 | 0 | אֱתוֺ(וֶ) | (וֶ)אֱתוֺ | yes |
| `Aramaic 003` | BDB10800 | 0 | (־)בֵּית | בֵּית(־) | yes |
| `Aramaic 005` | BDB10885 | 1 | ן(ו)דבר | דבר(ו)ן | yes |
| `Aramaic 014` | BDB11101 | 2 | ן(א)מָ | מָ(א)ן | yes |
| `Aramaic 014` | BDB11139 | 5 | (א)מר | מר(א) | yes |
| `Aramaic 015` | BDB11178 | 1 | חִין(וֺ)נִיח | נִיח(וֺ)חִין | yes |
| `Aramaic 017` | BDB11223 | 5 | נַהֲרָה(־)עֲבַר | עֲבַר(־)נַהֲרָה | yes |
| `Aramaic 010` | BDB11308 | 0 | פַרְסִין(וּ) | (וּ)פַרְסִין | yes |
| `Aramaic 019` | BDB11336 | 1 | (כְּלָקֳבֵל)כָּל־קֳבֵל | כָּל־קֳבֵל(כְּלָקֳבֵל) | yes |
| `Aramaic 020` | BDB11406 | 0 | תֵרֹעַ(וְ) | (וְ)תֵרֹעַ | yes |
| `Aramaic 020` | BDB11408 | 0 | תִרְשֻׁם(וְ) | (וְ)תִרְשֻׁם | yes |

</details>

## Headword missing (2)

| File | Article | Sub | Aquifer text | Headword |
|---|---|---|---|---|
| `Hebrew 021` | BDB09354 | 1 | † adj. great;—of God, abs. אֵל שַגִּיא J… | שַׂגִּיא |
| `Aramaic 011` | BDB11017 | 3 | † n.m.:Ezr 6:15 day (v. BH);—abs. ´י: Ez… | יוֹם |

## Words in the wrong script (48)

A word right after a language label is in another script. In every case the label
is "Ar." (Arabic). The source digitization (Sefaria's `raw.html`) shows how this
happened, e.g. for I. בָּרָא: the Arabic word was tagged `syriac` with the
transliteration `baray`, and later conversions turned that into Syriac letters. The
correct Arabic has to be read from the printed page.

| File | Article | Label | Span class | Text | Context | Cuénod |
|---|---|---|---|---|---|---|
| `Hebrew 002` | BDB01049 | Ar. | syriac | ܒܗܩ | …n the skin (NH id., Aram. בּוֺהֲקָא; Ar. | yes |
| `Hebrew 002` | BDB01051 | Ar. | syriac | ܒܗܪ | …ܩܝܬܐ (not Pe.) & deriv.; Eth. بَهَرَ Ar. | yes |
| `Hebrew 002` | BDB01431 | Ar. | syriac | ܒܪܝ | … I. בָּרָא:53 vb. shape, create (cf. Ar. | yes |
| `Hebrew 002` | BDB01538 | Ar. | syriac | ܐܬܓܐܝ | …בתת (? cut off, sever, cf. Ar. | yes |
| `Hebrew 003` | BDB01599 | Ar. | ethiopic | ግብነት፡ | …בִינָה n.f. curd, or cheese (NH id., Ar. | yes |
| `Hebrew 004` | BDB01976 | Ar. | ethiopic | ገሰሰ፡ | …e faint, languish (NH id. Hiph.; cf. Ar. | yes |
| `Hebrew 004` | BDB02002 | Ar. | syriac | ܕܒܰܪ | …in KAT2. 500, דֶּבֶר pestilence. (2) Ar. | no |
| `Hebrew 005` | BDB02245 | Ar. | syriac | ܗܠ | …al, it would be an interrog. part. = Ar. | yes |
| `Hebrew 007` | BDB02646 | Ar. | syriac | ܙܰܡ | …ise (Aram. זְמַם in der. conjj.; cf. Ar. | no |
| `Hebrew 010` | BDB04012 | Ar. | greek | ωἁἀ | …denspergerPEF 1904, 53, who cp. Mod. Ar. | yes |
| `Hebrew 011` | BDB08074 | Ar. | syriac | ܨܐܓ | …צוע (√ of foll.; cf. Ar. | yes |
| `Hebrew 011` | BDB08152 | Ar. | ethiopic | ጸለወ፡ | … [צָלָה] vb. roast flesh (NH id.; so Ar. | no |
| `Hebrew 011` | BDB08155 | Ar. | syriac | ܨܠܘܚܝܬܐ | …r (NH id.; Ph. Pi. causat. in n.pr.; Ar. | yes |
| `Hebrew 011` | BDB08161 | Ar. | syriac | ܨܰܠ | …le, quiver (NH צִלְצֵל whirr (rare); Ar. | no |
| `Hebrew 011` | BDB08161 | Ar. | syriac | ܨܺܝܨܪܳܐ | … a whirring locust (cf. As. ṣarṣaru, Ar. | no |
| `Hebrew 011` | BDB08261 | Ar. | syriac | ܨܥܩ | … cry, cry out, call (‖זָעַק; NH id.; Ar. | yes |
| `Hebrew 011` | BDB08272 | Ar. | syriac | ܨܕ | …w together, contract (NH id., trams; Ar. | yes |
| `Hebrew 011` | BDB08312 | Ar. | syriac | ܨܦܪ | …ii. 176 n). II. חפר (√ of foll.; cf. Ar. | yes |
| `Hebrew 011` | BDB08312 | Ar. | syriac | ܛܦܪܐ | …m. חְפִירָח, ፁፍር፡ = צָפִיר; perh cp. Ar. | yes |
| `Hebrew 012` | BDB08829 | Ar. | ethiopic | ርእስ፡ | …mmon Sem. word; earliest form *ra’š, Ar. | yes |
| `Hebrew 013` | BDB04316 | Ar. | syriac | ܟܰܘܟܰܒܬܳܐ | …enus, v. also WeSkizzen iii. 36, 38; Ar. | no |
| `Hebrew 014` | BDB04739 | Ar. | syriac | ܠܠܐ | …and wife of Jacob (perh. = wild-cow, Ar. | yes |
| `Hebrew 015` | BDB05117 | Ar. | syriac | ܡܘܨܢ | …Is 29:5 chaff (Talm. Targum מוֺצָא, Ar. | yes |
| `Hebrew 015` | BDB05140 | Ar. | syriac | ܡܡܐܬܢ | … [מָמוֺת] n.[m.] only pl. death (cf. Ar. | yes |
| `Hebrew 015` | BDB05162 | Ar. | syriac | ܡܕܰܪ | …nd Aram. مَنَاجِلُ be bad (of eggs), Ar. | no |
| `Hebrew 015` | BDB05164 | Ar. | syriac | ܐܶܬܡܙܰܪ | …t; Aram. مَزَرَ stretch oneself, cf. Ar. | no |
| `Hebrew 015` | BDB05311 | Ar. | syriac | ܡܠܐܢ | ….:Is 81:4 fulness, that which fills (Ar. | yes |
| `Hebrew 016` | BDB06152 | Ar. | syriac | ܢܡܪܢ | … is comm. Sem.: As. nimru DlHWB 468; Ar. | yes |
| `Hebrew 016` | BDB06388 | Ar. | syriac | ܢܬܟ | …נתב (√ of foll.; Ar. | yes |
| `Hebrew 017` | BDB06551 | Ar. | syriac | ܫܟܠܢ | …g. derives both these opp. mngs. fr. Ar. | yes |
| `Hebrew 017` | BDB06665 | Ar. | syriac | ܣܪ | …tze (1892), 34 BuhlLex 13; perh. cf. Ar. | yes |
| `Hebrew 018` | BDB06770 | Ar. | syriac | ܥܓܶܠܬܳܐ | …0, but v. also JägerBAS ii. 2, 286); Ar. | no |
| `Hebrew 018` | BDB06876 | Ar. | syriac | ܓܝܠ | …[Str5763] † I. [עוּל] vb. give suck (Ar. | yes |
| `Hebrew 018` | BDB06878 | Ar. | syriac | ܥܘܠ | …II. עול (√ of foll.; cf. Ar. | yes |
| `Hebrew 018` | BDB06880 | Ar. | syriac | ܥܘܠ | …III. עול (√ of foll., cf. Ar. | yes |
| `Hebrew 019` | BDB08390 | Ar. | syriac | ܛܪܢܐ | …I. קבב (√ of foll.; cf. Ar. | yes |
| `Hebrew 019` | BDB08394 | Ar. | syriac | ܩܒܳܐ | … of foll. (cf. DlPr 113 Köii.1:185): Ar. | no |
| `Hebrew 019` | BDB08538 | Ar. | syriac | ܒܬܐ | …iph.; As. ḳâ’u, spit MeissnSuppl.83; Ar. | yes |
| `Hebrew 020` | BDB07864 | Ar. | syriac | ܦܪܣܐ | …I. פרע (√ of foll.; cf. perh. Ar. | yes |
| `Hebrew 020` | BDB07869 | Ar. | syriac | ܦܪܰܥ | …, progeny, pirtu, hair of head; late Ar. | no |
| `Hebrew 020` | BDB07920 | Ar. | syriac | ܒܣܛ | … stretch out, extend, make plain, so Ar. | yes |
| `Hebrew 021` | BDB09466 | Ar. | syriac | ܫܡ | …id.; cf. perh. As. šamâḫu, flourish, Ar. | yes |
| `Hebrew 021` | BDB09544 | Ar. | syriac | ܫܪܟ | …סָרַח is adhere, cf. Aram. ܣܪܟ, ܣܪܟ; Ar. | yes |
| `Hebrew 021` | BDB09987 | Ar. | syriac | ܫܠܚܐ | …te) (NH id.; As. šalâṭu, have power; Ar. | yes |
| `Hebrew 021` | BDB09993 | Ar. | syriac | ܫܠܛ | …Ph. שלד in cp. n. pr., meaning dub.; Ar. | yes |
| `Hebrew 021` | BDB10001 | Ar. | syriac | ܫܠܶܡ | …zb376 GACooke99, also 81, 111, etc.; Ar. | no |
| `Hebrew 021` | BDB10001 | Ar. | syriac | ܫܠܡ | …pr.); cf. Sab. סלם peace HomChr 124, Ar. | yes |
| `Aramaic 009` | BDB10997 | Ar. | syriac | ܛܦܪܐ | …y (Targum id.; NH טִינָה, Syr. ܛܝܢܐ, Ar. | yes |

## Broken markup (1)

Found while building the module, not by the comparison; corrected by module.toml's
hand-written `[[fix]]`.

| File | Article | Sub | Aquifer | Correct |
|---|---|---|---|---|
| `Hebrew 004` | BDB02065 | 0 | `<esp. as="" grouppage="">188` before the entry, `</esp.>` at its end: a page marker (page 188) read as a tag around the whole entry | neither (Cuénod has `<page>188</page>`) |

## Needs review (43)

Aquifer and OpenScriptures differ and the evidence doesn't settle it, often where
BDB proposes its own reading of a word. Not to be reported until checked by hand.

Strong's numbers (23); "Verses" counts OpenScriptures' number, then Aquifer's:

| File | Article | Sub | Headword | Aquifer | OpenScriptures | Verses |
|---|---|---|---|---|---|---|
| `Hebrew 001` | BDB00134 | 4 | אֱדֹם | 123 (אֱדֹם) | 122 (אָדֹם) | 2 / 2 |
| `Hebrew 001` | BDB00261 | 5 | אֻרִים | 224 (אוּרִים) | 217 (אוּר) | 1 / 0 |
| `Hebrew 001` | BDB00766 | 3 | אֵ֫צֶל | 682 (אָצֵל) | 1018 (בֵּית הָאֵצֶל) | 1 / 1 |
| `Hebrew 001` | BDB00929 | 7 | אֲשֻׁרִים | 8391 (תְּאַשּׁוּר) | 839 (אֲשֻׁר) | 1 / 0 |
| `Hebrew 002` | BDB00979 | 14 | בּוֺר עָשָׁן | 953 (בּוֹר), 6228 (עָשָׁן) | 3565 (כּוֹר עָשָׁן) | 1 / 0 |
| `Hebrew 002` | BDB01146 | 3 | בֵּית | 996 (בֵּין) | 1004 (בַּיִת) | 4 / 1 |
| `Hebrew 002` | BDB01395 | 7 | בַּצָּרָה | 1226 (בַּצֹּרֶת) | 6869 (צָרָה) | 2 / 1 |
| `Hebrew 010` | BDB03962 | 3 | יְמִינִי | 3228 (יְמִינִי), 1145 (בֶּן־יְמִינִי) | 3227 (יְמִינִי) | 2 / 2 |
| `Hebrew 013` | BDB04312 | 1 | כָּאֶה | 2489 (חֵלְכָא) | 3512 (כָּאָה) | 1 / 1 |
| `Hebrew 015` | BDB05425 | 1 | מֵן | 4482 (מֵן) | 4480 (מִן) | 2 / 1 |
| `Hebrew 018` | BDB06887 | 5 | עוֺנָה | 5772 (עוֹנָה), 5771 (עָוֺן), 5869 (עַיִן) | 5868 (עֲיָם) | 1 / 1 |
| `Hebrew 020` | BDB07864 | 1 | פֶּ֫רַע | 6545 (פֶּרַע) | 6546 (פַּרְעָה) | 2 / 0 |
| `Hebrew 011` | BDB08263 | 1 | צֹ֫עַר | 6920 (קַדַּחַת), 1106 (בֶּלַע) | 6820 (צֹעַר) | 12 / 2 |
| `Hebrew 019` | BDB08475 | 0 | קוֺט | 6962 (קוּט) | 6990 (קָטַט) | 1 / 0 |
| `Hebrew 019` | BDB08671 | 2 | קָצַע | 4742 (מְקֻצְעָה), 7102 (קְצִיעָה) | 7106 (קָצַע) | 1 / 2 |
| `Hebrew 019` | BDB08758 | 1 | קַר | 7179 (קַשׁ), 3368 (יָקָר) | 7119 (קַר) | 3 / 1 |
| `Hebrew 012` | BDB09113 | 3 | מִרְמָה | 4821 (מִרְמָה) | 4820 (מִרְמָה) | 0 / 0 |
| `Hebrew 012` | BDB09139 | 2 | רָמַם | 7426 (רָמַם) | 7311 (רוּם) | 1 / 0 |
| `Hebrew 012` | BDB09238 | 3 | רָפָה | 7498 (רָפָא) | 7497 (רָפָא) | 11 / 0 |
| `Hebrew 021` | BDB09622 | 9 | תִּשְׁבֶּה | 8664 (תִּשְׁבִּי) | 8453 (תּוֹשָׁב) | 1 / 1 |
| `Hebrew 022` | BDB10589 | 1 | תַּן | 8565 (תַּן) | 8568 (תַּנָּה), 8577 (תַּנִּין) | 18 / 0 |
| `Aramaic 013` | BDB11092 | 0 | לָהֵן | 3860 (לָהֵן) | 2006 (הֵן) | 3 / 3 |
| `Aramaic 019` | BDB11357 | 0 | קצא | 7097 (קָצֶה) | 7113 (קְצַץ) | 0 / 0 |

Headwords (20):

| File | Article | Sub | Aquifer | OpenScriptures | Evidence |
|---|---|---|---|---|---|
| `Hebrew 001` | BDB00741 | 1 | אָפֶס אֶ֫פֶס | אֶ֫פֶס | Strong's 657 has OpenScriptures' |
| `Hebrew 002` | BDB01382 | 0 | בחל | בצל | Bible text has Aquifer's; Bible text has OpenScriptures' |
| `Hebrew 008` | BDB02790 | 17 | חֲבֻרָתוֺ | חֲבֻרָיוֹ | Bible text has Aquifer's; Bible text has OpenScriptures' |
| `Hebrew 010` | BDB03866 | 3 | הַיּוֺנָה | יוֹנָה | Bible text has Aquifer's |
| `Hebrew 010` | BDB03925 | 2 | יד | יך | Strong's 3027 has Aquifer's; Strong's 3197 has OpenScriptures' |
| `Hebrew 014` | BDB04896 | 5 | לְ | לְךָ | Bible text has Aquifer's; Bible text has OpenScriptures' |
| `Hebrew 015` | BDB04999 | 14 | מִבְרָח | מִבְצָר | Strong's 4015 has Aquifer's; Strong's 4014 has OpenScriptures' |
| `Hebrew 015` | BDB05066 | 1 | מְהוּמָה | מְהוּמָן | Bible text has Aquifer's; Bible text has OpenScriptures' |
| `Hebrew 015` | BDB05566 | 8 | מַחְפּוּנִים | מַצְפּוּנִים | none |
| `Hebrew 015` | BDB05580 | 0 | מחר | מֵצַר | Bible text has Aquifer's; Bible text has OpenScriptures' |
| `Hebrew 016` | BDB06296 | 0 | נחר | נצר | Bible text has Aquifer's; Bible text has OpenScriptures' |
| `Hebrew 011` | BDB08082 | 2 | צִיצַת | צִיץ | Bible text has Aquifer's; Bible text has OpenScriptures' |
| `Hebrew 019` | BDB08575 | 3 | קְלִיטָא | קָלִי(א) | Strong's 7042 has Aquifer's |
| `Hebrew 019` | BDB08662 | 0 | קחה | קצה | Bible text has Aquifer's; Bible text has OpenScriptures' |
| `Hebrew 021` | BDB10001 | 16 | וּ | מְשֶׁלֶמְיָה(וּ) | Strong's 4920 has OpenScriptures' |
| `Hebrew 022` | BDB10492 | 10 | תִּירשׁ תִּירוֺשׁ | תִּירוֹשׁ | Strong's 8492 has OpenScriptures' |
| `Aramaic 001` | BDB10706 | 5 | אֲחַשְׁדַּרְפְּנִרן | אֲחַשְׁדַּרְפְּנִין | none |
| `Aramaic 006` | BDB10865 | 0 | זָהָב | דְּהַב | Strong's 2091 has Aquifer's; Strong's 1722 has OpenScriptures' |
| `Aramaic 015` | BDB11194 | 5 | נְתִינִרן | נְתִינִין | none |
| `Aramaic 021` | BDB11494 | 1 | מִשְׁתֵּי | מִשְׁתֵּה | Bible text has Aquifer's |
