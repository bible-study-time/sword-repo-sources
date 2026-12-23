# Brown-Driver-Briggs Hebrew and English Lexicon: corrections and source quirks

What was found in the sources of this module, and what the build does about it.
The module itself is described in [MODULE.md](MODULE.md).

## Source quirks

The errors of Aquifer's text corrected here are also listed, with the
evidence for each, in `AQUIFER_ERRORS.md`, written to be reported
upstream; errors found in OpenScriptures' data are in
`OPENSCRIPTURES_ERRORS.md` (the headwords are Aquifer's; a wrong letter in
OpenScriptures' may show in its transliteration).

### Corrections (`[[fix]]`, 198)

Each fix's `find` and `replace` are in `module.toml` (hand-written: BDB02065.0,
BDB02644.0, BDB02644.1 and the 12 at the table's end)
or `fixes.toml` (from the audit).

| Sub-entry | What and why |
|---|---|
| BDB00579.1 | Strong's 536 (אֻמְלַל) for this entry, which is 537 (אֲמֵלָל): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB00579.2 | Strong's 537 (אֲמֵלָל) for this entry, which is 536 (אֻמְלַל): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB00611.0 | Strong's 541 (אָמַן), 533 (אַמִּיץ) for this entry, which is 553 (אָמַץ): tagged in 62 of its cited verses (Aquifer's in 0) |
| BDB00704.8 | Strong's 4147 (מוֹסֵר) for this entry, which is 4149 (מוֹסֵרָה): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB00813.3 | Strong's 744 (אַרְיֵה) for this entry, which is 738 (אֲרִי): tagged in 50 of its cited verses (Aquifer's in 0) |
| BDB00850.4 | Strong's value: stray + |
| BDB00999.0 | Strong's 807 (אַשִׁימָא) for this entry, which is 887 (בָּאַשׁ): tagged in 30 of its cited verses (Aquifer's in 0) |
| BDB01286.7 | headword letters (OpenScriptures בֶּן־זוֹחֵת; Strong's 1132) |
| BDB01339.2 | Strong's 1167 (בַּעַל), 1192 (בַּעֲלַת בְּאֵר) for this entry, which is 1168 (בַּעַל): tagged in 4 of its cited verses (Aquifer's in 0) |
| BDB01366.2 | Strong's 8407 (תִּגְלַת פִּלְאֶסֶר) for this entry, which is 8404 (תַּבְעֵרָה): tagged in 3 of its cited verses (Aquifer's in 0) |
| BDB01789.6 | headword letters (OpenScriptures גִּינַת; Strong's 1527) |
| BDB01855.4 | Strong's 1583 (גַּמְלִיאֵל) for this entry, which is 8408 (תַּגְמוּל): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB01855.5 | Strong's 1581 (גָּמָל) for this entry, which is 1583 (גַּמְלִיאֵל): tagged in 5 of its cited verses (Aquifer's in 0) |
| BDB02065.0 | markup: a garbled page marker (page 188) read as an <esp.> tag around the whole entry |
| BDB02065.0 | markup: the end of the same garbled page marker |
| BDB02070.2 | Strong's 1748 (דּוּמָם) for this entry, which is 1746 (דּוּמָה): tagged in 4 of its cited verses (Aquifer's in 0) |
| BDB02217.3 | Strong's value: letter l for the digit 1 |
| BDB02454.6 | Strong's 5419 (נְתַן־מֶלֶךְ) for this entry, which is 8419 (תַּהְפֻּכָה): tagged in 13 of its cited verses (Aquifer's in 0) |
| BDB02530.3 | Strong's 4096 (מִדְרָךְ) for this entry, which is 4196 (מִזְבֵּחַ): tagged in 222 of its cited verses (Aquifer's in 0) |
| BDB02554.1 | headword letters (OpenScriptures זִו; Strong's 2099) |
| BDB02586.1 | Strong's 2114 (זוּר) for this entry, which is 2214 (זָרָא): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB02644.0 | Strong's number of the name Zilpah, put at its root |
| BDB02644.1 | Strong's number of the name Zilpah, put at its root |
| BDB02902.3 | headword letters (OpenScriptures חום; section ח) |
| BDB02921.8 | headword letters (OpenScriptures חִירָה; Strong's 2437) |
| BDB02983.3 | Strong's 2402 (חַטָּאָה) for this entry, which is 2403 (חַטָּאָה): tagged in 2 of its cited verses (Aquifer's in 0) |
| BDB03065.4 | headword letters (OpenScriptures מַחֲלוּי; Strong's 4251) |
| BDB03360.0 | headword letters (OpenScriptures חָצַץ; Strong's 2686) |
| BDB03368.0 | headword letters (OpenScriptures חָצֵר; Strong's 2691) |
| BDB03384.0 | headword letters (OpenScriptures חצר; Bible text) |
| BDB03492.0 | headword letters (OpenScriptures חרצב; Aquifer title) |
| BDB03685.2 | Strong's 2829 (חֶשְׁמוֹן) for this entry, which is 2929 (טַלְמוֹן): tagged in 5 of its cited verses (Aquifer's in 0) |
| BDB03854.2 | Strong's value: free text |
| BDB03935.7 | Strong's 4038 (מַגָּל) for this entry, which is 4138 (מוֹלֶדֶת): tagged in 26 of its cited verses (Aquifer's in 0) |
| BDB03994.1 | Strong's 3253 (יִסְמַכְיָהוּ) for this entry, which is 3252 (יִסְכָּה): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB04177.7 | Strong's 3412 (יַרְמוּת) for this entry, which is 3421 (יׇרְקְעָם): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB04286.14 | Strong's 3195 (יְטוּר) for this entry, which is 4195 (מוֹתָר): tagged in 4 of its cited verses (Aquifer's in 0) |
| BDB04340.3 | Strong's 4345 (מַכְבֵּר) for this entry, which is 4346 (מַכְבָּר): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB04340.4 | Strong's 4346 (מַכְבָּר) for this entry, which is 4345 (מַכְבֵּר): tagged in 6 of its cited verses (Aquifer's in 0) |
| BDB04434.0 | Strong's value: repeated number with a stray + |
| BDB04434.1 | Strong's value: + for the list separator |
| BDB04526.0 | Strong's 4366 (מִכְמְתָת) for this entry, which is 3651 (כֵּן): tagged in 401 of its cited verses (Aquifer's in 0) |
| BDB04618.1 | headword letters (OpenScriptures כֹּ֫פֶר; Strong's 3724), split in visual order around a stray colon |
| BDB05066.1 | Strong's value: backwards range; the entry names מְהוּמָה (4103) and מְהוּמָן (4104) |
| BDB05075.1 | Strong's 4116 (מָהַר) for this entry, which is 4118 (מַהֵר): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB05102.4 | headword letters (OpenScriptures מון; Strong's 4327) |
| BDB05566.0 | headword letters (OpenScriptures מצח; Bible text) |
| BDB05566.4 | headword letters (OpenScriptures מְצֻלָה; Strong's 4688) |
| BDB05575.3 | headword letters (OpenScriptures מְצֻקָה; Strong's 4691) |
| BDB05649.6 | headword letters (OpenScriptures מְרָיוֹת; Strong's 4812) |
| BDB05671.1 | headword letters (OpenScriptures מְרֻצָה; Strong's 4794; Strong's 4835) |
| BDB05697.26 | headword letters (OpenScriptures מִשְׁאֶ֫רֶת; Strong's 4863) |
| BDB05735.5 | Strong's value: 4882 (מְשׁוּסָה) for 4892 (מַשְׁחֵת), making 4882–93 a range of twelve |
| BDB06086.0 | headword letters (OpenScriptures נָטַע; Strong's 5193) |
| BDB06102.1 | Strong's 4994 (נָא) for this entry, which is 4995 (נָא): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB06210.1 | Strong's 5288 (נַעַר) for this entry, which is 5289 (נַעַר): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB06213.1 | Strong's 5289 (נַעַר) for this entry, which is 5288 (נַעַר): tagged in 80 of its cited verses (Aquifer's in 1) |
| BDB06291.0 | headword letters (OpenScriptures נצץ; Aquifer title) |
| BDB06362.0 | Strong's 5378 (נָשָׁא) for this entry, which is 5383 (נָשָׁה): tagged in 19 of its cited verses (Aquifer's in 1) |
| BDB06517.0 | Strong's 5502 (סָחַף) for this entry, which is 5503 (סָחַר): tagged in 35 of its cited verses (Aquifer's in 0) |
| BDB06738.3 | Strong's 5658 (עַבְדוֹן) for this entry, which is 5858 (עֵיבָל): tagged in 2 of its cited verses (Aquifer's in 0) |
| BDB06738.4 | Strong's 5658 (עַבְדוֹן) for this entry, which is 5858 (עֵיבָל): tagged in 3 of its cited verses (Aquifer's in 0) |
| BDB06745.12 | Strong's 5666 (עָבָה) for this entry, which is 5668 (עָבוּר): tagged in 43 of its cited verses (Aquifer's in 0) |
| BDB06761.0 | Strong's 5666 (עָבָה) for this entry, which is 5686 (עָבַת): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB06761.1 | Strong's 5887 (עֵין תַּפּוּחַ) for this entry, which is 5687 (עָבֹת): tagged in 4 of its cited verses (Aquifer's in 0) |
| BDB06812.3 | Strong's 5729 (עֶדֶן) for this entry, which is 5731 (עֵדֶן): tagged in 2 of its cited verses (Aquifer's in 0) |
| BDB07226.0 | headword letters (OpenScriptures [עֵת] קָצִין; Strong's 6278) |
| BDB07406.0 | Strong's 6166 (עֲרָד) for this entry, which is 6165 (עָרַג): tagged in 3 of its cited verses (Aquifer's in 0) |
| BDB07410.1 | headword letters (OpenScriptures עָרָה; Strong's 6169) |
| BDB07418.5 | headword letters (OpenScriptures מַעֲרֶ֫כֶת; Strong's 4635) |
| BDB07571.7 | headword letters (OpenScriptures פְּדָהצוּר; Strong's 6301) |
| BDB07626.3 | headword letters (OpenScriptures פַּ֫חַד; Strong's 6344) |
| BDB07726.1 | headword letters (OpenScriptures פַּלָּצוּת; Strong's 6427) |
| BDB07788.1 | headword letters (OpenScriptures פִּצְלָה; Strong's 6479) |
| BDB07790.0 | headword letters (OpenScriptures פָּצַם; Strong's 6480) |
| BDB07796.1 | headword letters (OpenScriptures פְּצִירָה; Strong's 6477) |
| BDB07876.3 | headword letters (OpenScriptures פַּרְצִי; Strong's 6558) |
| BDB07921.8 | headword letters (OpenScriptures פִּתְאֹם; Strong's 6597) |
| BDB07982.4 | headword letters (OpenScriptures צבב; section צ) |
| BDB07982.6 | headword letters (OpenScriptures צבב; section צ) |
| BDB07991.2 | headword letters (OpenScriptures צבה; section צ) |
| BDB07991.4 | headword letters (OpenScriptures צבה; section צ) |
| BDB08010.2 | headword letters (OpenScriptures צבת; section צ) |
| BDB08010.4 | headword letters (OpenScriptures צדד; section צ) |
| BDB08034.8 | headword letters (OpenScriptures צוא; section צ) |
| BDB08048.10 | headword letters (OpenScriptures צוד; section צ) |
| BDB08066.2 | headword letters (OpenScriptures צול; section צ) |
| BDB08092.2 | headword letters (OpenScriptures צור; section צ) |
| BDB08101.3 | headword letters (OpenScriptures צור; section צ) |
| BDB08113.5 | headword letters (OpenScriptures צחן; section צ) |
| BDB08120.3 | headword letters (OpenScriptures צחר; section צ) |
| BDB08155.1 | headword letters (OpenScriptures צלח; section צ) |
| BDB08169.7 | headword letters (OpenScriptures צלל; section צ) |
| BDB08169.9 | headword letters (OpenScriptures צלם; section צ) |
| BDB08206.3 | headword letters (OpenScriptures צמם; section צ) |
| BDB08212.2 | headword letters (OpenScriptures צמר; section צ) |
| BDB08225.1 | headword letters (OpenScriptures צנן; section צ) |
| BDB08225.5 | headword letters (OpenScriptures צנן; section צ) |
| BDB08225.7 | headword letters (OpenScriptures צנן; section צ) |
| BDB08225.10 | headword letters (OpenScriptures צְנָן; Strong's 6799) |
| BDB08238.4 | headword letters (OpenScriptures צנק; section צ) |
| BDB08283.1 | headword letters (OpenScriptures צִפּוּי; Strong's 6826) |
| BDB08293.9 | headword letters (OpenScriptures צָֽפְנַת פַּעְנֵחַ; Strong's 6847) |
| BDB08303.1 | Strong's 6448 (פָּסַג) for this entry, which is 6848 (צֶפַע): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB08312.1 | headword letters (OpenScriptures צפר; section צ) |
| BDB08312.4 | headword letters (OpenScriptures צִפֹּרָה; Strong's 6855) |
| BDB08312.5 | headword letters (OpenScriptures צפר; section צ) |
| BDB08312.7 | headword letters (OpenScriptures צפר; section צ) |
| BDB08312.8 | headword letters (OpenScriptures צִפֹּ֫רֶן; Strong's 6856) |
| BDB08312.9 | headword letters (OpenScriptures צפר; section צ) |
| BDB08342.1 | headword letters (OpenScriptures צרה; section צ) |
| BDB08347.1 | headword letters (OpenScriptures צרח; section צ) |
| BDB08347.6 | headword letters (OpenScriptures צרע; section צ) |
| BDB08372.4 | headword letters (OpenScriptures צרר; section צ) |
| BDB08437.1 | Strong's 6994 (קָטֹן), 6946 (קָדֵשׁ) for this entry, which is 6944 (קֹדֶשׁ): tagged in 250 of its cited verses (Aquifer's in 0) |
| BDB08510.1 | Strong's value: a dash between two numbers read as a range (6984 קוּשָׁיָהוּ and 7029 קִישִׁי, which the entry equates) |
| BDB08767.2 | Strong's 7183 (קַשָּׁב) for this entry, which is 7083 (קֶסֶת): tagged in 3 of its cited verses (Aquifer's in 0) |
| BDB08829.11 | Strong's 7220 (רֹאשׁ) for this entry, which is 7218 (רֹאשׁ): tagged in 3 of its cited verses (Aquifer's in 0) |
| BDB08933.4 | headword letters (OpenScriptures מַדְהֵבָה; Strong's 4062) |
| BDB08958.0 | headword letters (OpenScriptures רָוַח; Strong's 7304) |
| BDB08962.9 | Strong's value: a dash between two numbers read as a range (1192 בַּעֲלַת בְּאֵר and 7418 רָמוֹת, Jos 19:8, became 1192 to 7418); 7418 repeated |
| BDB09271.0 | headword letters (OpenScriptures רצף; Bible text) |
| BDB09354.1 | headword missing (Strong’s 7689 שַׂגִּיא) |
| BDB09396.1 | Strong's 7624 (שְׁבַח) for this entry, which is 7824 (שָׁחִיף): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB09420.5 | headword letters (OpenScriptures שֵׂחַ; Strong's 7808) |
| BDB09558.4 | headword letters (OpenScriptures שֹׂרֵק; Strong's 7796) |
| BDB09871.7 | Strong's value: a dash between two numbers read as a range (7851 שִׁטִּים and 63 אָבֵל הַשִּׁטִּים, both in the entry) |
| BDB09927.2 | Strong's 7909 (שַׁכּוּל) for this entry, which is 7921 (שָׁכֹל): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB10128.14 | headword letters (OpenScriptures שִׁמְרֹנִי; Strong's 8117) |
| BDB10223.1 | Strong's 8160 (שָׁעָה) for this entry, which is 8180 (שַׁעַר): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB10285.11 | headword letters (OpenScriptures שֶׁ֫צֶף; Strong's 8241) |
| BDB10376.0 | Strong's 8339 (שֵׁשְׁבַּצַּר), 40 (no such number) for this entry, which is 8338 (שָׁשָׁא): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB10376.1 | Strong's 8329 (שֶׁרֶשׁ) for this entry, which is 8339 (שֵׁשְׁבַּצַּר): tagged in 3 of its cited verses (Aquifer's in 0) |
| BDB10447.2 | headword letters (OpenScriptures תַּהְפֻּכָה; Strong's 8419) |
| BDB10458.12 | headword letters (OpenScriptures תוקהת; Strong's 8445) |
| BDB10541.3 | headword letters (OpenScriptures תּוֹלָעִי; Strong's 8440) |
| BDB10541.6 | headword letters (OpenScriptures מְתַלְּעוֹת; Bible text) |
| BDB10570.5 | Strong's 8470 (תַּחֲנִי) for this entry, which is 8490 (תִּימָרָה): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB10582.0 | Strong's 3496 (יַתְנִיאֵל) for this entry, which is 8567 (תָּנָה): tagged in 2 of its cited verses (Aquifer's in 0) |
| BDB10584.1 | Strong's 8751 (no such number) for this entry, which is 8571 (תְּנוּךְ): tagged in 8 of its cited verses (Aquifer's in 0) |
| BDB10584.3 | Strong's 8751 (no such number) for this entry, which is 8574 (תַּנּוּר): tagged in 21 of its cited verses (Aquifer's in 0) |
| BDB10584.4 | Strong's value: 8751 for 8575 (תַּנְחוּם, 8576 תַּנְחֻמֶת), the transposition this article has throughout |
| BDB10640.12 | headword letters (OpenScriptures תִּרְזָה; Strong's 8645) |
| BDB10640.13 | Strong's 8648 (תְּרֵין) for this entry, which is 8646 (תֶּרַח): tagged in 13 of its cited verses (Aquifer's in 0) |
| BDB10640.23 | headword letters (OpenScriptures תַּרְשִׁישׁ; Strong's 8659) |
| BDB10701.0 | Strong's 259 (אֶחָד) for this entry, which is 2298 (חַד): tagged in 15 of its cited verses (Aquifer's in 1) |
| BDB10702.1 | headword letters (OpenScriptures אַח; Strong's 252) |
| BDB10807.0 | headword letters (OpenScriptures בְּנָה; Strong's 1129) |
| BDB10832.4 | headword letters (OpenScriptures גְּדָֽבְרַיָּא; section ג) |
| BDB10837.0 | headword letters (OpenScriptures גְּדַד; Strong's 1414) |
| BDB10839.0 | headword letters (OpenScriptures גֵּוָה; Strong's 1467) |
| BDB10885.0 | headword letters (OpenScriptures דְּכַר; Strong's 1798) |
| BDB10968.2 | headword letters (OpenScriptures חֵ֫לֶם; Strong's 2472; Strong's 2493) |
| BDB10971.3 | headword letters (OpenScriptures חֱמָא; Strong's 2528) |
| BDB10993.0 | headword letters (OpenScriptures חשׁך; Strong's 2822) |
| BDB11006.0 | headword letters (OpenScriptures טְעֵם; Strong's 2940; Strong's 2941; Strong's 2942) |
| BDB11015.0 | headword letters (OpenScriptures יְדַע; Strong's 3045; Strong's 3046) |
| BDB11017.3 | headword missing (Strong’s 3118 יוֹם) |
| BDB11037.3 | headword letters (OpenScriptures יְרַח; Strong's 3391; Strong's 3393) |
| BDB11070.0 | headword letters (OpenScriptures כְּפַת; Strong's 3729) |
| BDB11070.1 | headword letters (OpenScriptures כְּרָא; Strong's 3735) |
| BDB11070.3 | headword letters (OpenScriptures כָּרוֹז; Strong's 3744) |
| BDB11093.1 | headword letters (OpenScriptures לֵוָי; Strong's 3878; Strong's 3879) |
| BDB11100.0 | Strong's value: letter l for the digit 1 |
| BDB11101.3 | headword letters (OpenScriptures מְגִלָּה; Strong's 4040) |
| BDB11116.1 | headword letters (OpenScriptures מִישָׁאֵל; Strong's 4332; Strong's 4333) |
| BDB11136.2 | headword letters (OpenScriptures מִנְיָן; Strong's 4510) |
| BDB11139.5 | Strong's 4576 (מַעְדֵּר) for this entry, which is 4756 (מָרֵא): tagged in 4 of its cited verses (Aquifer's in 0) |
| BDB11139.9 | headword letters (OpenScriptures מְרַט; Strong's 4803; Strong's 4804) |
| BDB11155.1 | headword letters (OpenScriptures נְבִיא; Strong's 5029; Strong's 5030) |
| BDB11178.0 | Strong's value: letter l for the digit 1 |
| BDB11178.1 | headword letters (OpenScriptures נִיחוֹחַ; Strong's 5207; Strong's 5208) |
| BDB11182.0 | headword letters (OpenScriptures נְסַח; Strong's 5255; Strong's 5256) |
| BDB11187.0 | headword letters (OpenScriptures נְפַק; Strong's 5312) |
| BDB11194.4 | headword letters (OpenScriptures נִשְׁתְּוָן; Strong's 5406; Strong's 5407) |
| BDB11216.2 | headword letters (OpenScriptures סַרְבָּל; Strong's 5622) |
| BDB11283.2 | Strong's 6611 (פְּתַחְיָה), 6212 (עֶשֶׂב) for this entry, which is 6211 (עָשׁ): tagged in 4 of its cited verses (Aquifer's in 0) |
| BDB11286.7 | headword letters (OpenScriptures פֶּחָר; Strong's 6353) |
| BDB11308.2 | headword letters (OpenScriptures פַּרְסַי; Strong's 6543) |
| BDB11324.2 | headword letters (OpenScriptures צַד; Strong's 6654; Strong's 6655) |
| BDB11350.4 | headword letters (OpenScriptures קיתרס; Strong's 7030) |
| BDB11359.2 | headword letters (OpenScriptures קְצָת; Strong's 7118) |
| BDB11411.1 | headword letters (OpenScriptures שַׂגִּיא; Strong's 7690) |
| BDB11411.2 | Strong's 7717 (שָׂהֵד), 5707 (עֵד) for this entry, which is 3026 (יְגַר שַׂהֲדוּתָא): tagged in 1 of its cited verses (Aquifer's in 0) |
| BDB11427.0 | headword letters (OpenScriptures שְׁבַח; Strong's 7623; Strong's 7624) |
| BDB11519.0 | headword letters (OpenScriptures תְּקַל; Strong's 8625) |
| BDB04465.0 | text left out: the Piel of כלה (abridged, from OpenScriptures) |
| BDB06337.0 | text left out: the Niphal of נשא (abridged, from OpenScriptures) |
| BDB02452.0 | text left out: the Hiphil of הס (abridged, from OpenScriptures) |
| BDB00590.0 | markup: a verb-stem label left unmarked |
| BDB00590.0 | markup: a verb-stem label left unmarked |
| BDB06038.0 | markup: a verb-stem label left unmarked |
| BDB06038.0 | markup: a verb-stem label left unmarked |
| BDB10803.0 | markup: a verb-stem label left unmarked |
| BDB10792.0 | markup: a verb-stem label left unmarked |
| BDB00611.0 | markup: a verb-stem label left unmarked |
| BDB00620.0 | markup: a verb-stem label left unmarked |
| BDB07237.0 | markup: a verb-stem label left unmarked |

### Optional letters stored in visual order (682)

Rule 3 of MODULE.md; stored → as read.

| Sub-entry | Stored | Read |
|---|---|---|
| BDB00080.2 | בֶן צָן(אֲ) | (אֲ)בֶן צָן |
| BDB00129.1 | א(הָ)בְּנֵי | בְּנֵי(הָ)א |
| BDB00221.13 | צענים(ב) | (ב)צענים |
| BDB00288.1 | ז(א)הַלָּ | הַלָּ(א)ז |
| BDB00291.8 | יזַנְיָהוּ(וִ) | (וִ)יזַנְיָהוּ |
| BDB00291.8 | יזַנְיָה(וִ) | (וִ)יזַנְיָה |
| BDB00317.31 | חִיאֵל(אֲ) | (אֲ)חִיאֵל |
| BDB00361.3 | (ל)בֶּן אִישׁ חַיִ | בֶּן אִישׁ חַיִ(ל) |
| BDB00371.6 | אַ(הָ) | (הָ)אַ |
| BDB00371.6 | דּוֺר(הַ) | (הַ)דּוֺר |
| BDB00371.6 | אַחֲרֹנִים(הָ) | (הָ)אַחֲרֹנִים |
| BDB00399.2 | (ו)איך תאמר | איך תאמר(ו) |
| BDB00416.0 | אֹיְבִי(אוֺיְבִי) | (אוֺיְבִי)אֹיְבִי |
| BDB00473.0 | גִּיל(אֱלֵ־י)אֶ־ל | אֶ־ל(אֱלֵ־י)גִּיל |
| BDB00480.3 | אלהים(ה)בני | בני(ה)אלהים |
| BDB00480.3 | נכר(ה)אלהי | אלהי(ה)נכר |
| BDB00480.3 | אלהים(ה)גן | גן(ה)אלהים |
| BDB00480.3 | (ברית)ארון | ארון(ברית) |
| BDB00548.3 | ם(י)אֵלִ | אֵלִ(י)ם |
| BDB00590.2 | (ו)אָמֵן | אָמֵן(ו) |
| BDB00620.0 | אֲמֹר(הַ) | (הַ)אֲמֹר |
| BDB00678.1 | אִשָּׁה(הָ)בַּעַל | בַּעַל(הָ)אִשָּׁה |
| BDB00825.1 | (הַ)אַרְזֵי | אַרְזֵי(הַ) |
| BDB00879.0 | אֵשׁ(הָ)עַמּוּד | עַמּוּד(הָ)אֵשׁ |
| BDB00879.0 | (לְ)הֶעֱבִיר בֵּן בָּאֵשׁ | הֶעֱבִיר בֵּן בָּאֵשׁ(לְ) |
| BDB00879.1 | אשׁתם(מ) | (מ)אשׁתם |
| BDB00879.2 | (הוא)אשׁה | אשׁה(הוא) |
| BDB00888.4 | אַשְׁדּוֺדִים(הָ) | (הָ)אַשְׁדּוֺדִים |
| BDB00929.1 | אִישׁ(הָ) | (הָ)אִישׁ |
| BDB00979.1 | מַיִם(ה)בְּאֵר | בְּאֵר(ה)מַיִם |
| BDB01007.10 | בַּדִּים(הַ)לבושׁ | לבושׁ(הַ)בַּדִּים |
| BDB01088.3 | פָּנִים(ה)בּשֶׁת | בּשֶׁת(ה)פָּנִים |
| BDB01159.0 | בַּ֫יְתָה(ה) | (ה)בַּ֫יְתָה |
| BDB01220.5 | כרי(ב) | (ב)כרי |
| BDB01241.7 | בליעל(ה) | (ה)בליעל |
| BDB01286.0 | הִנֹּם(בני)בֶּ־ן | בֶּ־ן(בני)הִנֹּם |
| BDB01286.0 | יּוֺנָה(הַ)בְּנֵי | בְּנֵי(הַ)יּוֺנָה |
| BDB01286.0 | חַיִל(בני)בֶּ־ן | בֶּ־ן(בני)חַיִל |
| BDB01286.19 | מֶּלֶךְ(הַ)בַּ־ת | בַּ־ת(הַ)מֶּלֶךְ |
| BDB01332.1 | (הֵסֵח)שוּח | שוּח(הֵסֵח) |
| BDB01366.0 | (מישראל)ובערת הרע מקרבך | ובערת הרע מקרבך(מישראל) |
| BDB01366.8 | (וּ)מַעֲשֵיָה | מַעֲשֵיָה(וּ) |
| BDB01395.9 | (ערי)עיר | עיר(ערי) |
| BDB01416.4 | יבק(ה)מַעֲבַר | מַעֲבַר(ה)יבק |
| BDB01427.2 | (מוֺסָרוֺ)נַשְּׁקוּ מוֺסֵרוֺ | נַשְּׁקוּ מוֺסֵרוֺ(מוֺסָרוֺ) |
| BDB01578.5 | גבול(ה) | (ה)גבול |
| BDB01603.4 | גִּבְעָ֫תָה(הַ) | (הַ)גִּבְעָ֫תָה |
| BDB01615.5 | צָבָא(ה) | (ה)צָבָא |
| BDB01651.4 | גָּדֹל(הַ)דָּבָר | דָּבָר(הַ)גָּדֹל |
| BDB01651.4 | אִישׁ גָּדוֺל(הָ) | (הָ)אִישׁ גָּדוֺל |
| BDB01651.4 | גְּדוֺלִים(הַ) | (הַ)גְּדוֺלִים |
| BDB01651.4 | גְּדֹלָיו(כָּ־ל) | (כָּ־ל)גְּדֹלָיו |
| BDB01651.4 | גָּדוֺל(הַ)אֵל | אֵל(הַ)גָּדוֺל |
| BDB01651.4 | מִקָּטֹן וְעַד גָּדוֺל(לְ) | (לְ)מִקָּטֹן וְעַד גָּדוֺל |
| BDB01651.4 | כְּנָפַיִם(הַ)גְּדֹל | גְּדֹל(הַ)כְּנָפַיִם |
| BDB01734.2 | (אַרְיֵה)גּוּר | גּוּר(אַרְיֵה) |
| BDB01785.0 | גִיחו(בְּ) | (בְּ)גִיחו |
| BDB01843.2 | תִּשְׁבֵּה ג(מִ) | (מִ)תִּשְׁבֵּה ג |
| BDB01847.0 | גָּֽלִשׁוּ(שֶׁ) | (שֶׁ)גָּֽלִשׁוּ |
| BDB01847.0 | (הר)מ | מ(הר) |
| BDB01855.0 | רע(ה) | (ה)רע |
| BDB01896.1 | (חֶרֶס)תִּמְנַת־סֶרַח | תִּמְנַת־סֶרַח(חֶרֶס) |
| BDB01950.1 | (וּמִשַּׁמְנָהּ)מִגִּרְשָהּ | מִגִּרְשָהּ(וּמִשַּׁמְנָהּ) |
| BDB02002.0 | ישׁרים(מ) | (מ)ישׁרים |
| BDB02002.0 | (ים)שׁקר | שׁקר(ים) |
| BDB02002.0 | דבר פי(י) | (י)דבר פי |
| BDB02002.0 | (כל)אל | אל(כל) |
| BDB02002.0 | (אֵת הַקּוֺל)שָׁמַע | שָׁמַע(אֵת הַקּוֺל) |
| BDB02002.1 | מֶּלֶח(הַ) | (הַ)מֶּלֶח |
| BDB02002.1 | (היה)אמת | אמת(היה) |
| BDB02002.1 | (לא)דבר | דבר(לא) |
| BDB02002.1 | (ה)שִּׁירָ | שִּׁירָ(ה) |
| BDB02002.1 | (הַ)דִּבְרֵי | דִּבְרֵי(הַ) |
| BDB02002.1 | סֵפֶר(ה) | (ה)סֵפֶר |
| BDB02002.1 | שׁקר(ה) | (ה)שׁקר |
| BDB02002.1 | (י)דבר | דבר(י) |
| BDB02081.3 | (דּוֺר)עֵין־דֹּר | עֵין־דֹּר(דּוֺר) |
| BDB02109.10 | (ים)נשיא | נשיא(ים) |
| BDB02157.0 | (אל)נָתַן דָּם על | נָתַן דָּם על(אל) |
| BDB02158.1 | (אֵשׁ)דְּמוּת כְּמַרְאֵה | דְּמוּת כְּמַרְאֵה(אֵשׁ) |
| BDB02233.0 | אלהים(ה)דרשׁ | דרשׁ(ה)אלהים |
| BDB02311.5 | שׁ להבת יה(א) | (א)שׁ להבת יה |
| BDB02311.6 | הוּא(י) | (י)הוּא |
| BDB02385.0 | הֵיכָל(הַ) | (הַ)הֵיכָל |
| BDB02401.0 | הָֽלְכוּא(הֶ) | (הֶ)הָֽלְכוּא |
| BDB02401.0 | הִתְהַלֵּךְ(לְ) | (לְ)הִתְהַלֵּךְ |
| BDB02428.0 | מִָים הָהֵמָּה(הַ)בַּ | בַּ(הַ)מִָים הָהֵמָּה |
| BDB02444.5 | בֶן־ה(גֵּיא)גֵּי | גֵּי(גֵּיא)בֶן־ה |
| BDB02487.1 | הר(ה) | (ה)הר |
| BDB02530.1 | תּוֺדָה(הַ) | (הַ)תּוֺדָה |
| BDB02530.3 | נחשׁת(ה) | (ה)נחשׁת |
| BDB02621.0 | י(אלהים) | (אלהים)י |
| BDB02621.0 | הַזְכְּיר(ל) | (ל)הַזְכְּיר |
| BDB02621.4 | זְכָרִים(ה) | (ה)זְכָרִים |
| BDB02621.4 | זכרים(ה) | (ה)זכרים |
| BDB02621.4 | רם(כ)אנתַים פאו דַ | אנתַים פאו דַ(כ)רם |
| BDB02621.8 | זכרון(ה)מִנְחַת | מִנְחַת(ה)זכרון |
| BDB02654.0 | אֲזַמְּרָה(וַ) | (וַ)אֲזַמְּרָה |
| BDB02654.1 | (י)זִמְרָתִ | זִמְרָתִ(י) |
| BDB02675.0 | אשׁה(ה) | (ה)אשׁה |
| BDB02675.0 | נות(ו)ז | ז(ו)נות |
| BDB02675.0 | נה(ו)ז | ז(ו)נה |
| BDB02701.1 | (ך)פאת זקנ | פאת זקנ(ך) |
| BDB02701.6 | בֵּן לִזְקֻנָיו(ילדה) | (ילדה)בֵּן לִזְקֻנָיו |
| BDB02722.7 | (י)הַיִּזְרָחִ | הַיִּזְרָחִ(י) |
| BDB02722.9 | שׁמשׁ(ה) | (ה)שׁמשׁ |
| BDB02735.1 | (יך)צֶאֱצָא | צֶאֱצָא(יך) |
| BDB02748.0 | מזבה(ה)על | על(ה)מזבה |
| BDB02750.0 | י(ה)זְרִירוֺ | זְרִירוֺ(ה)י |
| BDB02818.1 | מצות(ה)חג | חג(ה)מצות |
| BDB02818.1 | ף(י)חג האס | חג האס(י)ף |
| BDB02818.1 | ת(ו)חג הסכ | חג הסכ(ו)ת |
| BDB02825.1 | סלע(ה) | (ה)סלע |
| BDB02889.0 | חוּל(לָ) | (לָ)חוּל |
| BDB02889.1 | חול יַמִּים(מ) | (מ)חול יַמִּים |
| BDB02902.1 | ח(הַ)גִּבּוֺר | גִּבּוֺר(הַ)ח |
| BDB02902.1 | ח(הַ)גִּבּוֺרֵי | גִּבּוֺרֵי(הַ)ח |
| BDB02902.1 | חֲיָלִים(הַ) | (הַ)חֲיָלִים |
| BDB02902.1 | ח(הַ)בֶּ־ן | בֶּ־ן(הַ)ח |
| BDB02902.1 | ח(הַ)בְּנֵי | בְּנֵי(הַ)ח |
| BDB02902.6 | ס על(ו)תח | תח(ו)ס על |
| BDB02917.2 | (ך)אֵשֶׁח חיק | אֵשֶׁח חיק(ך) |
| BDB02946.0 | (יס)דבר | דבר(יס) |
| BDB02946.2 | (ים)נבא | נבא(ים) |
| BDB02946.3 | (ים)דבר | דבר(ים) |
| BDB02946.6 | (א)גּי | גּי(א) |
| BDB02946.6 | לַיְלָה(וֺת)חֶזְיוֺנ | חֶזְיוֺנ(וֺת)לַיְלָה |
| BDB03007.1 | (אַתֶּם)האדמה כל־הימים אשׁר הֵם | האדמה כל־הימים אשׁר הֵם(אַתֶּם) |
| BDB03007.1 | חַיִים(ה)אֶרֶץ | אֶרֶץ(ה)חַיִים |
| BDB03007.3 | יער(ב)חיתו | חיתו(ב)יער |
| BDB03007.6 | (רוּחַ)נִשְׁמַת | נִשְׁמַת(רוּחַ) |
| BDB03007.6 | חַיִּים(ה)עֵץ | עֵץ(ה)חַיִּים |
| BDB03007.6 | חַיִּים(ה) | (ה)חַיִּים |
| BDB03051.2 | (י)חלד | חלד(י) |
| BDB03082.3 | (ו)קָרַע לוֺ חַלּוֺנָי | קָרַע לוֺ חַלּוֺנָי(ו) |
| BDB03279.1 | חֶסֶד(הַ)שׁמר הַבְּרִית וְ | שׁמר הַבְּרִית וְ(הַ)חֶסֶד |
| BDB03286.0 | חוסים בו(כל ה)מגן הוא ל | מגן הוא ל(כל ה)חוסים בו |
| BDB03324.0 | (לא)בחר באשׁר | בחר באשׁר(לא) |
| BDB03324.0 | (ים)זבח | זבח(ים) |
| BDB03366.1 | ח(הֶ) | (הֶ)ח |
| BDB03393.1 | (ים)דבר | דבר(ים) |
| BDB03393.2 | (ם)הגוי | הגוי(ם) |
| BDB03393.2 | ח(ו)מצות | מצות(ו)ח |
| BDB03429.2 | אַף(הָ)חֳרִי | חֳרִי(הָ)אַף |
| BDB03452.0 | (י)וְהַחֲרַמְתְּ | וְהַחֲרַמְתְּ(י) |
| BDB03476.1 | (ן)חַרפ | חַרפ(ן) |
| BDB03536.0 | (ה)רע | רע(ה) |
| BDB03536.1 | ד(ו)האפ | האפ(ו)ד |
| BDB03536.8 | (ו)חשׁביה | חשׁביה(ו) |
| BDB03561.1 | מִשְׁפָּט(ה)חשֶׁן | חשֶׁן(ה)מִשְׁפָּט |
| BDB03571.4 | חֵת(־)בְּנוֺת | בְּנוֺת(־)חֵת |
| BDB03571.5 | (ם)הַחִתִּי | הַחִתִּי(ם) |
| BDB03583.3 | ח(־)דֶּרֶח | דֶּרֶח(־)ח |
| BDB03587.0 | (גַּל)גַּן | גַּן(גַּל) |
| BDB03635.0 | (ות)מֵעונ | מֵעונ(ות) |
| BDB03635.0 | ת(ו)מִטּמא | מִטּמא(ו)ת |
| BDB03640.1 | טוב בע(ה) | (ה)טוב בע |
| BDB03640.1 | הטוב(כ) | (כ)הטוב |
| BDB03640.1 | הישׁר בע(כ)ו | ו(כ)הישׁר בע |
| BDB03640.1 | דבר(ה)טוב | טוב(ה)דבר |
| BDB03640.1 | טובה על(ה)יד | יד(ה)טובה על |
| BDB03640.1 | טובה(ה)רוחךָ | רוחךָ(ה)טובה |
| BDB03640.1 | (ים)הטוב | הטוב(ים) |
| BDB03640.1 | (ים)הדבר | הדבר(ים) |
| BDB03640.1 | (ים)טוב | טוב(ים) |
| BDB03640.1 | (ה)טוב | טוב(ה) |
| BDB03640.1 | (ה)דֶּרֶח | דֶּרֶח(ה) |
| BDB03640.2 | ת(ו)ברכ | ברכ(ו)ת |
| BDB03640.4 | (ב)טוּב לב | טוּב לב(ב) |
| BDB03640.5 | ט(ה) | (ה)ט |
| BDB03688.1 | ט(ה)הודיע בין | הודיע בין(ה)ט |
| BDB03698.0 | טֹעֲיָה(כְּ) | (כְּ)טֹעֲיָה |
| BDB03744.0 | (־)יוּבַל | יוּבַל(־) |
| BDB03744.1 | מָיִם(־)יִבְלֵי | יִבְלֵי(־)מָיִם |
| BDB03744.7 | בלים(ו)י | י(ו)בלים |
| BDB03744.7 | (ה)שׁוֺפרוֺת | שׁוֺפרוֺת(ה) |
| BDB03765.0 | יבשׁ(בִּ) | (בִּ)יבשׁ |
| BDB03765.1 | יבֵשִׁים(וִ) | (וִ)יבֵשִׁים |
| BDB03775.1 | יגוֺנְָ(מִ) | (מִ)יגוֺנְָ |
| BDB03797.0 | (וֺ)יַד־יְמִינ | יַד־יְמִינ(וֺ) |
| BDB03797.0 | (וֺ)יַד שְמאֹל | יַד שְמאֹל(וֺ) |
| BDB03797.0 | (יו)ורגל | ורגל(יו) |
| BDB03797.0 | (יו)יד | יד(יו) |
| BDB03797.0 | ם(כ)מִשְׁלַח יד | מִשְׁלַח יד(כ)ם |
| BDB03797.0 | (ים)נשא יד | נשא יד(ים) |
| BDB03797.0 | זְרוֺעַ נְטוּיָה(בִ)יָד חֲזָקָה וּ | יָד חֲזָקָה וּ(בִ)זְרוֺעַ נְטוּיָה |
| BDB03797.0 | (ו)עלי | עלי(ו) |
| BDB03797.0 | (יו)טוֺבָה על | טוֺבָה על(יו) |
| BDB03797.0 | (יו)אלה | אלה(יו) |
| BDB03797.0 | (י)עַל־יד | עַל־יד(י) |
| BDB03797.0 | (היאר)עַל־יַד | עַל־יַד(היאר) |
| BDB03797.0 | (אדום)עַל־יְדֵי | עַל־יְדֵי(אדום) |
| BDB03809.0 | ת(ו)הוד | הוד(ו)ת |
| BDB03809.2 | ת(ה)זבח | זבח(ה)ת |
| BDB03809.2 | (י)זבת זבח | זבת זבח(י) |
| BDB03809.2 | (ם)מבאי | מבאי(ם) |
| BDB03862.0 | (מִלֻּאֵיכֶם)יְמֵי | יְמֵי(מִלֻּאֵיכֶם) |
| BDB03862.0 | אַחֲרִית(ב) | (ב)אַחֲרִית |
| BDB03862.0 | יוֺם מָחָר(בְּ) | (בְּ)יוֺם מָחָר |
| BDB03862.0 | יום(ה)עַד | עַד(ה)יום |
| BDB03866.1 | יוֺנִים(ה)בְּנֵי | בְּנֵי(ה)יוֺנִים |
| BDB03890.8 | (וּ)יְחִזְקִיָּה | יְחִזְקִיָּה(וּ) |
| BDB03910.3 | ייחר(ו) | (ו)ייחר |
| BDB03918.0 | אשׁר דבּרוּ(כל)הֵטִיבוּ | הֵטִיבוּ(כל)אשׁר דבּרוּ |
| BDB03918.0 | נַגֵּן(לְ) | (לְ)נַגֵּן |
| BDB03931.3 | (וּ)יְכָנְיָח | יְכָנְיָח(וּ) |
| BDB03935.0 | (יֹום)יֵלֶד | יֵלֶד(יֹום) |
| BDB03962.1 | (לָלֶכֶת)נטה | נטה(לָלֶכֶת) |
| BDB03962.5 | (ם)יד | יד(ם) |
| BDB03962.5 | (ם)רגל | רגל(ם) |
| BDB03997.0 | (לי)לך | לך(לי) |
| BDB04000.0 | סּוֺר(י)יִ | יִ(י)סּוֺר |
| BDB04005.1 | ע(ה)נְשִיאֵי | נְשִיאֵי(ה)ע |
| BDB04005.2 | (ימי)יוֺם | יוֺם(ימי) |
| BDB04044.1 | עֵצָה(יְ) | (יְ)עֵצָה |
| BDB04049.1 | יער(ה)עֲצֵי | עֲצֵי(ה)יער |
| BDB04083.0 | הִתְיַצֵּב(מֵ) | (מֵ)הִתְיַצֵּב |
| BDB04094.0 | י(ה)כְּלִי | כְּלִי(ה)י |
| BDB04094.1 | (ב)ת לב | ת לב(ב) |
| BDB04094.1 | (ו)יצר מחשׁב | יצר מחשׁב(ו) |
| BDB04120.0 | (־נָא)תִּיקַר | תִּיקַר(־נָא) |
| BDB04120.2 | אִישׁ(הָ) | (הָ)אִישׁ |
| BDB04130.0 | ראו וי(י) | (י)ראו וי |
| BDB04130.0 | (אלהים)מלפני | מלפני(אלהים) |
| BDB04130.0 | אלהים(ה) | (ה)אלהים |
| BDB04130.0 | נוראות(ה) | (ה)נוראות |
| BDB04130.0 | גָּדוֺל(ה) | (ה)גָּדוֺל |
| BDB04130.0 | נוֺרָא(ה)ו | ו(ה)נוֺרָא |
| BDB04130.2 | (ה)רעד | רעד(ה) |
| BDB04130.4 | (ים)גּדול | גּדול(ים) |
| BDB04130.4 | מ(ה) | (ה)מ |
| BDB04140.0 | (אֵשׁ)תֵּ֫רֶד | תֵּ֫רֶד(אֵשׁ) |
| BDB04140.0 | רְדָה(מֵ) | (מֵ)רְדָה |
| BDB04140.0 | יֹּרֶ֫דֶת(הַ) | (הַ)יֹּרֶ֫דֶת |
| BDB04140.0 | תוֺרִדֵנִי(הֲ) | (הֲ)תוֺרִדֵנִי |
| BDB04140.0 | ל(וֺ)שְׁא | שְׁא(וֺ)ל |
| BDB04144.0 | ת(וֺ)לִיר | לִיר(וֺ)ת |
| BDB04144.0 | רִים(וֺ)י | י(וֺ)רִים |
| BDB04166.3 | מוֺת(א)רָ | רָ(א)מוֺת |
| BDB04186.0 | רְשִׁים(וֺ)י | י(וֺ)רְשִׁים |
| BDB04186.0 | יּוֺרֵשׁ(הַ) | (הַ)יּוֺרֵשׁ |
| BDB04186.0 | רֶשׁ(וֺ)וִיּ֫ | וִיּ֫(וֺ)רֶשׁ |
| BDB04194.0 | רַשְׁתִּי(וֺ)מ | מ(וֺ)רַשְׁתִּי |
| BDB04201.0 | שׁב(וֺ)י | י(וֺ)שׁב |
| BDB04201.0 | שֶׁבֶת(וֺ)י | י(וֺ)שֶׁבֶת |
| BDB04201.0 | שָׁבֶת(וֺ)י | י(וֺ)שָׁבֶת |
| BDB04201.0 | שֶׁבֶת֯י(וֺ)י | י(וֺ)שֶׁבֶת֯י |
| BDB04201.0 | (י)לִימִינוֺ | לִימִינוֺ(י) |
| BDB04201.0 | כְּרוּבִים(הַ)ישֵׁב | ישֵׁב(הַ)כְּרוּבִים |
| BDB04201.0 | שַׁבְתִּים(וֺ)וְה | וְה(וֺ)שַׁבְתִּים |
| BDB04201.0 | שִׁיבוּ(וֺ)ה | ה(וֺ)שִׁיבוּ |
| BDB04201.0 | שִׁיב(וֺ)ה | ה(וֺ)שִׁיב |
| BDB04222.1 | יִשַׁי(וְ) | (וְ)יִשַׁי |
| BDB04222.1 | ד(י)דָּוִ | דָּוִ(י)ד |
| BDB04222.3 | (וּ)יִשִּׁיָּה | יִשִּׁיָּה(וּ) |
| BDB04226.4 | (וּ)יִשְׁמַעְיָה | יִשְׁמַעְיָה(וּ) |
| BDB04238.0 | משע(ב) | (ב)משע |
| BDB04238.6 | שׁוּעַ(אֲבִי) | (אֲבִי)שׁוּעַ |
| BDB04238.6 | שׁוּעַ(אֱלִי) | (אֱלִי)שׁוּעַ |
| BDB04259.1 | ישׁר בעיני(ה) | (ה)ישׁר בעיני |
| BDB04259.1 | ישׁר בעיוי(ה)טוב ו | טוב ו(ה)ישׁר בעיוי |
| BDB04259.1 | יָשָׁר(ה) | (ה)יָשָׁר |
| BDB04259.2 | (ו)בישׁר | בישׁר(ו) |
| BDB04259.6 | מ(ב) | (ב)מ |
| BDB04259.7 | (ים)הר | הר(ים) |
| BDB04318.0 | (ב)לב | לב(ב) |
| BDB04318.2 | יֹתֶרֶת(ה) | (ה)יֹתֶרֶת |
| BDB04318.5 | נְכָסִים וְכ(וּ)עשֶׁר | עשֶׁר(וּ)נְכָסִים וְכ |
| BDB04335.2 | ארץ(ה)כִּבְרַת | כִּבְרַת(ה)ארץ |
| BDB04367.1 | בָּמוֺת(הַ) | (הַ)בָּמוֺת |
| BDB04367.1 | כהנים(ה) | (ה)כהנים |
| BDB04367.1 | כהנים(ה) | (ה)כהנים |
| BDB04367.1 | מִשְׁנֶה כֹּהֵן(ה) | (ה)מִשְׁנֶה כֹּהֵן |
| BDB04431.0 | (בָּהּ)יְכַ֫חֶשּׁ | יְכַ֫חֶשּׁ(בָּהּ) |
| BDB04438.1 | (ך)אשׁר ביד | אשׁר ביד(ך) |
| BDB04452.1 | כ(ה)בֵּית | בֵּית(ה)כ |
| BDB04465.9 | (כֵּלָיו)נשֵֹׁא כֵלִים | נשֵֹׁא כֵלִים(כֵּלָיו) |
| BDB04465.9 | שִּׁיר(הַ) | (הַ)שִּׁיר |
| BDB04465.9 | (ליהוה)בִּכְלֵי עֹז | בִּכְלֵי עֹז(ליהוה) |
| BDB04465.9 | יּוֺצֵר(הַ) | (הַ)יּוֺצֵר |
| BDB04542.1 | בָּד(הַ)מִכְנְסֵי | מִכְנְסֵי(הַ)בָּד |
| BDB04544.2 | (־)אֶרֶץ | אֶרֶץ(־) |
| BDB04544.4 | כְּנַעֲנִי(הַ) | (הַ)כְּנַעֲנִי |
| BDB04544.4 | כְּנַעֲנִים(הַ) | (הַ)כְּנַעֲנִים |
| BDB04544.4 | (י)עֲמָלֵקִ | עֲמָלֵקִ(י) |
| BDB04544.5 | כְנַעֲנִיֵּי(לִ) | (לִ)כְנַעֲנִיֵּי |
| BDB04544.5 | כֵן עֲנִיֵּי(לָ) | (לָ)כֵן עֲנִיֵּי |
| BDB04551.1 | צִפּוֺר כָּל־כ(עֵיט) | (עֵיט)צִפּוֺר כָּל־כ |
| BDB04554.1 | (א)כינאר | כינאר(א) |
| BDB04592.1 | כּ(הַ)כִּכַּר | כִּכַּר(הַ)כּ |
| BDB04596.0 | סֵנִי(י)הַכְעִ | הַכְעִ(י)סֵנִי |
| BDB04596.0 | (יו)יד | יד(יו) |
| BDB04596.0 | (י)במעש | במעש(י) |
| BDB04596.0 | (ה)בכל מעש | בכל מעש(ה) |
| BDB04596.0 | (ו)להכעיס | להכעיס(ו) |
| BDB04596.0 | (ה)עשה הרע | עשה הרע(ה) |
| BDB04596.0 | (ים)אשׁר הכעיס כעס | אשׁר הכעיס כעס(ים) |
| BDB04610.0 | כְּפוּפִים(הַ) | (הַ)כְּפוּפִים |
| BDB04613.3 | כ(ה)יוֺם | יוֺם(ה)כ |
| BDB04658.7 | (וּוָן)אַרְגָּמָן | אַרְגָּמָן(וּוָן) |
| BDB04668.1 | (יו)כרע | כרע(יו) |
| BDB04668.1 | (ה)ו | ו(ה) |
| BDB04668.1 | (ו)קרב | קרב(ו) |
| BDB04679.0 | ת(וֺ)כְּרֻת | כְּרֻת(וֺ)ת |
| BDB04679.0 | גּוֺיִם(הַ) | (הַ)גּוֺיִם |
| BDB04704.0 | (ות)עַל־לוּח | עַל־לוּח(ות) |
| BDB04704.0 | (אֶ־ל)ספר וישׁלח | ספר וישׁלח(אֶ־ל) |
| BDB04704.0 | (א)רִבּוֺ | רִבּוֺ(א) |
| BDB04730.0 | (ך)לאהליו | לאהליו(ך) |
| BDB04730.0 | (לנגיד)משׁח למלך | משׁח למלך(לנגיד) |
| BDB04730.0 | (הקים)קום | קום(הקים) |
| BDB04730.0 | (מָה)מִי | מִי(מָה) |
| BDB04730.0 | (הַמַּעְבָּרוֺת)לָכַד הַמַּיִם | לָכַד הַמַּיִם(הַמַּעְבָּרוֺת) |
| BDB04730.0 | (אֵין)יֵשׁ | יֵשׁ(אֵין) |
| BDB04730.0 | (יָמִים)לְקֵץ שָׁנִים | לְקֵץ שָׁנִים(יָמִים) |
| BDB04730.0 | (עֶרֶב)בֹּקֶר | בֹּקֶר(עֶרֶב) |
| BDB04730.0 | (הַ)לִפְנוֺת | לִפְנוֺת(הַ) |
| BDB04732.0 | (הֵמָּה)הֲלאֹ הֵם | הֲלאֹ הֵם(הֵמָּה) |
| BDB04745.1 | אלהים(ה) | (ה)אלהים |
| BDB04745.2 | עֲבֹדָה(הָ) | (הָ)עֲבֹדָה |
| BDB04760.1 | (עִם)שָׁלֵם | שָׁלֵם(עִם) |
| BDB04760.2 | (י)עקּשׁ | עקּשׁ(י) |
| BDB04760.2 | רוּת לֵב(י)שְׁרִ | שְׁרִ(י)רוּת לֵב |
| BDB04836.5 | (־)בְּנֵי | בְּנֵי(־) |
| BDB04836.5 | (־)בְּנֵי | בְּנֵי(־) |
| BDB04870.3 | מ(ה)כְּלֵי | כְּלֵי(ה)מ |
| BDB04874.1 | פָּנִים(הַ) | (הַ)פָּנִים |
| BDB04874.1 | בִּכֻּרִים(הַ) | (הַ)בִּכֻּרִים |
| BDB04887.3 | ללה(ב) | (ב)ללה |
| BDB04977.0 | ת(וֺ)מֵא | מֵא(וֺ)ת |
| BDB04977.0 | מּ(הַ)שָרֵי | שָרֵי(הַ)מּ |
| BDB05140.4 | מוֺתָן(לְ) | (לְ)מוֺתָן |
| BDB05175.0 | מֹחוֺת(לְ) | (לְ)מֹחוֺת |
| BDB05176.1 | מחיו(מ) | (מ)מחיו |
| BDB05185.21 | (ו)חלק | חלק(ו) |
| BDB05242.0 | ם(י)מֵי נִמְרִ | מֵי נִמְרִ(י)ם |
| BDB05399.5 | (הַּ)מְנָתוֺ | מְנָתוֺ(הַּ) |
| BDB05415.1 | עֲלוֺת הַ֫מִּנְחָה(לַ) | (לַ)עֲלוֺת הַ֫מִּנְחָה |
| BDB05478.10 | נָה(וֺ)מְע | מְע(וֺ)נָה |
| BDB05516.18 | בשֶׁת(י)מְפִ | מְפִ(י)בשֶׁת |
| BDB05575.1 | מ(ה)חג | חג(ה)מ |
| BDB05580.1 | (ה)יָדַד מצרימ | יָדַד מצרימ(ה) |
| BDB05580.1 | (ארץ)עָלָה מִ־ן | עָלָה מִ־ן(ארץ) |
| BDB05580.1 | (ארץ)מִ־ן | מִ־ן(ארץ) |
| BDB05633.0 | (את)מרה | מרה(את) |
| BDB05633.1 | מרי(ה)בית | בית(ה)מרי |
| BDB05747.2 | ך(י)מושׁ | מושׁ(י)ך |
| BDB05758.5 | מוֺת(י)מְשִׁלֵּ | מְשִׁלֵּ(י)מוֺת |
| BDB05758.5 | (וּ)מְשֶׁלֶמְיָה | מְשֶׁלֶמְיָה(וּ) |
| BDB05789.0 | הַנָּשִׁים(וְ) | (וְ)הַנָּשִׁים |
| BDB05802.3 | (וּ)מַתַּנְיָה | מַתַּנְיָה(וּ) |
| BDB05806.7 | (וּ)מַתִּתְיָה | מַתִּתְיָה(וּ) |
| BDB05822.1 | צְבָאוֺת(הַ) | (הַ)צְבָאוֺת |
| BDB05835.1 | (ו)עבדי | עבדי(ו) |
| BDB05872.1 | (כל)נגד | נגד(כל) |
| BDB05903.2 | נִּדָּה(הַ)מֵי | מֵי(הַ)נִּדָּה |
| BDB05923.0 | (ה)ויפנ | ויפנ(ה) |
| BDB05923.4 | הִי(נְ) | (נְ)הִי |
| BDB05936.1 | ת(וֺ)נְהָר | נְהָר(וֺ)ת |
| BDB05957.4 | מִּדְבָּר(הַ)נְאוֺת | נְאוֺת(הַ)מִּדְבָּר |
| BDB05985.1 | בִּן־נוּן(יְהוֺשֻׁעַ) | (יְהוֺשֻׁעַ)בִּן־נוּן |
| BDB06038.6 | (ו)נחמיה | נחמיה(ו) |
| BDB06058.1 | נְּחשֶׁת(הַ) | (הַ)נְּחשֶׁת |
| BDB06139.2 | נֵּכָר(הַ) | (הַ)נֵּכָר |
| BDB06139.2 | נֵּכָר(הַ)בֶּ־ן | בֶּ־ן(הַ)נֵּכָר |
| BDB06139.2 | נ(ה)בְּנֵי | בְּנֵי(ה)נ |
| BDB06187.3 | מַנ(וּ)דַּלְתֹתָיו | דַּלְתֹתָיו(וּ)מַנ |
| BDB06228.0 | פַ֫חַת(לָ) | (לָ)פַ֫חַת |
| BDB06250.1 | אדם(ה)נפשׁ | נפשׁ(ה)אדם |
| BDB06270.1 | (אֶ־ת)וְ | וְ(אֶ־ת) |
| BDB06277.0 | דוד(ל) | (ל)דוד |
| BDB06277.0 | אסף(ל) | (ל)אסף |
| BDB06277.0 | בני קרח(ל) | (ל)בני קרח |
| BDB06324.0 | פִים(י)מַקִּ | מַקִּ(י)פִים |
| BDB06337.12 | שֵּתוֺ(מִ) | (מִ)שֵּתוֺ |
| BDB06555.1 | מ(חַ) | (חַ)מ |
| BDB06580.4 | (ות)מִסְעָד | מִסְעָד(ות) |
| BDB06589.1 | רִמּוֺן(הָ) | (הָ)רִמּוֺן |
| BDB06604.1 | סַּמִּים(הַ) | (הַ)סַּמִּים |
| BDB06607.15 | (י)ססמ | ססמ(י) |
| BDB06665.0 | (הַ)יָדַע | יָדַע(הַ) |
| BDB06712.0 | (י)עֹבְדֵ | עֹבְדֵ(י) |
| BDB06712.0 | (ים)הבעל | הבעל(ים) |
| BDB06712.0 | גִּלּוּלִים(הַ) | (הַ)גִּלּוּלִים |
| BDB06712.0 | (ים)פסיל | פסיל(ים) |
| BDB06712.0 | אל(על) | (על)אל |
| BDB06712.1 | (ארץ)ב | ב(ארץ) |
| BDB06712.10 | (ה)כבד | כבד(ה) |
| BDB06712.10 | מִשְׁכָּן(ה) | (ה)מִשְׁכָּן |
| BDB06712.10 | אלהים(ה) | (ה)אלהים |
| BDB06761.2 | עֲבֹתֹת(הָ)שְׁתֵּי | שְׁתֵּי(הָ)עֲבֹתֹת |
| BDB06761.2 | בֵּין עֲבֹתִים(עַ־ל) | (עַ־ל)בֵּין עֲבֹתִים |
| BDB06791.1 | וְֺלָם וָעֶָד(לְ) | (לְ)וְֺלָם וָעֶָד |
| BDB06791.3 | עַד(וְ) | (וְ)עַד |
| BDB06791.3 | ערב(ה)עד | עד(ה)ערב |
| BDB06791.3 | (ם)עַד כַּלּוֺתָ | עַד כַּלּוֺתָ(ם) |
| BDB06791.3 | (לָהֶם)עַד בִּלְתִּי הִשְׁאִיר לוֺ | עַד בִּלְתִּי הִשְׁאִיר לוֺ(לָהֶם) |
| BDB06791.3 | (ם)עַד בֹּאָ | עַד בֹּאָ(ם) |
| BDB06796.4 | (וּ)עֲדָיָ֫ה | עֲדָיָ֫ה(וּ) |
| BDB06796.7 | (א)עִדּוֺ | עִדּוֺ(א) |
| BDB06796.8 | (ו)עֲדָיָה | עֲדָיָה(ו) |
| BDB06851.3 | (ים)עַל־פִּי עֵדִ | עַל־פִּי עֵדִ(ים) |
| BDB06865.1 | (ם)פְּלִילִי | פְּלִילִי(ם) |
| BDB06865.1 | ע(ל)בקשׁ | בקשׁ(ל)ע |
| BDB06895.0 | תָעוּף(הֲ) | (הֲ)תָעוּף |
| BDB06947.15 | יַעֲזִיאֵל(וְ) | (וְ)יַעֲזִיאֵל |
| BDB06947.15 | עֲזִיאֵל(וַ) | (וַ)עֲזִיאֵל |
| BDB06972.4 | סֹּפֵר(ה) | (ה)סֹּפֵר |
| BDB07022.9 | (כַּרְנֵעַ)קָדֵשׁ | קָדֵשׁ(כַּרְנֵעַ) |
| BDB07043.3 | מִקְלָט(הַ) | (הַ)מִקְלָט |
| BDB07043.3 | אֱלֽהִים(הָ) | (הָ)אֱלֽהִים |
| BDB07043.3 | דָּמִים(הַ) | (הַ)דָּמִים |
| BDB07053.11 | זָהָב(ה) | (ה)זָהָב |
| BDB07084.0 | מדבר(ן־ה)מ | מ(ן־ה)מדבר |
| BDB07084.0 | (תּוֺח)מִ | מִ(תּוֺח) |
| BDB07084.0 | שָּׁמַיִם(הַ) | (הַ)שָּׁמַיִם |
| BDB07084.0 | הר(ה)אל | אל(ה)הר |
| BDB07084.0 | (ה)וַתּעל | וַתּעל(ה) |
| BDB07084.0 | בּוֺר(ן הַ)מִ | מִ(ן הַ)בּוֺר |
| BDB07084.0 | עלה(מ)אנכי אַעַלְ ג־ם | אנכי אַעַלְ ג־ם(מ)עלה |
| BDB07084.0 | (ים)פר | פר(ים) |
| BDB07084.0 | (ל)מזבח | מזבח(ל) |
| BDB07084.4 | תָּמִיד(הַ) | (הַ)תָּמִיד |
| BDB07084.4 | חֹדֶשׁ(ה)עֹלַת | עֹלַת(ה)חֹדֶשׁ |
| BDB07084.14 | הַמַּעֲלוֺת(ל) | (ל)הַמַּעֲלוֺת |
| BDB07084.17 | שׁמים מֵעָל(ה) | (ה)שׁמים מֵעָל |
| BDB07084.17 | (נָפַל)מֵעַל הַגָּמָל | מֵעַל הַגָּמָל(נָפַל) |
| BDB07123.1 | (הֵבִיא)נָתַן | נָתַן(הֵבִיא) |
| BDB07137.1 | ע(מֵ)מִן | מִן(מֵ)ע |
| BDB07137.1 | (ים)דבר | דבר(ים) |
| BDB07137.1 | ע(ה) | (ה)ע |
| BDB07137.1 | ע(ה)עד | עד(ה)ע |
| BDB07137.1 | ע(ל) | (ל)ע |
| BDB07137.1 | עולם(ה)עד | עד(ה)עולם |
| BDB07137.1 | (ו)עולם | עולם(ו) |
| BDB07137.1 | (ה)מ | מ(ה) |
| BDB07151.3 | עָנָן(הֶ) | (הֶ)עָנָן |
| BDB07151.3 | אֵשׁ(הָ) | (הָ)אֵשׁ |
| BDB07168.1 | קֹדֶשׁ(ה) | (ה)קֹדֶשׁ |
| BDB07168.1 | עַ מֵעוֺלָם(מִי הִשְׁמִי) | (מִי הִשְׁמִי)עַ מֵעוֺלָם |
| BDB07170.0 | (חִלֵּק)חָלַק | חָלַק(חִלֵּק) |
| BDB07223.2 | עֶרֶב(הָ)לְעֵת | לְעֵת(הָ)עֶרֶב |
| BDB07223.2 | קָצִיר(ה) | (ה)קָצִיר |
| BDB07226.4 | ביען(ו)יען | יען(ו)ביען |
| BDB07237.1 | ארץ(ה)ענוי | ענוי(ה)ארץ |
| BDB07247.1 | (גְּדִי)גְּדָיֵי | גְּדָיֵי(גְּדִי) |
| BDB07255.1 | ע(הֶ) | (הֶ)ע |
| BDB07281.2 | עֳפָלִים(בָּ) | (בָּ)עֳפָלִים |
| BDB07281.2 | טְחֹרִים(ב) | (ב)טְחֹרִים |
| BDB07313.1 | יַעַר(ה)עֲצֵי | עֲצֵי(ה)יַעַר |
| BDB07313.1 | (וֺ)עֵץ חֲנִית | עֵץ חֲנִית(וֺ) |
| BDB07313.1 | אֶרֶז(הָ)עֵץ | עֵץ(הָ)אֶרֶז |
| BDB07333.2 | עצנו(ה) | (ה)עצנו |
| BDB07342.7 | יִרְאַת י(וְ)עֵקֶב עֲנָוָה | עֵקֶב עֲנָוָה(וְ)יִרְאַת י |
| BDB07399.1 | בָּע(־)בָּע | בָּע(־)בָּע |
| BDB07399.1 | ע(הָ)מִנְחַה | מִנְחַה(הָ)ע |
| BDB07449.2 | (ים)עָרִיצִ | עָרִיצִ(ים) |
| BDB07469.4 | יעשו(ו) | (ו)יעשו |
| BDB07481.2 | (ם)שְׁנֵי | שְׁנֵי(ם) |
| BDB07481.2 | (ם)שְׁתֵּי | שְׁתֵּי(ם) |
| BDB07481.2 | (שְמֹנַת)שְׁמֹנָה | שְׁמֹנָה(שְמֹנַת) |
| BDB07481.4 | (עָשר)בֶּעָשוֺר | בֶּעָשוֺר(עָשר) |
| BDB07481.7 | (וֺ)עִשָּר | עִשָּר(וֺ) |
| BDB07498.0 | גָזַל גָּזֵל(וְ)עשֶׁק | עשֶׁק(וְ)גָזַל גָּזֵל |
| BDB07513.4 | (ים)בעל | בעל(ים) |
| BDB07513.6 | ת צאֶֹ +נְ(וֺ)עַשְׁתְּר | עַשְׁתְּר(וֺ)ת צאֶֹ +נְ |
| BDB07529.1 | (וּ)עֲתַלְיָ֫ה | עֲתַלְיָ֫ה(וּ) |
| BDB07548.1 | (ה)פְּאַת קָדִ֫ימ | פְּאַת קָדִ֫ימ(ה) |
| BDB07548.1 | (ה)צָפוֺנ | צָפוֺנ(ה) |
| BDB07590.1 | כִּבְשָׁן(הַ) | (הַ)כִּבְשָׁן |
| BDB07603.0 | (ה)שׁמ | שׁמ(ה) |
| BDB07669.6 | (א)פֶּ֫לִי | פֶּ֫לִי(א) |
| BDB07711.1 | (אֶ־ת)שׁמע | שׁמע(אֶ־ת) |
| BDB07738.0 | בֹּקֶר(הַ) | (הַ)בֹּקֶר |
| BDB07738.1 | (כל)על־פני | על־פני(כל) |
| BDB07756.1 | פ(ה) | (ה)פ |
| BDB07780.1 | (גַּם)הַוּאֹת | הַוּאֹת(גַּם) |
| BDB07799.0 | מֻפְקָדִים(הַ) | (הַ)מֻפְקָדִים |
| BDB07799.1 | ת(וֺ)פְּקֻדּ | פְּקֻדּ(וֺ)ת |
| BDB07799.1 | (שְׁנַת)עֵת | עֵת(שְׁנַת) |
| BDB07861.2 | ת(וֺ)פְּרָס | פְּרָס(וֺ)ת |
| BDB07883.0 | זֵין(וְ) | (וְ)זֵין |
| BDB07889.1 | חַטָאת(הַ)פַּר | פַּר(הַ)חַטָאת |
| BDB07982.1 | צ(ה) | (ה)צ |
| BDB07982.1 | צבא(ה) | (ה)צבא |
| BDB07982.1 | צבאות(ה) | (ה)צבאות |
| BDB07982.1 | צ(ה) | (ה)צ |
| BDB07982.1 | (ְ)תַּחֲלֵף צְבָאֲ | תַּחֲלֵף צְבָאֲ(ְ) |
| BDB07982.1 | צ(ה)אַנְשֵׁי | אַנְשֵׁי(ה)צ |
| BDB08018.1 | צ(ב) | (ב)צ |
| BDB08022.2 | (ים)צַדִּיק | צַדִּיק(ים) |
| BDB08022.2 | (ה)צִדְקַת | צִדְקַת(ה) |
| BDB08022.2 | צ(ל)חשׁב לוֺ | חשׁב לוֺ(ל)צ |
| BDB08022.3 | צַדִּיק(ה) | (ה)צַדִּיק |
| BDB08034.10 | יהם(א)חר | חר(א)יהם |
| BDB08062.2 | מ(ה) | (ה)מ |
| BDB08097.2 | מְצוּרוֺת(הַ)עָרַי | עָרַי(הַ)מְצוּרוֺת |
| BDB08225.8 | צִנָּה(הַ)נשֵֹׁא | נשֵֹׁא(הַ)צִנָּה |
| BDB08293.7 | (וּ)צְפַנְיָה | צְפַנְיָה(וּ) |
| BDB08312.2 | כָּנָף(כָּ־ל) | (כָּ־ל)כָּנָף |
| BDB08342.2 | צְרִי(וּ) | (וּ)צְרִי |
| BDB08365.2 | לִי(־)צַר | צַר(־)לִי |
| BDB08396.0 | קְבֵיל(לִ) | (לִ)קְבֵיל |
| BDB08405.0 | (הם)מקבר | מקבר(הם) |
| BDB08417.0 | (הו)קדמ | קדמ(הו) |
| BDB08417.7 | (הַ)רוּחַ | רוּחַ(הַ) |
| BDB08417.7 | קָּדִים(הַ) | (הַ)קָּדִים |
| BDB08437.1 | (ה)בית | בית(ה) |
| BDB08437.1 | (ה)הר | הר(ה) |
| BDB08437.1 | קדשׁ(ה) | (ה)קדשׁ |
| BDB08437.1 | קדשׁים(ה) | (ה)קדשׁים |
| BDB08437.1 | קדשׁים(ה) | (ה)קדשׁים |
| BDB08447.1 | (ה)בתוך | בתוך(ה) |
| BDB08447.2 | הָעֵדָה(כָּ־ל) | (כָּ־ל)הָעֵדָה |
| BDB08447.9 | (ם)הַקֳּהָתִי | הַקֳּהָתִי(ם) |
| BDB08476.1 | שֹּׁפָר(הַ) | (הַ)שֹּׁפָר |
| BDB08476.1 | צְּעָדָה(הַ) | (הַ)צְּעָדָה |
| BDB08479.0 | (לָח)וְיָ֫קָם | וְיָ֫קָם(לָח) |
| BDB08479.3 | נוּ(י)קָמֵ | קָמֵ(י)נוּ |
| BDB08524.4 | סמים(ה) | (ה)סמים |
| BDB08524.5 | ת(ו)על גג | על גג(ו)ת |
| BDB08575.2 | (א)קָלִי | קָלִי(א) |
| BDB08656.1 | אָרֶץ(הָ) | (הָ)אָרֶץ |
| BDB08686.1 | (־הַ)עֵצ | עֵצ(־הַ) |
| BDB08686.1 | שְצֹרִים(הַ) | (הַ)שְצֹרִים |
| BDB08706.1 | תָּשָׁב נֶפֶשׁ־הַיּלֶד עַל־קִרְבּוֺ(וַ) | (וַ)תָּשָׁב נֶפֶשׁ־הַיּלֶד עַל־קִרְבּוֺ |
| BDB08710.0 | קָרָהוּ(ו) | (ו)קָרָהוּ |
| BDB08710.2 | קֶָרִי(בְּ) | (בְּ)קֶָרִי |
| BDB08794.0 | תְקַשּׁר(הַ) | (הַ)תְקַשּׁר |
| BDB08804.0 | פְּנֵי(אֶ־ת) | (אֶ־ת)פְּנֵי |
| BDB08804.12 | (הַ)יְפוֺת | יְפוֺת(הַ) |
| BDB08804.12 | (הַ)רָעוֺת | רָעוֺת(הַ) |
| BDB08829.0 | (ם)אֲבוֺתָ | אֲבוֺתָ(ם) |
| BDB08829.0 | אָבוֺת לַלְּוִיִם(הָ) | (הָ)אָבוֺת לַלְּוִיִם |
| BDB08829.0 | אָבוֺת(הָ) | (הָ)אָבוֺת |
| BDB08829.0 | (ים)כשמ | כשמ(ים) |
| BDB08829.3 | רִאשֹׁנוֺת(תָ) | (תָ)רִאשֹׁנוֺת |
| BDB08842.6 | (ת)רִבּוּ | רִבּוּ(ת) |
| BDB08858.0 | (מְזֹד)לְהַרְבֵּה | לְהַרְבֵּה(מְזֹד) |
| BDB08865.1 | (א)רִבּוֺ | רִבּוֺ(א) |
| BDB08870.1 | (וְ)יָמִים | יָמִים(וְ) |
| BDB08870.7 | עִים(י)בְּנֵי רְבִ | בְּנֵי רְבִ(י)עִים |
| BDB08870.7 | ת(י)עִ | עִ(י)ת |
| BDB08870.7 | (י)רְבִ | רְבִ(י) |
| BDB08933.0 | ךָ(י)רְהַב רֵעֶ | רְהַב רֵעֶ(י)ךָ |
| BDB08954.1 | קָדִים(ה)רוּחַ | רוּחַ(ה)קָדִים |
| BDB08954.1 | (ו)וַתִּפָּעֶם רוּח | וַתִּפָּעֶם רוּח(ו) |
| BDB08954.1 | תֵן בּוֺ רוּח(וֺ)נ | נ(וֺ)תֵן בּוֺ רוּח |
| BDB08962.0 | שָּׁמַיִם(הַ)עַ־ל | עַ־ל(הַ)שָּׁמַיִם |
| BDB08962.7 | רָמָה(בּ) | (בּ)רָמָה |
| BDB08962.9 | מַת(א)רָ | רָ(א)מַת |
| BDB08962.10 | מוֺת(א)רָ | רָ(א)מוֺת |
| BDB08962.10 | (א)רָ | רָ(א) |
| BDB08962.10 | רָמוֺת(וְ) | (וְ)רָמוֺת |
| BDB08962.16 | (א)רָ | רָ(א) |
| BDB08988.0 | (הָעָם)הָרָצִין | הָרָצִין(הָעָם) |
| BDB09006.0 | (י)הַרְחֵ | הַרְחֵ(י) |
| BDB09006.8 | (וּ)רְחַבְיָ֫ה | רְחַבְיָ֫ה(וּ) |
| BDB09021.2 | (־)קְבֻרַת | קְבֻרַת(־) |
| BDB09061.0 | (בּוֺ)לוֺ | לוֺ(בּוֺ) |
| BDB09078.1 | קִים(י)רֵ | רֵ(י)קִים |
| BDB09086.0 | סוּס(ה) | (ה)סוּס |
| BDB09086.3 | סוּס(ה)רֹכֵב | רֹכֵב(ה)סוּס |
| BDB09086.8 | (ים)סוּס | סוּס(ים) |
| BDB09096.1 | לֵבָב(ה)נח | נח(ה)לֵבָב |
| BDB09120.2 | (וּ)יִרְמְיָ֫ה | יִרְמְיָ֫ה(וּ) |
| BDB09173.0 | רֹעִים(הָ) | (הָ)רֹעִים |
| BDB09212.2 | רָעָה(ה)חָשַׁב מַחֲשֶׁבֶת | חָשַׁב מַחֲשֶׁבֶת(ה)רָעָה |
| BDB09212.2 | דבר הרע(כ)עשה | עשה(כ)דבר הרע |
| BDB09212.2 | רעות(ה)תועבות | תועבות(ה)רעות |
| BDB09212.4 | רעה(ה)באה | באה(ה)רעה |
| BDB09212.4 | רָעָה(הָ)עָשָה | עָשָה(הָ)רָעָה |
| BDB09221.0 | תַרְעִישֶׁנּוּ(הֲ) | (הֲ)תַרְעִישֶׁנּוּ |
| BDB09262.0 | רָצַחְתָּ(הֲ) | (הֲ)רָצַחְתָּ |
| BDB09276.0 | רָצוּץ(הָ)קָּנֶה | קָּנֶה(הָ)רָצוּץ |
| BDB09313.1 | ארץ(ה)רִשְׁעֵי | רִשְׁעֵי(ה)ארץ |
| BDB09313.4 | רָשָׁע(הָ)רִשְׁעַת | רִשְׁעַת(הָ)רָשָׁע |
| BDB09354.0 | א(י)שג | שג(י)א |
| BDB09364.2 | (הַ)חֶלְקַת | חֶלְקַת(הַ) |
| BDB09445.0 | ל(י)הַשְכֵּ | הַשְכֵּ(י)ל |
| BDB09445.0 | מַוְכִּילִים(הַ) | (הַ)מַוְכִּילִים |
| BDB09486.6 | עִזִּים(־)שְעִיר | שְעִיר(־)עִזִּים |
| BDB09486.6 | חַטָּאת(הַ)שְעִיר | שְעִיר(הַ)חַטָּאת |
| BDB09486.10 | שְעֹרִים(הַ)קְצִיר | קְצִיר(הַ)שְעֹרִים |
| BDB09527.1 | (הַ)בִּגְדֵי | בִּגְדֵי(הַ) |
| BDB09531.1 | (וּ)שְרָיָה | שְרָיָה(וּ) |
| BDB09534.0 | (וּ)שְרָיָה | שְרָיָה(וּ) |
| BDB09542.0 | (וּ)שְרָיָה | שְרָיָה(וּ) |
| BDB09565.1 | צבא(ה)שַ־ר | שַ־ר(ה)צבא |
| BDB09565.1 | (הַ)שָרֵי | שָרֵי(הַ) |
| BDB09565.1 | שר(ה) | (ה)שר |
| BDB09565.1 | (ים)עבד | עבד(ים) |
| BDB09565.1 | (מַלְכוּת)שַר | שַר(מַלְכוּת) |
| BDB09648.2 | (וּ)שְׁבַנְיָה | שְׁבַנְיָה(וּ) |
| BDB09653.0 | שֶּׁבַע(הַ)שְׁנַת | שְׁנַת(הַ)שֶּׁבַע |
| BDB09653.6 | ת(וֺ)שָֽׁבֻע | שָֽׁבֻע(וֺ)ת |
| BDB09653.11 | (אַשְׁפָּֽתְךָ)שִבַּעְתָּ | שִבַּעְתָּ(אַשְׁפָּֽתְךָ) |
| BDB09665.2 | ת(וֺ)מִשְׁבְּצ | מִשְׁבְּצ(וֺ)ת |
| BDB09681.2 | (ה)שׁמר | שׁמר(ה) |
| BDB09681.2 | (הארץ)שַׁבְּתוֺתֶיהָ רצה | שַׁבְּתוֺתֶיהָ רצה(הארץ) |
| BDB09681.2 | שָּׁנִים(ה)שֶׁבַע שַׁבְּתתֹ | שֶׁבַע שַׁבְּתתֹ(ה)שָּׁנִים |
| BDB09717.1 | ת(וֺ)שַׁדְמ | שַׁדְמ(וֺ)ת |
| BDB09723.2 | יוֺם הַשִּׁשִּׁי(הַ) | (הַ)יוֺם הַשִּׁשִּׁי |
| BDB09723.8 | (ו)שְרָיָה | שְרָיָה(ו) |
| BDB09739.0 | עָפָר(הֶ)אֶ־ל | אֶ־ל(הֶ)עָפָר |
| BDB09768.3 | (ה)ראה | ראה(ה) |
| BDB09815.0 | (ן)תַור | תַור(ן) |
| BDB09815.1 | אֲשֶׁר(אֶ־ת) | (אֶ־ת)אֲשֶׁר |
| BDB09832.0 | מזבח(ה)לפני | לפני(ה)מזבח |
| BDB09906.1 | שׁיר(ה)כלי | כלי(ה)שׁיר |
| BDB09919.3 | (אִישׁ לְ)יֹדַעַת | יֹדַעַת(אִישׁ לְ) |
| BDB09940.0 | בדד(ל) | (ל)בדד |
| BDB09940.2 | (נוּ)חֶרְפָּה לִשְׁכֵנֵי | חֶרְפָּה לִשְׁכֵנֵי(נוּ) |
| BDB09940.4 | (וּ)שְׁכַנְיָ֫ה | שְׁכַנְיָ֫ה(וּ) |
| BDB09968.3 | לָנִי(י)הַשֵּׁ | הַשֵּׁ(י)לָנִי |
| BDB09973.0 | ךְַ(וֺ)שָׁל | שָׁל(וֺ)ךְַ |
| BDB09973.0 | הָעִיר(אֶ־ת)שִׁלַּח | שִׁלַּח(אֶ־ת)הָעִיר |
| BDB10001.1 | אֶָךָ(וֺ)בּ | בּ(וֺ)אֶָךָ |
| BDB10001.1 | (ל)קרא | קרא(ל) |
| BDB10001.1 | אמת(ו) | (ו)אמת |
| BDB10001.12 | (וּ)מְשֶׁלֶמְיָה | מְשֶׁלֶמְיָה(וּ) |
| BDB10001.16 | (וּ)מְשֶׁלֶיָ֫ה | מְשֶׁלֶיָ֫ה(וּ) |
| BDB10001.25 | (וּ)שֶׁלֶמְיָה | שֶׁלֶמְיָה(וּ) |
| BDB10032.5 | (בִּ)וְאַחַת שָׁנְה לְ שָׁנָה לְ | וְאַחַת שָׁנְה לְ שָׁנָה לְ(בִּ) |
| BDB10032.6 | שׁ(י)שָׁלִ | שָׁלִ(י)שׁ |
| BDB10062.1 | ן(י)שמ | שמ(י)ן |
| BDB10062.1 | (כָּ־ל)תַּחַת | תַּחַת(כָּ־ל) |
| BDB10062.1 | אָרֶץ(הָ)וְ | וְ(הָ)אָרֶץ |
| BDB10093.1 | (ת)תַמני | תַמני(ת) |
| BDB10098.0 | (ים)דבר | דבר(ים) |
| BDB10098.0 | אֲשֶׁר(כָּ־ל)אֵת | אֵת(כָּ־ל)אֲשֶׁר |
| BDB10098.0 | (ים)דבר | דבר(ים) |
| BDB10098.0 | (ים)דבר | דבר(ים) |
| BDB10098.0 | (י)דבר | דבר(י) |
| BDB10098.0 | (ים)דבר | דבר(ים) |
| BDB10098.0 | (לַמֶּלֶח)כַּדְּבָרִיס הָאֵלֶּה | כַּדְּבָרִיס הָאֵלֶּה(לַמֶּלֶח) |
| BDB10098.18 | (וּ)שְׁמַעְיָ֫ה | שְׁמַעְיָ֫ה(וּ) |
| BDB10098.21 | יִשְׁמְעֵאלִים(הַ) | (הַ)יִשְׁמְעֵאלִים |
| BDB10098.22 | (וּ)יִשְׁמַעְיָ֫ה | יִשְׁמַעְיָ֫ה(וּ) |
| BDB10128.0 | (לְךָ)הִשָּׁ֫מֶר | הִשָּׁ֫מֶר(לְךָ) |
| BDB10128.0 | אַל(וְ) | (וְ)אַל |
| BDB10128.0 | (לְעוֺלָם)עַוָּלִים | עַוָּלִים(לְעוֺלָם) |
| BDB10128.9 | (וּ)שְׁמַרְיָ֫ה | שְׁמַרְיָ֫ה(וּ) |
| BDB10168.1 | (הַ)תּוֺלַעַת | תּוֺלַעַת(הַ) |
| BDB10168.1 | (הַ)שְׁנִי | שְׁנִי(הַ) |
| BDB10176.4 | הָבְנִים(וְ)שֵׁן | שֵׁן(וְ)הָבְנִים |
| BDB10246.0 | (ים)דל | דל(ים) |
| BDB10246.4 | (ה)דְּבַר | דְּבַר(ה) |
| BDB10246.5 | (וּ)שְׁפַטְיָה | שְׁפַטְיָה(וּ) |
| BDB10258.0 | (הוּ)הַשְׁפִּילֵ | הַשְׁפִּילֵ(הוּ) |
| BDB10285.7 | יּוֺבְלִים(הַ) | (הַ)יּוֺבְלִים |
| BDB10285.7 | (הַ)קוֺל | קוֺל(הַ) |
| BDB10321.3 | שֹׁמֵם(מְ) | (מְ)שֹׁמֵם |
| BDB10321.3 | שֹׁמֵם(מְ) | (מְ)שֹׁמֵם |
| BDB10327.1 | (ל)עשה | עשה(ל) |
| BDB10327.1 | (י)שפת | שפת(י) |
| BDB10421.8 | (־)הַר | הַר(־) |
| BDB10447.5 | קַ֫יִן(־)תּוּבַל | תּוּבַל(־)קַ֫יִן |
| BDB10458.5 | בוֺנָה(י)תִּ | תִּ(י)בוֺנָה |
| BDB10479.11 | תְּחָשִׁים(הַ)עֹרֹת | עֹרֹת(הַ)תְּחָשִׁים |
| BDB10492.0 | (כִּי)עֵקֶב אֲשֶׁר | עֵקֶב אֲשֶׁר(כִּי) |
| BDB10529.1 | עוֺלָם(־)תֵּל | תֵּל(־)עוֺלָם |
| BDB10536.0 | (בִּי)הֵ֫תֶל | הֵ֫תֶל(בִּי) |
| BDB10541.4 | (הַ)שְׁנִי | שְׁנִי(הַ) |
| BDB10561.1 | הלך בַּתֹּם(הת) | (הת)הלך בַּתֹּם |
| BDB10561.4 | (לִפְנֵי)הִתְהַלֵח אֵת | הִתְהַלֵח אֵת(לִפְנֵי) |
| BDB10561.5 | ם(י)עיר מת | עיר מת(י)ם |
| BDB10595.1 | (כ)עשה | עשה(כ) |
| BDB10640.3 | (בְּנֵי)בֶּן | בֶּן(בְּנֵי) |
| BDB10743.1 | נפל(רב)אס | אס(רב)נפל |
| BDB10750.1 | סָֽרְַיָּא(א) | (א)סָֽרְַיָּא |
| BDB10779.0 | אֱתוֺ(וֶ) | (וֶ)אֱתוֺ |
| BDB10800.0 | (־)בֵּית | בֵּית(־) |
| BDB10885.1 | ן(ו)דבר | דבר(ו)ן |
| BDB11101.2 | ן(א)מָ | מָ(א)ן |
| BDB11139.5 | (א)מר | מר(א) |
| BDB11178.1 | חִין(וֺ)נִיח | נִיח(וֺ)חִין |
| BDB11223.5 | נַהֲרָה(־)עֲבַר | עֲבַר(־)נַהֲרָה |
| BDB11308.0 | פַרְסִין(וּ) | (וּ)פַרְסִין |
| BDB11336.1 | (כְּלָקֳבֵל)כָּל־קֳבֵל | כָּל־קֳבֵל(כְּלָקֳבֵל) |
| BDB11406.0 | תֵרֹעַ(וְ) | (וְ)תֵרֹעַ |
| BDB11408.0 | תִרְשֻׁם(וְ) | (וְ)תִרְשֻׁם |

### References Aquifer couldn't resolve (754)

Kept as plain text (rule 6 of MODULE.md): mostly whole chapters (`Ex 26`), verse numbers
continuing an earlier reference, and books outside the Hebrew Bible.

| Sub-entry | References |
|---|---|
| BDB00014.0 | Is 28 |
| BDB00018.1 | 1 Mac 11:32 |
| BDB00145.1 | Ex 26; 27; 35; 40; Nu 3; 4 |
| BDB00145.2 | 7 |
| BDB00168.0 | Psalm 119 |
| BDB00177.0 | 1 Cor 15:55 |
| BDB00178.1 | Ex 26 |
| BDB00186.0 | Dn 2d |
| BDB00198.1 | 2 |
| BDB00221.5 | Nu 23; Ex 29; Lv 8; Nu 29; 7 |
| BDB00221.6 | 40; 41 |
| BDB00261.6 | Nu 27 |
| BDB00304.8 | Psalm 119 |
| BDB00314.0 | 2 Ch 12 |
| BDB00317.15 | Nu 13 |
| BDB00317.24 | 1 Ch 14 |
| BDB00366.1 | 2 S 23 |
| BDB00371.8 | 17 |
| BDB00431.2 | Ru 2 |
| BDB00435.1 | Gn 4; Dt 3; Dt 33 |
| BDB00435.3 | 1 Ch 7 |
| BDB00446.3 | 1 S 27–29 |
| BDB00450.1 | Gn 41–44 |
| BDB00472.0 | Am 5 |
| BDB00473.0 | Psalm 25 |
| BDB00480.3 | 2 Pet 2:4; 1 S 4–5; 1 S 14; 2 S 6–7; 2 S 15; 1 Ch 13; 15; 16; Psalm 42–86; 2; 3; 2; 2 |
| BDB00480.42 | Ezr 7 |
| BDB00480.48 | 1 S 1–2 |
| BDB00548.0 | Mi 7 |
| BDB00548.11 | Ru 4 |
| BDB00564.2 | Gn 36 |
| BDB00582.3 | Ex 25–27; 36–38; 1 K 6; 7; 2 Ch 3; 4; 40–43 |
| BDB00611.7 | 2 K 14; 2 Ch 24 |
| BDB00620.0 | Pr 28 |
| BDB00686.1 | 1 K 15; 16; 22; 2 Ch 14–21 |
| BDB00695.2 | Psalm 50; 73–83 |
| BDB00704.0 | Nu 30 |
| BDB00704.5 | Nu 30 |
| BDB00717.0 | 2 |
| BDB00754.4 | I Macc 11:34 |
| BDB00798.9 | Gn 46 |
| BDB00813.5 | Is 29 |
| BDB00894.5 | Psalm 83; Is 36–38 |
| BDB00911.2 | Lv 5; 7; 14; Nu 5; Lv 14 |
| BDB00951.0 | 1 K 20; 2 K 8 |
| BDB00979.1 | Gn 23; Ex 1; Nu 5 |
| BDB00999.6 | 2; 3 |
| BDB01007.4 | 2; 3 |
| BDB01020.1 | Nu 28 |
| BDB01072.0 | Je 12 |
| BDB01088.0 | 2; 2 |
| BDB01098.4 | Jos. 14 |
| BDB01116.3 | 3 |
| BDB01159.0 | 1 K 5–7; 1 K 6 |
| BDB01159.19 | 1 Macc 3:16; 3:24 |
| BDB01268.6 | Nu 22; 24 |
| BDB01276.1 | Nu 22; 24 |
| BDB01286.0 | Psalm 42; 49; 84; 85; 87; 88; Nu 1; 3; Nu 4; Nu 7; 28; 29; Nu 7 |
| BDB01310.0 | Jos 22 |
| BDB01332.0 | Psalm 33 |
| BDB01366.0 | Psalm 18 |
| BDB01366.9 | 1 K 15–16 |
| BDB01421.1 | Nu 7 |
| BDB01431.0 | 2 |
| BDB01447.1 | 2 S 7; 1 Ch 17; Psalm 2; 2 |
| BDB01468.0 | Gn 27 |
| BDB01504.3 | Gn 36 |
| BDB01510.0 | 1 S 4 |
| BDB01518.1 | Dt 32 |
| BDB01556.0 | 3; 1 |
| BDB01584.2 | Lv 13 |
| BDB01590.1 | Nu 34; 45; 48; Jos 13; 19; 48; 22 |
| BDB01615.5 | 2 K 5 |
| BDB01669.1 | 6; 8 |
| BDB01879.1 | Ne 3 |
| BDB01915.0 | Dn 11 |
| BDB01942.6 | Gn 26 |
| BDB01952.0 | Dt 33; Jos 24 |
| BDB01952.6 | Jos 21; Jos 21; Jos 21; 1 Ch 6 |
| BDB01960.7 | 1 Ch 9 |
| BDB02050.6 | Psalm 3–9; 11–32; 34–41; 51–65; 68–70; 86; 101; 103; 108; 110; 122; 124; 131; 133; 138; 145 |
| BDB02109.10 | 6; 9; 7; 8 |
| BDB02145.1 | 2 S 3 |
| BDB02157.0 | Pr 28 |
| BDB02158.1 | Gn 5 |
| BDB02174.2 | Ec 4 |
| BDB02244.0 | 1 S 24; Pr 1; 9 |
| BDB02245.0 | 1 S 23 |
| BDB02287.1 | Is 66 |
| BDB02302.0 | Is 37; 16 |
| BDB02311.6 | 2 K 9; 10 |
| BDB02311.8 | Ho 1 |
| BDB02385.5 | 45; 46 |
| BDB02401.0 | Je 3 |
| BDB02409.0 | Psalm 113–118 |
| BDB02428.0 | Ex 2 |
| BDB02444.0 | 2 |
| BDB02444.1 | Je 15 |
| BDB02471.0 | Pr 21 |
| BDB02487.1 | Ex 19; Ex 24; Dt 9; 10; 17 |
| BDB02501.0 | 2; 6–7 |
| BDB02548.1 | Ex 25–40; Ex 25; 28; 30; 37; 39; Nu 7; Ex 25–39; Ex 26–37 |
| BDB02654.0 | Psalm 3 |
| BDB02654.4 | Psalm 3 |
| BDB02694.2 | 3 |
| BDB02743.1 | 2 |
| BDB02790.0 | Ex 36 |
| BDB02813.2 | Ne 7 |
| BDB02818.1 | 45 |
| BDB02836.5 | 1 Macc 12:38; 13:13 |
| BDB02869.1 | 14 |
| BDB02902.4 | Gn 30 |
| BDB02931.3 | Job 2 |
| BDB02967.8 | 2 K 18–21; Is 36–39; 2 Ch 29–33 |
| BDB03102.0 | Is 2 |
| BDB03116.1 | Jb 32 |
| BDB03116.10 | 1 Ch 27 |
| BDB03145.5 | La 1 |
| BDB03152.3 | 1 K 3; Ne 4; Is 26 |
| BDB03152.5 | Je 52 |
| BDB03171.0 | Jb 6 |
| BDB03171.1 | Jb 24 |
| BDB03181.1 | Ex 23 |
| BDB03210.4 | 2 K 1 |
| BDB03220.2 | 47; 48 |
| BDB03226.0 | Nu 33 |
| BDB03242.4 | 1 Macc. 4:52 |
| BDB03279.1 | I Pet 1:24 |
| BDB03279.2 | 1 Macc 2:42; 7:13; 2 Macc 14:6 |
| BDB03366.1 | 2 S 17; 40; 46 |
| BDB03386.1 | Psalm 98 |
| BDB03393.2 | Je 3; Psalm 119 |
| BDB03411.4 | 2; Je 10 |
| BDB03423.3 | 1 Ch 11; 27 |
| BDB03429.0 | 2 |
| BDB03598.1 | Ex 22 |
| BDB03600.7 | 32 |
| BDB03615.0 | Gn 43 |
| BDB03640.7 | 1 Macc 5:13 |
| BDB03797.0 | Ne 3 |
| BDB03819.13 | Jer. 16 |
| BDB03834.0 | Gn 28 |
| BDB03834.8 | Gn 38 |
| BDB03834.12 | Gn 36 |
| BDB03862.0 | 19; Is 28; 1 K 2 |
| BDB03901.0 | Psalm 119 |
| BDB03906.1 | 2 |
| BDB03931.0 | 2 |
| BDB03935.0 | Ex 1 |
| BDB03935.8 | 1 Ch 28 |
| BDB03935.10 | Nu 1 |
| BDB03959.1 | 2; 48 |
| BDB03997.0 | Je 7 |
| BDB04078.0 | 2; 3 |
| BDB04140.3 | Gn 5; Nu 20; Dt 26 |
| BDB04144.3 | Psalm 84 |
| BDB04144.5 | Ne 8 |
| BDB04154.1 | 1; 2; 3 |
| BDB04164.1 | 2 K 2 |
| BDB04173.1 | Ex 26; 36 |
| BDB04334.0 | Lv 27; Nu 8 |
| BDB04335.1 | 1 |
| BDB04340.5 | Nu 28; Lv 14; Nu 7; Nu 29; 46 |
| BDB04382.8 | 1 K 7 |
| BDB04458.2 | Jos 15 |
| BDB04554.2 | 11:67 |
| BDB04573.10 | 1:54 |
| BDB04592.1 | Ex 26; 27; 36; 38; Nu 7 |
| BDB04610.1 | Nu 7 |
| BDB04645.2 | Rev 4–6 |
| BDB04658.0 | 1 K 21 |
| BDB04671.3 | Rev. 14 |
| BDB04721.2 | 1 K 7 |
| BDB04732.0 | Psalm 100 |
| BDB04739.2 | Gn 31; 32 |
| BDB04745.1 | Zc 1–6 |
| BDB04760.0 | Zc 9–11; Is 15; 2; 3; Je 50–51; Zc 1–8; Psalm 25; 90; 104; Zc 12–14 |
| BDB04772.3 | Gn 29; 30; 31; 32; Gn 31; 32 |
| BDB04790.4 | Lv 14 |
| BDB04790.5 | 11:34 |
| BDB04836.3 | Gn 19 |
| BDB04836.5 | 1 Ch 21 |
| BDB04836.6 | Nu 8; Nu 3 |
| BDB04851.0 | Ex 15; 16; 17; Nu 14; 16; 17 |
| BDB04977.0 | 2 K 11; 1 Ch 12 |
| BDB05018.1 | Dt 33 |
| BDB05037.0 | 40; 47 |
| BDB05043.9 | Gn 10 |
| BDB05075.4 | Ec 8 |
| BDB05125.4 | Is 41 |
| BDB05140.0 | 2 K 8; 2 Ch 22 |
| BDB05176.6 | 1 K 5 |
| BDB05213.0 | Dt 33 |
| BDB05242.0 | Is 64; 47 |
| BDB05245.1 | 9 |
| BDB05245.7 | 2; 3 |
| BDB05270.6 | 3 |
| BDB05311.1 | Dt 6 |
| BDB05334.0 | 1 S 27 |
| BDB05338.1 | 16 |
| BDB05338.2 | Est 1; Est 4; 9 |
| BDB05338.4 | 2 K 3; Is 32; 1 K 6 |
| BDB05338.10 | Psalm 103; Est 5 |
| BDB05338.15 | Ne 3 |
| BDB05376.5 | Est 1 |
| BDB05396.0 | Ec 12; Dn 8 |
| BDB05399.8 | 9:50 |
| BDB05450.0 | 2 Macc 15:39 |
| BDB05649.7 | Nu 12; 1 |
| BDB05680.0 | Is 38 |
| BDB05697.2 | 2 Macc. 12:35; 1 Macc 5:66 |
| BDB05727.1 | Ne 8 |
| BDB05753.1 | 25; 29 |
| BDB05789.2 | Gn 5 |
| BDB05796.1 | Gn 42; 44 |
| BDB05822.1 | 2; 1; 1; 8; 1; 1; 8 |
| BDB05835.2 | Je 26; Jo 3; Am 7 |
| BDB05840.5 | Ezr 2 |
| BDB05840.7 | 1 K 21 |
| BDB05851.0 | Nu 23 |
| BDB05872.0 | Lv 5 |
| BDB05886.1 | Lv 13; 14; Lv 13 |
| BDB05892.0 | Is 35 |
| BDB05948.0 | Je 48; Is 17; Je 48 |
| BDB05963.0 | 1 Ch 16 |
| BDB05963.4 | Gn 5; 10 |
| BDB05963.10 | 13 |
| BDB05989.0 | Am 9 |
| BDB06021.1 | Nu 6 |
| BDB06021.3 | Nu 6 |
| BDB06076.3 | Ex 8; Nu 17; 1 Ch 6 |
| BDB06102.8 | Ne 1 |
| BDB06122.0 | Ho 6; Mi 4; Is 49 |
| BDB06152.4 | Mar. 2; Mar. 9 |
| BDB06165.0 | Je 44; 2 S 23 |
| BDB06178.0 | Nu 9; Nu 2; Nu 33 |
| BDB06192.9 | 2 K 5 |
| BDB06213.1 | 1 S 2 |
| BDB06238.0 | Je 52; 15 |
| BDB06250.0 | 1 Macc 13:27; 13:28 |
| BDB06250.1 | Je 3; Pr 29; Jb 6; Jb 7 |
| BDB06277.0 | 3 |
| BDB06282.0 | Je 7 |
| BDB06337.0 | Psalm 10; 2 |
| BDB06337.3 | 45; 46; 48 |
| BDB06378.1 | 1 S 30 |
| BDB06395.0 | 27; Ex 7; 2 Ch 34 |
| BDB06395.1 | 2 S 12; 1 K 1 |
| BDB06395.5 | Je 41 |
| BDB06419.0 | 1 K 14 |
| BDB06430.4 | 40; 43 |
| BDB06451.0 | Is 44; 46 |
| BDB06453.1 | 1 Pet 2:9 |
| BDB06456.0 | Lv 13; 14 |
| BDB06461.3 | Gn 18; 19; Gn 14; Gn 19 |
| BDB06517.8 | Nu 21 |
| BDB06517.11 | Ex 19 |
| BDB06517.15 | 4 |
| BDB06544.4 | 8; Gn 33 |
| BDB06580.1 | 3; 3 |
| BDB06586.1 | Gn 40 |
| BDB06589.0 | Is 3 |
| BDB06607.8 | Psalm 4 |
| BDB06665.0 | Je 36; Je 36 |
| BDB06665.5 | Gen. 2 |
| BDB06665.7 | Nu 29 |
| BDB06688.3 | Gn 39 |
| BDB06688.4 | 16 |
| BDB06712.1 | Is 53; Is 42; 53; Is 53 |
| BDB06745.0 | Gn 32; Je 33 |
| BDB06770.8 | Jos 10 |
| BDB06823.0 | Gn 2 |
| BDB06842.2 | La 2 |
| BDB06871.1 | Is 23 |
| BDB06928.1 | Lv 13; Ex 26; 35; 36; 39; Nu 4 |
| BDB06939.3 | 27 |
| BDB06947.2 | Lv 26 |
| BDB06947.18 | Ezr 2 |
| BDB07005.2 | Jos 8 |
| BDB07084.3 | 1; 4 |
| BDB07084.14 | Psalm 120; 134 |
| BDB07084.17 | Gn 45; 2 S 14; Ex 32 |
| BDB07112.5 | Je 17 |
| BDB07137.1 | Je 5 |
| BDB07151.3 | 1 K 7 |
| BDB07161.5 | Ex 17; 1 S 14 |
| BDB07168.1 | Je 46 |
| BDB07170.0 | Dn 7; Jb 14 |
| BDB07170.5 | 10–12; 2 S 10; 12; 25 |
| BDB07191.4 | Lv 13 |
| BDB07198.2 | Ex 16 |
| BDB07205.1 | 1 K 16 |
| BDB07205.5 | 2 S 20 |
| BDB07287.1 | Mi 7 |
| BDB07306.3 | Is 46 |
| BDB07313.1 | 9; Is 55 |
| BDB07342.9 | Psalm 42 |
| BDB07385.3 | 27 |
| BDB07392.5 | Dt 1 |
| BDB07455.1 | Jos 10 |
| BDB07477.1 | 25; 27; 28; 32; 33; 35; Gn 36 |
| BDB07481.1 | Nu 7 |
| BDB07481.2 | Est 9 |
| BDB07523.2 | Nu 7 |
| BDB07548.1 | 41–48 |
| BDB07584.0 | 40; 41; 40; 41 |
| BDB07679.6 | 19; 20 |
| BDB07694.0 | Mi 6 |
| BDB07731.2 | 17 |
| BDB07738.0 | Dt 23; Ex 2 |
| BDB07738.3 | 40–46 |
| BDB07747.1 | 2 K 14 |
| BDB07763.0 | Ex 34 |
| BDB07786.0 | Psalm 144 |
| BDB07799.5 | 119; 119 |
| BDB07861.2 | Lv 11; Dt 14 |
| BDB07889.1 | Nu 7 |
| BDB07912.0 | Lv 13; 14 |
| BDB07921.1 | Is 50 |
| BDB07941.0 | 1 S 3 |
| BDB07941.1 | 40–42 |
| BDB07965.1 | Mal 3 |
| BDB07972.1 | Jb 31 |
| BDB07972.5 | Job 2 |
| BDB07978.1 | Ne 5 |
| BDB07982.1 | Nu 10; Nu 1; Is 6–39; 2; Zc 1; 8; 10; 14 |
| BDB08005.0 | Pr 17 |
| BDB08022.1 | Is 1 |
| BDB08022.2 | 2 |
| BDB08062.2 | Psalm 119 |
| BDB08169.15 | 8 |
| BDB08196.0 | Jb 24 |
| BDB08206.0 | Is 61 |
| BDB08274.1 | Mar. 12 |
| BDB08274.3 | La 4 |
| BDB08274.8 | 1 S 7; 10; 40; 41 |
| BDB08283.0 | 1 K 6; Ex 25–38 |
| BDB08312.2 | Lv 14 |
| BDB08347.7 | Lv 13; 14 |
| BDB08400.0 | Jos 9 |
| BDB08417.1 | Nu 34 |
| BDB08437.1 | 2; 3; Lv 23; Nu 28 |
| BDB08437.2 | 2 |
| BDB08445.0 | Je 30 |
| BDB08479.0 | Nu 30 |
| BDB08479.1 | 1 K 6; 7 |
| BDB08544.4 | Gn 50 |
| BDB08615.2 | Nu 32 |
| BDB08620.1 | 40; 42; 25; 37 |
| BDB08637.2 | 23 |
| BDB08642.1 | 7 |
| BDB08691.0 | 2 |
| BDB08691.5 | Lv 23; Nu 28; 29 |
| BDB08710.2 | Lv 26 |
| BDB08710.7 | Is 24–26 |
| BDB08730.5 | 16; 17 |
| BDB08741.4 | 1 Macc 5:43; 5:44; 2 Macc 12:21 |
| BDB08804.0 | Je 5; 1 S 18; Gn 34; Gn 22; Dn 8:1; Dt 34 |
| BDB08804.10 | 1 S 3 |
| BDB08829.0 | Jb 22 |
| BDB08842.2 | 2 K 25 |
| BDB08870.1 | Jos 21; 2 K 18; Is 36; 1 Ch 27 |
| BDB08870.7 | 1 K 6 |
| BDB08881.0 | Is 54; Is 54 |
| BDB08884.2 | 24; 25; 26; 27 |
| BDB08892.0 | Is 32; Jo 2; Is 28 |
| BDB08897.0 | Psalm 18 |
| BDB08933.2 | 1 Jn 2:16 |
| BDB08954.1 | 2 |
| BDB09006.9 | 2 Ch 10 |
| BDB09108.2 | Gn 14 |
| BDB09173.0 | 34 |
| BDB09179.1 | Je 3 |
| BDB09406.1 | 2 S 24 |
| BDB09416.1 | Am 2 |
| BDB09430.4 | 1 Ch 8 |
| BDB09445.2 | Psalm 32; 42; 44; 45; 52; 53; 54; 55; 74; 78; 88 |
| BDB09466.1 | Pr 2 |
| BDB09486.6 | Lv 16 |
| BDB09531.1 | 1 K 1–12; 1 K 1–12; 13; 2 K 25 |
| BDB09547.0 | Lv 21 |
| BDB09565.1 | 22; 23 |
| BDB09565.4 | 18 |
| BDB09583.4 | Nu 24 |
| BDB09591.8 | 1 S 28 |
| BDB09600.2 | Am 6 |
| BDB09606.3 | Psalm 76 |
| BDB09636.1 | Mi 4 |
| BDB09681.6 | Mar. 2 |
| BDB09768.0 | Psalm 42; 43 |
| BDB09815.1 | Ex 21 |
| BDB09871.6 | Ex 25–38 |
| BDB09871.7 | Nu 25 |
| BDB09924.0 | Psalm 119 |
| BDB09933.3 | 9 |
| BDB09940.0 | Rev. 20 |
| BDB09960.7 | 1:30 |
| BDB09973.0 | Ex 24 |
| BDB09985.1 | 25–40; 40 |
| BDB10001.19 | 1 K 2 |
| BDB10001.26 | Ho 10 |
| BDB10032.8 | Ex 14 |
| BDB10046.1 | 2; 3; 2 |
| BDB10062.1 | 2 |
| BDB10085.3 | Lv 14; 45; 46 |
| BDB10098.0 | Dt 18; Je 18; Psalm 67 |
| BDB10098.16 | 1 K 2 |
| BDB10098.20 | 17; 25; Je 41 |
| BDB10128.18 | 40; 44; 48 |
| BDB10154.2 | 14; 15; 16 |
| BDB10170.1 | Nu 17 |
| BDB10181.2 | Gn 11 |
| BDB10218.1 | 48; 40–47 |
| BDB10242.2 | Nu 26; Jos 13–21; Nu 3 |
| BDB10285.7 | Am 2 |
| BDB10305.0 | Is 62 |
| BDB10307.0 | 2 S 18 |
| BDB10307.3 | Nu 7 |
| BDB10316.0 | Je 6 |
| BDB10332.0 | Is 35 |
| BDB10395.1 | Lv 13 |
| BDB10406.1 | 40 |
| BDB10432.10 | Gn 14 |
| BDB10447.1 | Jb. 28 |
| BDB10570.3 | 13 |
| BDB10570.4 | 40; 41 |
| BDB10635.3 | Am 1 |
| BDB10640.9 | 2 K 19 |
| BDB10702.3 | 9:3 |
| BDB11263.2 | 2 Macc. 1:6 |

### Leftover tags of the digitization (4)

Their text is kept, the tag dropped (rule 6).

| Sub-entry | Tag | Text |
|---|---|---|
| BDB02002.1 | `chbr` | 19:13 |
| BDB03452.0 | `eht` | ሐረመ፡ prohibit from common use, consecrat… (never closed: the rest of the sub-entry) |
| BDB04526.0 | `d` | f. |
| BDB08800.3 | `l` | Rēš |

### Sub-entries not paired with OpenScriptures (21)

No lettered number or TWOT number for these; their Strong's numbers and
text are Aquifer's as usual.

| Sub-entry | Headword |
|---|---|
| BDB00156.9 | אֲדֹרָם |
| BDB00717.1 | אַף כִּי |
| BDB01971.2 | גִּתַּיִם |
| BDB04238.6 | שׁוּעַ |
| BDB04238.7 | שׁוּעַ |
| BDB04632.4 | כַּר |
| BDB04932.4 | לִפְנִים |
| BDB06823.3 | בֵּית ע |
| BDB07688.1 | פְּלֽנִי |
| BDB07972.3 | ח |
| BDB08120.13 | חיה |
| BDB08293.4 | צְפוֺנִי |
| BDB08312.23 | צֹר |
| BDB08347.4 | חרד |
| BDB08379.0 | צוּר |
| BDB08804.1 | רָאֶה |
| BDB08897.3 | לֵין ר |
| BDB09113.2 | מִרְמָה |
| BDB09340.3 | ר |
| BDB09420.4 | אֲשוֺחֵחַ |
| BDB11101.5 | מַרְבַּךְ |

<!-- quirks: generated by swordtools.build -->
### Homograph numerals misread as digits (29)

Rule 8: read, and printed, as the numeral OpenScriptures' entry has.

| Sub-entry | Printed | Read |
|---|---|---|
| BDB01456.1 | 1. | I. |
| BDB03210.0 | 1. | I. |
| BDB06058.0 | 1. | I. |
| BDB06122.3 | 1. | I. |
| BDB06277.1 | 1. | I. |
| BDB07551.0 | 1. | I. |
| BDB08034.1 | 1. | I. |
| BDB08082.1 | 1. | I. |
| BDB08462.1 | 11. | II. |
| BDB08470.1 | 11. | II. |
| BDB08854.0 | 1. | I. |
| BDB08870.1 | 1. | I. |
| BDB08941.1 | 1. | I. |
| BDB08943.1 | 11. | II. |
| BDB09973.1 | 1. | I. |
| BDB10032.2 | 1. | I. |
| BDB10032.6 | 1. | I. |
| BDB10032.7 | 11. | II. |
| BDB10073.5 | 1. | I. |
| BDB10098.1 | 1. | I. |
| BDB10098.16 | 1. | I. |
| BDB10098.24 | 1. | I. |
| BDB10098.25 | 11. | II. |
| BDB10128.1 | 1. | I. |
| BDB10128.12 | 1. | I. |
| BDB10128.13 | 11. | II. |
| BDB10147.1 | 11. | II. |
| BDB10640.22 | 1. | I. |
| BDB10640.23 | 11. | II. |

### Homograph numerals without their dot, with two, or with a space before it (32)

Rule 8: tagged as printed.

| Sub-entry | Printed |
|---|---|
| BDB02790.2 | II  |
| BDB04613.0 | I  |
| BDB04632.4 | I  |
| BDB04694.0 | I  |
| BDB04698.0 | II  |
| BDB04714.0 | II  |
| BDB05037.5 | II.. |
| BDB06032.0 | II . |
| BDB06488.0 | I.. |
| BDB06490.5 | II.. |
| BDB06796.6 | I  |
| BDB07237.0 | III.. |
| BDB07342.3 | II  |
| BDB07852.0 | I  |
| BDB08086.3 | II  |
| BDB08092.0 | II  |
| BDB08097.0 | II  |
| BDB08101.2 | I  |
| BDB08101.5 | II  |
| BDB08185.0 | I . |
| BDB08378.0 | II.. |
| BDB08573.0 | I  |
| BDB08730.0 | I  |
| BDB08829.9 | II  |
| BDB08852.0 | II  |
| BDB08858.0 | I  |
| BDB10098.2 | II  |
| BDB10098.17 | II  |
| BDB10492.3 | II  |
| BDB10492.7 | I. II  |
| BDB10514.2 | II  |
| BDB10615.0 | I  |

### Homograph numerals that differ from OpenScriptures' (86)

Rule 8: the tag follows Aquifer's text. Mostly cross-references that name several homographs, and sub-entries one of the two editions numbers and the other doesn't.

| Sub-entry | Aquifer | OpenScriptures |
|---|---|---|
| BDB00198.3 | I | (none) |
| BDB00198.8 | I | (none) |
| BDB00212.0 | II | III |
| BDB00247.0 | I | (none) |
| BDB00250.6 | III | (none) |
| BDB00850.3 | (none) | II |
| BDB01915.3 | I | I II |
| BDB02304.1 | I | (none) |
| BDB02304.2 | II | I |
| BDB02790.1 | (none) | I |
| BDB03049.0 | (none) | I |
| BDB03251.16 | (none) | I |
| BDB03279.1 | (none) | I |
| BDB03309.1 | I | I II |
| BDB03360.0 | (none) | I |
| BDB03406.0 | (none) | I |
| BDB04185.0 | (none) | II |
| BDB04238.4 | II | I |
| BDB04238.5 | III | II |
| BDB04238.6 | I | (none) |
| BDB04238.7 | II | (none) |
| BDB04434.2 | I | II |
| BDB04526.0 | II | I |
| BDB04527.0 | I | II |
| BDB04632.4 | I | (none) |
| BDB04632.5 | II | I |
| BDB04632.6 | III | II |
| BDB04713.0 | (none) | I |
| BDB04999.13 | II | I |
| BDB04999.14 | (none) | II |
| BDB05043.3 | I | II |
| BDB05125.6 | II | I |
| BDB05125.7 | I II | II |
| BDB05415.4 | (none) | I |
| BDB05415.5 | I | II |
| BDB05415.6 | II | (none) |
| BDB05444.2 | (none) | II III |
| BDB05554.0 | (none) | I |
| BDB05554.1 | I | II |
| BDB05957.2 | II | I |
| BDB06006.2 | (none) | II |
| BDB06028.0 | I I | I |
| BDB06261.3 | (none) | II |
| BDB06279.1 | (none) | II |
| BDB06298.2 | (none) | II |
| BDB06796.7 | (none) | II III |
| BDB07084.4 | II | I |
| BDB07385.3 | I | (none) |
| BDB07403.0 | VI | (none) |
| BDB07688.1 | I | (none) |
| BDB07688.2 | (none) | I |
| BDB07829.2 | I II | (none) |
| BDB07887.0 | (none) | I |
| BDB07899.1 | (none) | I |
| BDB07941.11 | (none) | I II |
| BDB07991.6 | (none) | I |
| BDB08082.2 | (none) | I |
| BDB08120.9 | II | (none) |
| BDB08219.3 | (none) | I II III |
| BDB08312.23 | II | (none) |
| BDB08379.0 | I | (none) |
| BDB08683.0 | (none) | I |
| BDB08775.2 | I | II |
| BDB08786.2 | II | I |
| BDB08804.2 | I | (none) |
| BDB08804.3 | II | I |
| BDB08804.4 | III | II |
| BDB08879.0 | (none) | II |
| BDB08910.0 | (none) | I |
| BDB09061.5 | (none) | II |
| BDB09108.3 | (none) | I II |
| BDB09113.2 | II | (none) |
| BDB09120.4 | I II | (none) |
| BDB09150.3 | (none) | I |
| BDB09162.2 | (none) | I |
| BDB09170.0 | (none) | I |
| BDB09470.3 | II | (none) |
| BDB09796.2 | II | (none) |
| BDB09885.7 | (none) | II |
| BDB09914.2 | (none) | I |
| BDB10246.7 | I | II |
| BDB10270.1 | (none) | I |
| BDB10371.3 | I | II |
| BDB10823.0 | (none) | II |
| BDB11044.1 | I | II |
| BDB11475.1 | II | I |

### Openings not tagged (58)

Rule 8: these sub-entries don't open with a headword in the usual form (a cross-reference, a headword in bold, a list of prefixes); their text is left as it is.

| Sub-entry | Opening |
|---|---|
| BDB00416.0 | :283 [אָיַב]:283 vb. be hostile to (As. aibu (v. Dlw), enemy… |
| BDB00582.6 | [† אֻמָּה] n.f. tribe, people (Ar. أُمَّةٌ; As. ummatu cf. J… |
| BDB02244.0 | •הַ, הַ, הָ, הֶ (on the use of these different forms, see th… |
| BDB03490.1 | † v. חָרוּץ n.m.:Pr 8:10 gold, poet. (Ph. חרץ, v. DrSm xxvii… |
| BDB03834.6 | ´יְהוֺ n.pr. cpd. with, v. sub יהוה supr. pp. 219 ff. |
| BDB03854.2 | ´יו = ´יְהוֺ n.pr. cpd. with, v. sub יהוה supr. p. 222:—viz.… |
| BDB03918.4 | † (מֵיטָב) n.[m.] the best, only cstr. מֵיטַב and as superl.… |
| BDB04851.0 | †II. [לוּן] vb. murmur, only Ex 15, 16, 17, Nu 14, 16, 17, a… |
| BDB04851.1 | †[תְּלֻנָּה] n.f. murmuring;—pl. cstr. תְּלֻנּוֺת (תְּלוּנֹּ… |
| BDB04853.0 | †[לוּעַ, or לָעַע] vb. swallow, swallow down (Syr. ܠܰܥ, ܠܳܥ … |
| BDB04958.3 | †II.לֶ֫שֶׁם n.pr.loc. variant of לַיִשׁ (whence WeDe gent 37… |
| BDB04972.1 | •מַ v. מָה. •מִ v. מִן. p. 552, 577 |
| BDB05075.2 | † II. מַהֵר adv. quickly, speedily (strictly Pi. inf. abs.) … |
| BDB05082.2 | †III. [מָהַר] vb. denom. acquire by paying purchase-price (A… |
| BDB06461.0 | II. סגר (√ of foll.; cf. appar. Ar. سَجَرَ fill with water L… |
| BDB06823.3 | ´בֵּית ע, v. p. 112. |
| BDB07042.0 | I. [עִיף] = II. עוּף q.v. for עֵיפָה, עֵיפַי etc. p.734 |
| BDB07481.9 | I. עָשׁ Jb 9:9 prob. error for עישׁ, v. עַ֫יִשׁ p. 747. |
| BDB07481.10 | II. עָשׁ v. עשׁשׁ. |
| BDB08293.4 | —I. צְפוֺנִי v. צִפְיוֺן sub I. חמה |
| BDB08303.0 | I. צפע (√ of following; meaning dub., perh. hiss, onomatop.,… |
| BDB08575.3 | v. קְלִיטָא. p.885, 887, above |
| BDB08897.3 | v.´לֵין ר:, II. לַיִן c. p. 745 |
| BDB09340.3 | ´ר: 1 K 7:18 +, pl. שְבָכוֺת v:41 + , שְבָכִים v:17;—1. prob… |
| BDB09576.0 | •שֶׁ, also († Gn 6:3 [? v. 4 a], Ju 5:7, 5:7, Ct 1:7, Jb 19:… |
| BDB09940.4 | † (שְׁכַנְיָ֫ה(וּ)) n.pr.m. (´י: hath taken up his abode);—ש… |
| BDB10681.7 | ‡ † [אֲדַרְגָּזַר] n.m. counsellor (Pers. loan-word = andarž… |
| BDB10742.0 | 1082 ‡ אנתה Kt :14 (i.e. אַנְתָּה, peculiar to BAram.; Qr אַ… |
| BDB10750.1 | ‡ † אֲפָֽרְסָיֵא (K§ 52:2 d)) n.pr.pl.gent. Ezr 4:9, LXXL Ἀ… |
| BDB10750.2 | ‡ † אֲפָֽרְסְכָיֵא Ezr 5:6, 6:6 = (acc. to most) |
| BDB10750.3 | ‡ † אֲפָֽרְסַתְּכָיֵא4:9, n.pr.pl. gent., so most hitherto, … |
| BDB10765.12 | ‡ † אֻשַּׁרְנָא n.m. meaning and √ dub. (K§ 62 Buhl14);—‖בַּ… |
| BDB10796.2 | ‡ † בִּינָה n.f. understanding (BH; √; Targum בִּיוּנָא, Syr… |
| BDB10832.4 | ‡ † גְּדָֽבְרַיָּא n. m. pl. emph. Dn 3:2, 3:3, dub.: most t… |
| BDB10865.1 | ‡ † דהוא Kt, דֵּהָוֵא Qr, acc. to Thes and most n. pr. gent.… |
| BDB10874.0 | ‡† [דַּחֲוָה] n. f. dub.;—pl. abs. דַּחֲוָן Dn 6:19, Vrss co… |
| BDB10899.0 | ‡ † [דְּתָבָר] n. m. judge (loan-word fr. Pers. dâtabara, la… |
| BDB10904.0 | ‡ † [הַדָּבַר] n.m. counsellor, minister (Pers. loan-word; o… |
| BDB10964.3 | 1093 † חַ֫יִל n.m. power, strength, army (v. BH II. חול, חיל… |
| BDB10985.0 | † vb. be waste (v. BH II. חרב);—Hoph. Pf. הָחָרְבַָת Ezr 4:1… |
| BDB10985.1 | ‡ † חַרְטֹם n.m. magician (BH i.d., √ I. חרט);—abs. Dn 2:10;… |
| BDB11008.1 | ‡ † טַרְפְּלָיֵא n.pr.gent. so most, Ezr 4:9 (AndreasM 64 * … |
| BDB11014.0 | 1095 † [יְדָא] vb.Haph. praise (v. BH ידךְ);—Pt. act. מְהוֺד… |
| BDB11059.0 | 1097 † [כְּלַל] vb. complete (v. BH I. [כָּלַל]; but ´שַׁכ: … |
| BDB11059.2 | † adv. thus, as follows (BH כֵּן; Targum כֵּן, Syr. ܟܢ);—usu… |
| BDB11070.5 | 1098 כָּרְסֵא v. כסא |
| BDB11139.0 | ‡ † מִנְחָה n.f. gift, offering (BH id., √ מנח);—1. oblation… |
| BDB11162.0 | ‡ † נֶ֫גֶד prep. in front of, facing (= BH, v. √ p. 616:b; n… |
| BDB11205.0 | ‡ † [סְבַל] vb. si vera l. bear, carry a load (v. BH);—Pō‘. … |
| BDB11245.3 | ‡ † [עֶלְיוֺן] adj. id. (BH id.);—pl. of God, קַדִּישֵׁי עֶל… |
| BDB11280.2 | ‡ † [עַרְוָה] n.f. dishonour (√ערה, BH be naked (q.v.), עֶתְ… |
| BDB11283.1 | ‡ † [עָר M77*] n.m. foe (cf. Jaram. עֲרָר objection: on dub.… |
| BDB11324.3 | ‡ † צְדָא n.[m.] usu. (malicious) purpose (Hebraism form BH … |
| BDB11359.1 | ‡ † קְצַף n.[m.] wrath (of God) (only Syr. ܩܨܦܐ sadness, anx… |
| BDB11433.1 | ‡ † אֶשְׁתַּדּוּר n.m. revolt;—abs. Ezr 4:15, 4:19. |
| BDB11445.0 | 1115 † [שְׁחַת] vb. corrupt (TargumJ (once), Syr. ܫܚܛ; BH [ש… |
| BDB11480.0 | ‡ † [שְׁפַט] vb. judge (BH שָׁפַט);—Pt. as n.pl. abs. שָֽׁפְ… |
| BDB11506.2 | ‡ † תַּלְתִּי adj. denom (only BAram.) as subst. third (rule… |

### Misprinted labels (51)

Rule 9: tagged as the label meant (`[bold_label_typo]`), the text left as printed.

| Sub-entry | Printed | Read as |
|---|---|---|
| BDB01235.2 | n.prm. | n. pr. m. |
| BDB02889.0 | Poïlel. | Po‘lēl. |
| BDB02889.0 | Poïlal. | Po‘lal. |
| BDB03184.0 | Hitph. | Hithp. |
| BDB03195.0 | Pe‘ al‘ al | Pe‘al‘al |
| BDB03393.0 | Poïel | Po‘ēl |
| BDB03393.0 | Poïel | Po‘ēl |
| BDB03591.3 | Hiphp. | Hiph. |
| BDB03819.0 | Hitph. | Hithp. |
| BDB04318.0 | Pie1 | Pi. |
| BDB04361.0 | dmonstr. | demonstr. |
| BDB04893.0 | Poïlel | Po‘lēl. |
| BDB04951.0 | Oal | Qal |
| BDB04962.2 | Poïel | Po‘ēl |
| BDB05819.0 | Piïlel | Pi‘lel |
| BDB05825.0 | Pie1 | Pi. |
| BDB05828.0 | Hithpo(el | Hithpo‘l. |
| BDB05903.0 | Hithpoïl. | Hithpo‘l. |
| BDB05943.0 | Poï1. | Po‘l. |
| BDB05948.0 | Hithpoïlel | Hithpō‘leēl |
| BDB05989.0 | Poïlel | Po‘lēl. |
| BDB05989.0 | Hithpoïl. | Hithpo‘l. |
| BDB05997.0 | Poïle1 | Po‘lēl. |
| BDB06176.0 | Hithpoïl. | Hithpo‘l. |
| BDB06238.0 | Pilïel. | Pi‘lel |
| BDB06330.0 | v.b. | vb. |
| BDB06430.0 | Poï. | Po‘. |
| BDB06430.4 | perp. | perf. |
| BDB06477.0 | v.b. | vb. |
| BDB06623.0 | Qa1 | Qal |
| BDB06851.0 | v.b. | vb. |
| BDB06895.0 | Pō‘1. | Pō‘l. |
| BDB06997.0 | v.b. | vb. |
| BDB06999.0 | v.b. | vb. |
| BDB07000.0 | v.b. | vb. |
| BDB07226.6 | prop. | prep. |
| BDB07888.0 | P ō‘êl | Po‘ēl |
| BDB07932.4 | Pie1 | Pi. |
| BDB07932.4 | Paul | Pual |
| BDB08310.0 | v.b. | vb. |
| BDB08312.0 | v.b. | vb. |
| BDB08516.0 | v.b. | vb. |
| BDB08962.0 | Poō‘lal | Pō‘lal |
| BDB09061.3 | eipth. | epith. |
| BDB09179.3 | denim. | denom. |
| BDB09356.1 | bn. | n. |
| BDB09499.0 | Hitph. | Hithp. |
| BDB09634.0 | Hitph. | Hithp. |
| BDB10327.4 | n.prm. | n. pr. m. |
| BDB10957.0 | Hilph. | Hiph. |
| BDB11299.0 | v.b. | vb. |

### Sub-entries added from OpenScriptures (7)

Rule 13: BDB entries Aquifer's text lacks, with OpenScriptures' text (`[[added]]`).

| Sub-entry | OpenScriptures' entry | What it is |
|---|---|---|
| BDB00830.6a | a.fr.ah | Arisai, son of Haman |
| BDB03935.5a | j.bn.ag | Jalon, son of Ezra |
| BDB04259.8a | j.dz.aj | the Sharonite |
| BDB10841.1a | xc.ad.ac | Aramaic: to burst forth |
| BDB11422.1a | xv.aa.ac | Aramaic: Shealtiel |
| BDB11459.0a | xv.as.ab | Aramaic: ruler |
| BDB11491.1a | xv.bg.ac | Aramaic: Sheshbazzar |

### Sub-entries put back together (3)

Rule 13: Aquifer sets a part of one as a sub-entry of its own, under other words' numbers (`[[join]]`).

| Part | Of | What it is |
|---|---|---|
| BDB07084.18 | BDB07084.17 | II. of עַל, the preposition; filed under H834 and H3588 too, the words of עַל אֲשֶׁר and עַל כִּי |
| BDB06430.1 | BDB06430.0 | the Hiphil of סָבַב; filed under H4524, מֵסַב |
| BDB06430.2 | BDB06430.0 | the Hophal of סָבַב; filed under H4142, its participle |

### Strong's numbers added from OpenScriptures (116)

Rule 14: the sub-entry carried another number, or none, in Aquifer.

| Sub-entry | Headword | Number |
|---|---|---|
| BDB00261.5 | אֻרִים | H217b |
| BDB00280.3 | מֵאָז | H227b |
| BDB00371.0 | אָחַר | H3186 |
| BDB00391.1 | אִטִּי | H328a |
| BDB00590.9 | אֲמָנָה | H71 |
| BDB00620.1 | אֹמֶר | H561 |
| BDB00642.1 | אֲנִיָּה | H8386 |
| BDB00704.1 | אֵסוּר | H612 |
| BDB00704.7 | מוֺסֵר | H4147 |
| BDB00766.3 | אֵ֫צֶל | H1018 |
| BDB00929.7 | אֲשֻׁרִים | H839 |
| BDB00979.8 | בְּאֵרֹתִי | H1307 |
| BDB00979.14 | בּוֺר עָשָׁן | H3565 |
| BDB01146.3 | בֵּית | H1004a |
| BDB01159.19 | בֵּית חוֺרֹן | H2772 |
| BDB01159.20 | בֵּית חָנָן | H358 |
| BDB01159.24 | בֵּית לְבָאוֺת | H1011 |
| BDB01159.39 | בֵּית־עֵ֫קֶד הָרֹעִים | H7462a |
| BDB01276.5 | בָּמָה | H1117 |
| BDB01395.7 | בַּצָּרָה | H6869a |
| BDB01468.7 | יְבֶרֶכְיָ֫הוּ | H1296 |
| BDB01556.1 | גְּאוּלַי | H1350b |
| BDB01569.3 | גַּבַּי סַלָּי | H5543a |
| BDB01603.9 | גִּבעוֺן | H25 |
| BDB01632.4 | גַּד | H1408 |
| BDB01651.6 | הַגְּדוֺלִים | H1419b |
| BDB01819.17 | גִּלְגָּל | H1019 |
| BDB01855.6 | גָּמָל | H1581 |
| BDB01983.1 | דָּאָה | H7201 |
| BDB01990.3 | דִּבְיוֺנִים | H2755 |
| BDB02101.0 | דַּי | H4078 |
| BDB02274.4 | הֲדַדְעֶ֫זֶר | H1928 |
| BDB02435.2 | הָמַן | H1995b |
| BDB02544.0 | זֶה | H2088 |
| BDB02675.0 | זָנָה | H2185 |
| BDB02836.0 | חָדַד | H258 |
| BDB02836.4 | חֲדַד | H2316 |
| BDB03145.3 | חֲמוּדָה | H2532b |
| BDB03906.1 | חֵמָה | H2529b |
| BDB04099.0 | יָצַת | H6702 |
| BDB04103.4 | יָקְדְעָם | H3347 |
| BDB04554.6 | כִּסֵּא | H3676 |
| BDB04621.7 | כְּפִירִים | H3715b |
| BDB04671.0 | כָּרַר | H3769 |
| BDB04739.1 | תְּלָאָה | H4972 |
| BDB04760.4 | לֵב קָמָי | H3820b |
| BDB04808.1 | לִהְלֵהַּ | H3856b |
| BDB04893.0 | לִיץ | H3945 |
| BDB04980.2 | מוּם | H3971b |
| BDB04999.14 | מִבְרָח | H4014 |
| BDB05037.1 | מַד | H4067 |
| BDB05082.2 | מָהַר | H4116b |
| BDB05372.0 | מָלַל | H4135b |
| BDB05425.1 | מֵן | H4480b |
| BDB05793.1 | מֶ֫תֶג | H4965 |
| BDB05989.0 | נוּס | H5211 |
| BDB06122.3 | נָכוֺן | H3559b |
| BDB06228.6 | תַּפּוּחַ | H5887 |
| BDB06337.0 | נָשָא | H7721 |
| BDB06430.0 | סָבַב | H4142 |
| BDB06488.0 | סוּךְ | H3251 |
| BDB06738.1 | עוֺבָל | H5858a |
| BDB06745.14 | מַעְבָּרָה | H4569b |
| BDB06812.7 | עָדִין | H6112 |
| BDB06880.3 | עַוְלָה | H5932 |
| BDB06887.5 | עוֺנָה | H5868a |
| BDB06898.5 | תְּעֻפָה | H5774b |
| BDB06947.15 | (וְ)יַעֲזִיאֵל | H5815 |
| BDB07012.4 | עִיִּים | H5863 |
| BDB07603.1 | מֵפִיץ | H6327b |
| BDB07864.1 | פֶּ֫רַע | H6546 |
| BDB08048.13 | צִיד | H6737 |
| BDB08097.0 | צוּר | H6887a |
| BDB08113.2 | צָחִיחַ | H6708 |
| BDB08236.1 | צָנוּעַ | H6800b |
| BDB08263.1 | צֹ֫עַר | H6820 |
| BDB08365.2 | צַר | H1222 |
| BDB08462.7 | תִּקְוָה | H8616 |
| BDB08475.0 | קוֺט | H6990 |
| BDB08476.2 | קוֺלָיָה | H7041 |
| BDB08479.12 | מָקוֺם | H4725 |
| BDB08671.1 | מִקָצֹעַ | H4742 |
| BDB08671.2 | קָצַע | H7106b |
| BDB08697.0 | קָרָא | H7125 |
| BDB08710.10 | קִרְיַת אַרְבַּע | H704 |
| BDB08758.1 | קַר | H7119 |
| BDB08962.13 | רוֺמָם | H7319 |
| BDB09061.11 | מְרִיב בַּ֫עַל | H4648 |
| BDB09061.11 | מְרִיב בַּ֫עַל | H4810 |
| BDB09086.6 | רֵכָבִי | H7397a |
| BDB09210.0 | רָעַן | H7488a |
| BDB09238.3 | רָפָה | H7497a |
| BDB09340.2 | שְבָכָה | H7638 |
| BDB09354.0 | שָגָא | H7685a |
| BDB09534.0 | שְרָיָה(וּ) | H7798 |
| BDB09583.4 | שֵׁאת | H8351 |
| BDB09622.9 | תִּשְׁבֶּה | H8453b |
| BDB09707.0 | שָׁדַד | H7736 |
| BDB09723.8 | שְׁוָא | H7864 |
| BDB09778.0 | שׁוּט | H7742 |
| BDB09815.4 | שׁוּרָה | H8284 |
| BDB10186.0 | שָׁסַס | H7601 |
| BDB10186.1 | מְשִׁסָּה | H4882 |
| BDB10300.1 | שִׁקּוּי | H8249 |
| BDB10589.1 | תַּן | H8577a |
| BDB10589.1 | תַּן | H8568 |
| BDB10589.2 | תַּנִּין | H8565 |
| BDB10595.2 | תָּעַב | H8374 |
| BDB10706.4 | אָחֳרָן | H317 |
| BDB10759.3 | אַרְיוֺךְ | H746b |
| BDB10885.2 | דָּכְרָן | H1799b |
| BDB10962.1 | חַטָּיָא | H2402 |
| BDB11076.2 | כַּשְדָּי | H3679 |
| BDB11092.0 | לָהֵן | H2006b |
| BDB11357.0 | קצא | H7113 |
| BDB11475.0 | שְׁנָא | H8133 |

### References put back to the numbers BDB prints (309)

Rule 15: linked by Aquifer under the numbers of English Bibles.

| Sub-entry | Aquifer's link | Printed |
|---|---|---|
| BDB00008.0 | Num.17.11 | 28 |
| BDB00008.2 | Lev.6.3 | 5:23 |
| BDB00014.1 | Ps.40.17 | 40:18 |
| BDB00014.1 | Ps.70.5 | 70:6 |
| BDB00018.8 | 2Chr.14.1 | 13:23 |
| BDB00145.9 | 1Kgs.5.14 | 5:28 |
| BDB00156.4 | Ps.8.9 | 8:10 |
| BDB00168.0 | Ps.88.18 | 88:19 |
| BDB00188.0 | Lev.6.2 | 5:21 |
| BDB00188.0 | Lev.6.3 | 5:22 |
| BDB00317.11 | 1Chr.6.11 | 5:37 |
| BDB00317.11 | 1Chr.6.12 | 5:38 |
| BDB00317.16 | 1Chr.6.9 | 35 |
| BDB00371.0 | Ps.70.5 | 70:6 |
| BDB00450.0 | Ezek.21.28 | 21:33 |
| BDB00450.0 | Ezek.21.28 | 21:33 |
| BDB00450.2 | Ezek.21.32 | 21:37 |
| BDB00480.3 | Ps.59.17 | 59:18 |
| BDB00611.0 | Ps.31.24 | 31:25 |
| BDB00620.9 | 1Chr.6.11 | 1 Ch 5:37 |
| BDB00620.9 | 1Chr.6.11 | 5:37 |
| BDB00667.1 | Job.41.2 | 26 |
| BDB00695.0 | Joel.3.15 | 4:15 |
| BDB00717.0 | Ps.65.13 | 65:14 |
| BDB00748.1 | Joel.3.18 | 4:18 |
| BDB00879.0 | Ezek.21.31 | 21:36 |
| BDB00911.3 | Lev.6.6 | Lv 5:26 |
| BDB00911.3 | Lev.6.3 | 22 |
| BDB01020.1 | Num.16.49 | 17:14 |
| BDB01041.0 | Ps.6.10 | 11 |
| BDB01043.1 | Ps.49.20 | 49:21 |
| BDB01054.0 | Mal.4.1 | 3:19 |
| BDB01054.0 | Mal.4.5 | 3:23 |
| BDB01072.0 | Ps.108.13 | 108:14 |
| BDB01072.0 | Ps.108.13 | 108:14 |
| BDB01116.0 | Num.17.5 | 17:20 |
| BDB01128.0 | Ps.52.8 | 52:10 |
| BDB01146.0 | Hos.14.9 | 14:10 |
| BDB01146.2 | Job.41.6 | 40:30 |
| BDB01159.0 | Num.17.3 | 17:18 |
| BDB01159.0 | Num.17.6 | 17:21 |
| BDB01286.0 | Joel.3.6 | Jo 4:6 |
| BDB01286.0 | Joel.3.8 | 4:8 |
| BDB01286.0 | Joel.3.19 | 4:19 |
| BDB01310.0 | 1Kgs.5.18 | 1 K 5:32 |
| BDB01310.0 | 1Kgs.5.18 | 5:32 |
| BDB01310.0 | 1Kgs.5.18 | 1 K 5:32 |
| BDB01310.0 | 1Kgs.5.18 | 5:32 |
| BDB01366.4 | Ezek.21.32 | 21:36 |
| BDB01431.0 | Ezek.21.30 | 21:35 |
| BDB01431.0 | Ezek.21.30 | 21:35 |
| BDB01468.0 | Ps.68.35 | 68:36 |
| BDB01734.1 | Nah.2.13 | 14 |
| BDB01783.1 | Gen.32.32 | Gn 32:33 |
| BDB01783.1 | Gen.32.32 | 33 |
| BDB01855.0 | Ps.142.7 | 142:8 |
| BDB01855.1 | Joel.3.4 | Jo 4:4 |
| BDB01855.1 | Joel.3.7 | 4:7 |
| BDB01863.1 | Song.7.13 | 7:14 |
| BDB02022.1 | Jonah.1.17 | Jon 2:1 |
| BDB02022.1 | Jonah.1.17 | 2:1 |
| BDB02022.1 | Jonah.2.10 | 2:11 |
| BDB02022.1 | Jonah.1.17 | 2:1 |
| BDB02022.1 | Jonah.2.10 | 2:11 |
| BDB02022.1 | Jonah.1.17 | 1 |
| BDB02022.2 | Jonah.2.1 | Jon 2:2 |
| BDB02022.2 | Jonah.1.17 | 2:1 |
| BDB02022.2 | Jonah.1.17 | 2:1 |
| BDB02022.2 | Jonah.2.10 | 2:11 |
| BDB02050.6 | 2Kgs.12.21 | 12:22 |
| BDB02050.7 | Song.7.13 | 7:14 |
| BDB02050.7 | Song.7.13 | 7:14 |
| BDB02081.2 | Ps.45.17 | 45:18 |
| BDB02081.2 | Ps.22.30 | Psalm 22:31 |
| BDB02081.2 | Ps.22.31 | 22:32 |
| BDB02081.2 | Ps.22.30 | 22:31 |
| BDB02081.2 | Ps.22.31 | 32 |
| BDB02157.0 | Ezek.21.32 | 21:37 |
| BDB02161.0 | Ps.49.12 | Psalm 49:13 |
| BDB02161.0 | Ps.49.20 | 49:21 |
| BDB02311.10 | 1Chr.6.9 | 1 Ch 5:35 |
| BDB02311.10 | 1Chr.6.10 | 5:36 |
| BDB02311.21 | 1Chr.6.14 | 1 Ch 5:40 |
| BDB02311.21 | 1Chr.6.15 | 5:41 |
| BDB02311.27 | Joel.3.2 | Jo 4:2 |
| BDB02311.27 | Joel.3.12 | 4:12 |
| BDB02311.31 | 1Chr.11.13 | 1 Ch 11:38 |
| BDB02401.0 | Ps.56.13 | 56:14 |
| BDB02409.0 | Ps.64.10 | 64:11 |
| BDB02428.0 | Joel.2.29 | Jo 3:2 |
| BDB02428.0 | Joel.3.1 | 4:1 |
| BDB02429.1 | Joel.3.14 | Jo 4:14 |
| BDB02429.1 | Joel.3.14 | 4:14 |
| BDB02429.1 | Joel.3.14 | Jo 4:14 |
| BDB02429.1 | Joel.3.14 | 4:14 |
| BDB02487.1 | Joel.3.17 | 4:17 |
| BDB02530.1 | Ps.51.19 | 51:21 |
| BDB02544.0 | 1Sam.21.15 | 21:16 |
| BDB02544.0 | Ps.48.14 | 48:15 |
| BDB02597.1 | Mal.4.1 | 19 |
| BDB02621.0 | Ezek.21.32 | 21:37 |
| BDB02621.0 | Ezek.21.32 | 21:37 |
| BDB02654.0 | Ps.59.17 | 59:18 |
| BDB02654.0 | Ps.7.17 | 7:18 |
| BDB02654.0 | Ps.21.13 | 21:14 |
| BDB02687.1 | Ezek.21.31 | 21:36 |
| BDB02687.1 | Ezek.21.31 | 21:36 |
| BDB02735.1 | Ps.102.28 | 102:29 |
| BDB02735.5 | Hos.2.23 | 25 |
| BDB02857.1 | Song.7.13 | 7:14 |
| BDB02902.1 | Ps.108.13 | 108:14 |
| BDB02935.0 | Ps.70.5 | 70:6 |
| BDB02946.0 | Ezek.21.29 | 21:34 |
| BDB03035.1 | 1Kgs.5.7 | 5:21 |
| BDB03089.2 | Ezek.21.29 | 21:34 |
| BDB03279.1 | Ps.52.8 | 52:10 |
| BDB03324.0 | Ps.51.19 | 51:21 |
| BDB03416.1 | Ezek.21.28 | 21:33 |
| BDB03459.2 | Deut.23.25 | 23:26 |
| BDB03474.1 | Ezek.21.28 | 21:33 |
| BDB03483.2 | Joel.3.14 | Jo 4:14 |
| BDB03483.2 | Joel.3.14 | 4:14 |
| BDB03511.1 | Ezek.21.31 | 21:36 |
| BDB03615.1 | Ezek.21.28 | 33 |
| BDB03640.1 | Ps.52.9 | 52:11 |
| BDB03640.1 | Ps.54.6 | 54:8 |
| BDB03765.3 | Jonah.2.10 | 2:11 |
| BDB03809.0 | Ps.45.17 | 45:18 |
| BDB03809.0 | Ps.142.7 | 142:8 |
| BDB03809.0 | Ps.7.17 | 7:18 |
| BDB03809.0 | Ps.140.13 | 140:14 |
| BDB03819.0 | Eccl.5.1 | 17 |
| BDB03862.0 | Ezek.21.29 | 21:34 |
| BDB03862.0 | Ezek.21.29 | 21:34 |
| BDB03862.0 | Mal.4.1 | 3:19 |
| BDB03862.0 | Mal.4.3 | 3:21 |
| BDB03862.0 | Joel.3.14 | 4:14 |
| BDB03862.0 | Gen.32.32 | 32:33 |
| BDB03901.0 | Ps.31.24 | 31:25 |
| BDB03997.0 | Job.41.8 | 40:32 |
| BDB04120.2 | Ps.49.20 | 49:21 |
| BDB04166.1 | Gen.32.32 | 33 |
| BDB04232.3 | Song.7.13 | 7:14 |
| BDB04232.3 | Song.7.13 | 7:14 |
| BDB04238.0 | Ps.20.9 | 20:10 |
| BDB04238.2 | Ps.42.11 | 42:12 |
| BDB04238.2 | Ps.53.6 | 53:7 |
| BDB04238.2 | Ps.53.6 | 53:7 |
| BDB04238.2 | Ps.42.11 | 12 |
| BDB04238.18 | Ps.38.22 | 38:23 |
| BDB04259.1 | Ps.92.15 | 92:16 |
| BDB04259.1 | Ps.140.13 | 140:14 |
| BDB04316.1 | Joel.3.15 | 4:15 |
| BDB04318.5 | Ps.57.11 | 57:12 |
| BDB04361.0 | 1Kgs.5.11 | 5:25 |
| BDB04382.0 | Ps.102.28 | 102:29 |
| BDB04402.1 | Ezek.21.30 | 21:35 |
| BDB04431.0 | Lev.6.2 | Lv 5:21 |
| BDB04431.0 | Lev.6.3 | 22 |
| BDB04526.0 | Num.17.11 | 17:26 |
| BDB04610.1 | Gen.32.32 | 32:33 |
| BDB04610.1 | Gen.32.32 | 32:33 |
| BDB04632.5 | Ps.65.13 | 65:14 |
| BDB04632.5 | Ps.65.13 | 65:14 |
| BDB04632.7 | 1Kgs.5.11 | 25 |
| BDB04644.0 | Job.41.6 | 40:30 |
| BDB04679.0 | 1Kgs.5.6 | 1 K 5:20 |
| BDB04679.0 | 1Kgs.5.6 | 5:20 |
| BDB04704.0 | Num.17.3 | 17:18 |
| BDB04732.0 | Hos.2.23 | 2:25 |
| BDB04732.0 | Hos.2.23 | 2:25 |
| BDB04732.2 | Hos.2.23 | 2:25 |
| BDB04732.3 | Hos.2.23 | 2:25 |
| BDB04760.0 | Isa.13.1 | Is 13–14:23 |
| BDB04760.2 | Ps.64.10 | 64:11 |
| BDB04851.0 | Num.17.5 | 17:20 |
| BDB04851.1 | Num.17.5 | 17:20 |
| BDB04958.1 | Neh.10.38 | 10:39 |
| BDB04958.1 | Neh.10.39 | 40 |
| BDB04962.1 | Job.40.1 | 40:25 |
| BDB05018.1 | Song.7.13 | 7:14 |
| BDB05018.1 | Song.7.13 | 7:14 |
| BDB05140.0 | Num.16.49 | 17:14 |
| BDB05140.0 | Ps.48.14 | 48:15 |
| BDB05298.0 | Exod.22.1 | 21:37 |
| BDB05298.0 | Joel.3.3 | Jo 4:3 |
| BDB05298.0 | Joel.3.6 | 4:6 |
| BDB05298.0 | Joel.3.7 | 4:7 |
| BDB05298.0 | Joel.3.8 | 4:8 |
| BDB05298.0 | Joel.3.8 | 4:8 |
| BDB05396.0 | Ps.60.12 | 60:13 |
| BDB05429.11 | 1Kgs.5.13 | 1 K 5:27 |
| BDB05429.11 | 1Kgs.5.13 | 27 |
| BDB05506.0 | Lev.6.2 | 5:21 |
| BDB05549.0 | Lev.6.3 | Lv 5:22 |
| BDB05549.0 | Lev.6.4 | 5:23 |
| BDB05580.14 | Ezek.21.31 | 21:36 |
| BDB05649.0 | Ezek.21.28 | 33 |
| BDB05735.3 | Ps.18.50 | 18:51 |
| BDB05753.0 | Ps.49.20 | 49:21 |
| BDB05835.2 | Ezek.21.28 | 21:33 |
| BDB05872.1 | Ps.52.9 | 52:11 |
| BDB05875.1 | Joel.3.15 | 4:15 |
| BDB05875.1 | Joel.3.15 | 4:15 |
| BDB05886.0 | Gen.32.32 | 32:33 |
| BDB05896.2 | Ps.54.7 | 54:8 |
| BDB05963.0 | Num.17.4 | Nu 17:19 |
| BDB05963.0 | Num.17.7 | 17:22 |
| BDB06076.3 | Num.17.10 | 17:25 |
| BDB06076.3 | Num.17.2 | Nu 17:17 |
| BDB06076.3 | Num.17.2 | 17:17 |
| BDB06076.3 | Num.17.2 | 17:17 |
| BDB06076.3 | Num.17.2 | 17:17 |
| BDB06213.4 | Num.30.16 | 30:17 |
| BDB06250.1 | Ps.56.13 | 56:14 |
| BDB06298.0 | Job.41.2 | 40:26 |
| BDB06312.0 | Joel.3.21 | Jo 4:21 |
| BDB06312.0 | Joel.3.21 | 4:21 |
| BDB06337.3 | Num.17.2 | 17 |
| BDB06365.3 | Gen.32.32 | Gn 32:33 |
| BDB06365.3 | Gen.32.32 | 33 |
| BDB06395.0 | Ps.53.6 | 53:7 |
| BDB06395.0 | Song.7.13 | 7:14 |
| BDB06430.4 | Ps.12.8 | 12:9 |
| BDB06430.4 | Joel.3.12 | 4:12 |
| BDB06580.1 | Ps.46.11 | 46:12 |
| BDB06580.1 | Ps.9.20 | 9:21 |
| BDB06712.0 | Exod.8.1 | 7:26 |
| BDB06712.1 | Ps.69.36 | 69:37 |
| BDB06745.6 | Ezek.21.31 | 21:36 |
| BDB06791.3 | Gen.32.32 | 32:33 |
| BDB06851.7 | Num.17.10 | 17:25 |
| BDB06880.3 | Ps.92.15 | 92:16 |
| BDB06880.3 | Ps.92.15 | 16 |
| BDB06939.0 | Mal.4.1 | 3:19 |
| BDB06947.2 | Ps.59.17 | 18 |
| BDB06947.2 | Ps.21.13 | 14 |
| BDB06972.1 | Ps.70.5 | 70:6 |
| BDB06972.5 | Ps.60.12 | 60:13 |
| BDB06972.5 | Ps.40.17 | 40:18 |
| BDB06972.5 | Ps.44.26 | 44:27 |
| BDB06972.10 | 1Chr.6.9 | 1 Ch 5:35 |
| BDB06972.10 | 1Chr.6.9 | 5:35 |
| BDB06997.0 | Ps.65.13 | 65:14 |
| BDB07084.17 | Ps.42.11 | 12 |
| BDB07084.17 | Ps.57.11 | 57:12 |
| BDB07084.17 | 1Kgs.5.6 | 5:30 |
| BDB07084.17 | Ps.140.10 | 140:11 |
| BDB07084.17 | Job.41.6 | 40:30 |
| BDB07084.17 | Num.17.4 | Nu 17:21 |
| BDB07084.17 | Num.17.10 | 17:25 |
| BDB07133.2 | Ps.48.14 | 48:15 |
| BDB07137.1 | Ps.52.9 | 52:10 |
| BDB07137.1 | Ps.30.12 | 30:13 |
| BDB07137.1 | Ps.89.52 | 89:53 |
| BDB07158.1 | Lev.6.2 | 5:21 |
| BDB07158.1 | Lev.6.2 | 5:21 |
| BDB07170.1 | Ps.46.11 | 46:12 |
| BDB07170.5 | Ezek.21.28 | 21:33 |
| BDB07170.6 | Neh.4.3 | 3:35 |
| BDB07205.2 | 1Chr.6.2 | 1 Ch 5:28 |
| BDB07205.2 | 1Chr.6.3 | 5:29 |
| BDB07223.2 | Ezek.21.25 | 21:30 |
| BDB07223.2 | Ezek.21.29 | 21:34 |
| BDB07226.6 | Ps.44.26 | 44:27 |
| BDB07237.4 | Ps.40.17 | 40:18 |
| BDB07237.4 | Ps.70.5 | 70:6 |
| BDB07278.1 | Joel.3.18 | 4:18 |
| BDB07313.1 | 1Kgs.5.6 | 1 K 5:20 |
| BDB07313.1 | 1Kgs.5.18 | 5:32 |
| BDB07410.6 | Ezek.21.30 | 21:35 |
| BDB07418.1 | Lev.6.6 | 5:25 |
| BDB07429.1 | Neh.4.2 | 3:34 |
| BDB07590.0 | Ezek.21.31 | 21:36 |
| BDB07738.1 | Ps.140.13 | 140:14 |
| BDB07780.1 | Ps.85.13 | 85:14 |
| BDB07799.6 | Lev.6.2 | Lv 5:21 |
| BDB07799.6 | Lev.6.4 | 5:23 |
| BDB07842.0 | Num.17.5 | Nu 17:20 |
| BDB07842.0 | Num.17.8 | 17:23 |
| BDB07941.0 | Ezek.21.28 | 21:33 |
| BDB07941.1 | Song.7.13 | 7:14 |
| BDB07941.4 | Ezek.21.28 | 21:33 |
| BDB08022.1 | Ps.51.19 | 51:21 |
| BDB08022.1 | Ps.85.13 | 85:14 |
| BDB08022.2 | Ps.22.31 | 22:32 |
| BDB08022.4 | Ps.75.10 | 75:11 |
| BDB08022.5 | 1Chr.6.8 | 1 Ch 5:34 |
| BDB08022.5 | 1Chr.6.8 | 5:34 |
| BDB08022.5 | 1Chr.6.12 | 1 Ch 5:38 |
| BDB08022.5 | 1Chr.6.12 | 5:38 |
| BDB08034.3 | Neh.10.39 | 40 |
| BDB08048.9 | 1Sam.24.22 | 24:23 |
| BDB08092.3 | Ezek.21.29 | 21:34 |
| BDB08120.16 | Ps.53.6 | 53:7 |
| BDB08120.16 | Joel.3.17 | 4:17 |
| BDB08212.1 | 1Chr.12.40 | 12:41 |
| BDB08293.0 | Song.7.13 | 7:14 |
| BDB08962.18 | Neh.10.39 | 10:40 |
| BDB09313.1 | Ezek.21.29 | 21:34 |
| BDB09340.5 | Isa.16.18 | Is 16:8 |
| BDB09940.0 | Joel.3.21 | 4:21 |
| BDB10892.1 | Dan.6.28 | 6:29 |
| BDB10903.0 | Ps.5.12 | 5:13 |
| BDB11010.3 | Dan.4.35 | 4:32 |
| BDB11331.0 | Dan.6.28 | 6:29 |
| BDB11331.0 | Dan.6.28 | 6:29 |
| BDB11357.1 | Dan.4.29 | 4:26 |
| BDB11357.1 | Dan.4.34 | 4:31 |

### References to verses the Hebrew Bible doesn't have (286)

Rule 15: left as they are. Mostly misprints of BDB or of the digitization; which verse is meant needs the printed page.

| Sub-entry | Reference | Printed |
|---|---|---|
| BDB00008.0 | Deut.20.22 | 20:22 |
| BDB00008.5 | Job.28.32 | Jb 28:32 |
| BDB00145.2 | Ezek.20.49 | 20:49 |
| BDB00247.1 | Isa.55.17 | Is 55:17 |
| BDB00261.0 | Job.42.24 | Jb 42:24 |
| BDB00291.8 | 2Kgs.25.33 | 2 K 25:33 |
| BDB00304.0 | Isa.50.12 | Is 50:12 |
| BDB00317.29 | 2Sam.21.23 | 21:23 |
| BDB00476.0 | Deut.7.72 | 7:72 |
| BDB00582.1 | Ruth.2.24 | Ru 2:24 |
| BDB00674.0 | Isa.17.16 | Is 17:16 |
| BDB00678.1 | Gen.2.33 | Gn 2:33 |
| BDB00864.0 | Exod.14.34 | Ex 14:34 |
| BDB00866.0 | 1Sam.26.29 | 26:29 |
| BDB00979.16 | 1Chr.7.86 | 1 Ch 7:86 |
| BDB01054.0 | Gen.30.88 | Gn 30:88 |
| BDB01054.4 | 2Chr.32.38 | 2 Ch 32:38 |
| BDB01054.4 | Deut.16.25 | 16:25 |
| BDB01116.0 | Exod.18.28 | Ex 18:28 |
| BDB01146.0 | Job.28.33 | Jb 28:33 |
| BDB01159.0 | Gen.39.39 | 39 |
| BDB01159.7 | Josh.13.47 | Jos 13:47 |
| BDB01220.9 | Gen.9.33 | 9:33 |
| BDB01276.5 | 1Kgs.13.38 | 13:38 |
| BDB01286.0 | 2Chr.8.40 | 2 Ch 8:40 |
| BDB01286.0 | Lev.7.83 | 7:83 |
| BDB01310.0 | Deut.20.25 | 20:25 |
| BDB01310.0 | Job.22.33 | Jb 22:33 |
| BDB01310.3 | Ezra.5.26 | Ezr 5:26 |
| BDB01332.1 | 2Sam.6.26 | 2 S 6:26 |
| BDB01339.1 | Jer.28.27 | 28:27 |
| BDB01395.9 | Num.32.71 | Nu 32:71 |
| BDB01421.1 | 1Chr.21.33 | 1 Ch 21:33 |
| BDB01504.2 | Isa.39.9 | Is 39:9 |
| BDB01510.1 | 1Kgs.4.34 | 1 K 4:34 |
| BDB01510.1 | 1Kgs.9.36 | 9:36 |
| BDB01626.4 | Josh.16.27 | 16:27 |
| BDB01651.2 | Ps.150.11 | Psalm 150:11 |
| BDB01819.1 | Gen.38.52 | 38:52 |
| BDB01843.2 | 2Kgs.10.38 | 2 K 10:38 |
| BDB01926.1 | Jonah.1.17 | 17 |
| BDB01999.0 | 2Kgs.3.37 | 2 K 3:37 |
| BDB02161.0 | Jer.47.15 | Je 47:15 |
| BDB02382.0 | Hos.2.33 | 2:33 |
| BDB02382.0 | Exod.12.80 | Ex 12:80 |
| BDB02382.0 | Ezek.11.26 | 11:26 |
| BDB02401.0 | 1Sam.15.82 | 1 S 15:82 |
| BDB02409.0 | Prov.31.38 | Pr 31:38 |
| BDB02409.9 | Ps.35.88 | Psalm 35:88 |
| BDB02454.0 | Jer.13.33 | Je 13:33 |
| BDB02471.0 | Gen.16.19 | 19 |
| BDB02471.0 | Gen.16.36 | 36 |
| BDB02501.0 | Gen.16.18 | 16:18 |
| BDB02544.0 | Isa.27.22 | Is 27:22 |
| BDB02548.1 | 1Chr.28.29 | 1 Ch 28:29 |
| BDB02675.0 | Gen.38.34 | Gn 38:34 |
| BDB02701.1 | Ps.133.4 | Psalm 133:4 |
| BDB02735.1 | Lev.20.34 | 20:34 |
| BDB02743.1 | 1Sam.3.31 | 1 S 3:31 |
| BDB02847.0 | Zech.11.22 | Zc 11:22 |
| BDB02857.1 | Isa.4.15 | Is 4:15 |
| BDB02902.1 | 1Sam.11.16 | 11:16 |
| BDB02983.2 | Ps.1.15 | 1:15 |
| BDB02983.5 | Isa.16.18 | 16:18 |
| BDB02983.5 | Isa.50.20 | 50:20 |
| BDB03035.1 | Job.15.48 | Jb 15:48 |
| BDB03145.3 | Ezra.8.37 | Ezr 8:37 |
| BDB03152.3 | Isa.20.10 | 20:10 |
| BDB03152.3 | Isa.20.11 | 20:11 |
| BDB03205.1 | Gen.30.48 | 30:48 |
| BDB03226.0 | Exod.13.26 | Ex 13:26 |
| BDB03251.10 | 1Chr.7.89 | 1 Ch 7:89 |
| BDB03251.16 | Josh.11.29 | Jos 11:29 |
| BDB03311.0 | Ps.31.28 | Psalm 31:28 |
| BDB03335.0 | Isa.24.33 | Is 24:33 |
| BDB03338.0 | Esth.1.26 | Esdr 1:26 |
| BDB03416.1 | 1Sam.7.51 | 1 S 7:51 |
| BDB03423.0 | Lev.6.26 | Lv 6:26 |
| BDB03571.1 | Isa.59.24 | Is 59:24 |
| BDB03623.0 | Ruth.2.24 | Ru 2:24 |
| BDB03635.0 | Lev.12.28 | 12:28 |
| BDB03640.1 | Prov.2.28 | Pr 2:28 |
| BDB03699.0 | 1Sam.19.36 | 1 S 19:36 |
| BDB03723.3 | Exod.22.31 | 31 |
| BDB03797.0 | Isa.49.29 | Is 49:29 |
| BDB03809.3 | Neh.11.37 | Ne 11:37 |
| BDB03819.0 | Eccl.11.19 | Ec 11:19 |
| BDB03834.8 | Joel.4.30 | Jo 4:30 |
| BDB03862.0 | Hag.1.18 | 1:18 |
| BDB03862.0 | Mal.1.17 | Mal 1:17 |
| BDB03959.1 | Joel.2.29 | Jo 2:29 |
| BDB03997.0 | Josh.23.18 | Jos 23:18 |
| BDB03997.0 | Num.25.25 | 25:25 |
| BDB03997.0 | Deut.13.42 | Dt 13:42 |
| BDB04000.2 | Job.12.28 | Jb 12:28 |
| BDB04076.0 | Jer.26.33 | Je 26:33 |
| BDB04076.0 | Jer.5.44 | Je 5:44 |
| BDB04130.0 | 1Sam.21.23 | 21:23 |
| BDB04140.0 | 1Sam.1.38 | 1 S 1:38 |
| BDB04140.0 | 1Sam.30.34 | 1 S 30:34 |
| BDB04177.5 | Hag.2.27 | Hg 2:27 |
| BDB04194.1 | Hos.3.24 | 3:24 |
| BDB04201.0 | Jer.21.23 | 21:23 |
| BDB04201.0 | Jer.34.23 | 34:23 |
| BDB04201.2 | 2Sam.19.83 | 2 S 19:83 |
| BDB04201.8 | Gen.10.39 | Gn 10:39 |
| BDB04286.0 | 1Chr.22.20 | 22:20 |
| BDB04318.0 | Ps.8.24 | Ps 8:24 |
| BDB04382.0 | Job.39.41 | Jb 39:41 |
| BDB04434.0 | Gen.2.28 | 2:28 |
| BDB04554.6 | 2Chr.23.30 | 2 Ch 23:30 |
| BDB04610.1 | Job.13.31 | Jb 13:31 |
| BDB04629.1 | 1Chr.28.28 | 28 |
| BDB04704.0 | Ps.87.8 | Psalm 87:8 |
| BDB04704.0 | Jer.31.83 | Je 31:83 |
| BDB04730.0 | Exod.32.36 | Ex 32:36 |
| BDB04732.0 | Gen.13.19 | Gn 13:19 |
| BDB04732.1 | 2Sam.17.37 | 2 S 17:37 |
| BDB04760.2 | 1Sam.24.25 | 1 S 24:25 |
| BDB04760.2 | Ps.24.17 | 24:17 |
| BDB04817.1 | Ps.2.13 | Psalm 2:13 |
| BDB04824.0 | Prov.22.77 | Pr 22:77 |
| BDB04887.3 | Ps.16.17 | Psalm 16:17 |
| BDB04909.0 | Ps.19.68 | 19:68 |
| BDB04932.1 | Nah.2.15 | Na 2:15 |
| BDB04940.0 | Gen.16.21 | 16:21 |
| BDB04962.1 | Josh.7.29 | Jos 7:29 |
| BDB04962.1 | Prov.28.33 | Pr 28:33 |
| BDB04962.1 | Prov.25.33 | Pr 25:33 |
| BDB05075.0 | 1Sam.28.30 | 1 S 28:30 |
| BDB05140.0 | Gen.20.19 | 20:19 |
| BDB05140.0 | Num.17.35 | 17:35 |
| BDB05242.0 | Lev.12.32 | 12:32 |
| BDB05396.0 | 1Sam.24.28 | 1 S 24:28 |
| BDB05396.0 | 1Sam.21.31 | 1 S 21:31 |
| BDB05493.0 | Jer.10.34 | Je 10:34 |
| BDB05549.0 | Deut.22.30 | Dt 22:30 |
| BDB05649.0 | Isa.18.27 | Is 18:27 |
| BDB05649.0 | Isa.18.27 | Is 18:27 |
| BDB05680.8 | Job.13.36 | Jb 13:36 |
| BDB05815.0 | Jer.45.7 | 45:7 |
| BDB05886.0 | Neh.7.73 | Ne 7:73 |
| BDB05893.0 | Isa.46.20 | Is 46:20 |
| BDB05896.3 | 1Chr.29.31 | 1 Ch 29:31 |
| BDB05936.1 | Isa.18.27 | Is 18:27 |
| BDB05936.1 | 2Chr.5.26 | 2 Ch 5:26 |
| BDB06028.1 | Deut.21.28 | 21:28 |
| BDB06058.1 | Prov.22.32 | Pr 22:32 |
| BDB06076.0 | Ps.21.42 | Psalm 21:42 |
| BDB06076.0 | 2Sam.9.15 | 2 S 9:15 |
| BDB06122.0 | Deut.27.35 | Dt 27:35 |
| BDB06122.4 | Jer.47.17 | 47:17 |
| BDB06122.4 | Josh.11.33 | 11:33 |
| BDB06245.1 | Isa.3.30 | Is 3:30 |
| BDB06250.1 | Job.30.35 | Jb 30:35 |
| BDB06250.1 | Ps.13.8 | Psalm 13:8 |
| BDB06282.0 | Mic.4.30 | Mi 4:30 |
| BDB06282.0 | Dan.8.47 | Dn 8:47 |
| BDB06393.0 | Job.3.34 | Jb 3:34 |
| BDB06461.4 | Isa.3.28 | Is 3:28 |
| BDB06504.0 | 1Kgs.3.31 | 1 K 3:31 |
| BDB06504.0 | 2Kgs.16.32 | 2 K 16:32 |
| BDB06580.1 | Ps.17.31 | Sol. 17:31 |
| BDB06745.0 | Num.6.50 | Nu 6:50 |
| BDB06770.10 | Prov.5.26 | Pr 5:26 |
| BDB06865.1 | Exod.21.43 | Ex 21:43 |
| BDB06895.0 | Nah.1.16 | Na 1:16 |
| BDB06997.0 | Ps.65.15 | Psalm 65:15 |
| BDB07012.1 | Jer.12.19 | Je 12:19 |
| BDB07022.4 | 1Sam.23.29 | 1 S 23:29 |
| BDB07022.15 | Josh.15.84 | Jos 15:84 |
| BDB07084.4 | Num.28.37 | Nu 28:37 |
| BDB07084.17 | Zech.4.16 | Zc 4:16 |
| BDB07084.17 | Ps.125.6 | Psalm 125:6 |
| BDB07137.1 | 1Chr.26.34 | 1 Ch 26:34 |
| BDB07137.1 | 1Chr.26.41 | 26:41 |
| BDB07170.0 | Esth.7.17 | Est 7:17 |
| BDB07213.1 | Gen.10.40 | Gn 10:40 |
| BDB07336.0 | 2Sam.24.27 | 2 S 24:27 |
| BDB07364.1 | Lev.23.47 | Lv 23:47 |
| BDB07469.0 | Prov.31.39 | Pr 31:39 |
| BDB07469.0 | 2Kgs.8.66 | 2 K 8:66 |
| BDB07469.0 | Job.32.23 | Jb 32:23 |
| BDB07469.0 | 2Kgs.24.22 | 2 K 24:22 |
| BDB07481.5 | Zech.5.12 | Zc 5:12 |
| BDB07581.0 | Job.33.34 | Jb 33:34 |
| BDB07756.1 | Ezek.6.20 | Ez 6:20 |
| BDB07941.1 | Num.36.37 | 36:37 |
| BDB07967.0 | Gen.40.41 | Gn 40:41 |
| BDB07967.1 | Gen.40.41 | Gn 40:41 |
| BDB07982.1 | 1Sam.7.27 | 1 S 7:27 |
| BDB08022.1 | Ps.131.9 | Psalm 131:9 |
| BDB08022.2 | Job.37.28 | Jb 37:28 |
| BDB08022.2 | Isa.45.28 | Is 45:28 |
| BDB08022.4 | Ps.30.22 | 30:22 |
| BDB08022.5 | 2Chr.27.11 | 2 Ch 27:11 |
| BDB08048.3 | 1Sam.23.29 | 29 |
| BDB08048.3 | 1Sam.23.29 | 23:29 |
| BDB08062.2 | Num.15.81 | Nu 15:81 |
| BDB08293.2 | Jer.26.26 | Je 26:26 |
| BDB08405.1 | Gen.23.30 | 23:30 |
| BDB08437.1 | Joel.3.17 | 3:17 |
| BDB08479.0 | 1Sam.24.42 | 1 S 24:42 |
| BDB08479.12 | Eccl.3.30 | Ec 3:30 |
| BDB08498.1 | 2Chr.24.33 | 2 Ch 24:33 |
| BDB08570.1 | Job.10.25 | Jb 10:25 |
| BDB08579.0 | 2Kgs.20.30 | 2 K 20:30 |
| BDB08633.1 | Ezek.22.38 | 22:38 |
| BDB08662.1 | Isa.1.40 | Is 1:40 |
| BDB08662.1 | Isa.3.67 | Is 3:67 |
| BDB08686.1 | Josh.3.21 | Jos 3:21 |
| BDB08691.0 | 1Kgs.19.26 | 1 K 19:26 |
| BDB08699.1 | Exod.40.46 | Ex 40:46 |
| BDB08699.4 | 2Sam.19.48 | 2 S 19:48 |
| BDB08741.1 | Exod.27.22 | Ex 27:22 |
| BDB08804.0 | Ps.19.16 | Psalm 19:16 |
| BDB08829.0 | 2Sam.8.25 | 2 S 8:25 |
| BDB08829.9 | Deut.22.32 | Dt 22:32 |
| BDB08842.1 | Gen.30.48 | Gn 30:48 |
| BDB08858.0 | 1Chr.18.18 | 1 Ch 18:18 |
| BDB08870.3 | 2Chr.22.20 | 2 Ch 22:20 |
| BDB08931.0 | Prov.13.31 | Pr 13:31 |
| BDB08962.0 | Job.38.84 | Jb 38:84 |
| BDB08962.0 | Num.18.82 | 82 |
| BDB08988.0 | 2Chr.12.28 | 12:28 |
| BDB09006.3 | Neh.4.19 | Ne 4:19 |
| BDB09059.0 | Hos.14.14 | Ho 14:14 |
| BDB09061.2 | 1Chr.11.81 | 1 Ch 11:81 |
| BDB09061.3 | Hos.5.18 | Ho 5:18 |
| BDB09061.11 | 2Sam.16.25 | 16:25 |
| BDB09113.2 | Ps.59.19 | 59:19 |
| BDB09145.0 | Lev.20.55 | Lv 20:55 |
| BDB09166.1 | Gen.47.56 | Gn 47:56 |
| BDB09166.1 | Gen.47.57 | 47:57 |
| BDB09173.0 | Isa.27.20 | Is 27:20 |
| BDB09173.0 | Zech.13.17 | 13:17 |
| BDB09179.1 | Jer.3.30 | 3:30 |
| BDB09238.3 | 1Chr.20.20 | 20 |
| BDB09238.3 | 1Chr.20.22 | 22 |
| BDB09383.0 | 2Kgs.21.47 | 2 K 21:47 |
| BDB09383.0 | 1Kgs.19.28 | 1 K 19:28 |
| BDB09383.0 | Esth.9.36 | Esdr 9:36 |
| BDB09383.0 | Job.4.23 | 23b |
| BDB09445.2 | Ps.89.142 | 89:142 |
| BDB09450.4 | Exod.14.45 | Ex 14:45 |
| BDB09506.1 | Ps.16.14 | Psalm 16:14 |
| BDB09580.0 | Joel.3.16 | Jo 3:16 |
| BDB09653.0 | Job.42.19 | Jb 42:19 |
| BDB09653.7 | Amos.8.17 | 8:17 |
| BDB09681.2 | Exod.31.41 | Ex 31:41 |
| BDB09717.1 | Jer.21.40 | Je 21:40 |
| BDB09739.0 | Hos.3.15 | Ho 3:15 |
| BDB09739.0 | Lev.5.33 | Lv 5:33 |
| BDB09739.0 | Joel.3.7 | 3:7 |
| BDB09739.0 | Job.15.43 | Jb 15:43 |
| BDB09739.0 | Jer.46.39 | 46:39 |
| BDB09836.1 | Job.22.39 | Jb 22:39 |
| BDB09855.1 | Prov.9.20 | Pr 9:20 |
| BDB09933.1 | Ps.81.27 | Psalm 81:27 |
| BDB09933.6 | 1Sam.19.26 | 1 S 19:26 |
| BDB09973.0 | Ps.5.19 | Psalm 5:19 |
| BDB09985.1 | Lev.24.26 | Lv 24:26 |
| BDB10046.4 | Num.34.30 | Nu 34:30 |
| BDB10073.10 | Isa.15.16 | Is 15:16 |
| BDB10085.3 | Gen.28.28 | Gn 28:28 |
| BDB10098.0 | Deut.3.36 | Dt 3:36 |
| BDB10128.0 | Prov.21.33 | Pr 21:33 |
| BDB10128.10 | 2Kgs.7.24 | 2 K 7:24 |
| BDB10128.10 | 2Kgs.7.28 | 7:28 |
| BDB10128.13 | Num.24.64 | Nu 24:64 |
| BDB10154.1 | Joel.3.15 | 3:15 |
| BDB10170.1 | Zech.3.18 | Zc 3:18 |
| BDB10170.2 | Lev.13.93 | 13:93 |
| BDB10218.1 | Jer.19.27 | Je 19:27 |
| BDB10258.1 | Ps.136.33 | Psalm 136:33 |
| BDB10258.3 | Ps.29.23 | Psalm 29:23 |
| BDB10321.3 | Ezek.7.30 | 7:30 |
| BDB10403.0 | Prov.26.30 | Pr 26:30 |
| BDB10406.1 | 1Kgs.4.28 | 1 K 4:28 |
| BDB10406.1 | 1Kgs.4.28 | 1 K 4:28 |
| BDB10492.0 | Mal.3.31 | Mal 3:31 |
| BDB10492.0 | Gen.36.33-Gen.36.49 | Gn 36:33–49 |
| BDB10598.8 | Jer.1.27 | Je 1:27 |
| BDB10997.6 | Dan.5.31 | 5:31 |
| BDB11132.0 | Dan.6.30 | 6:30 |
| BDB11336.3 | Ezra.5.23 | 5:23 |

### Counts that stood inside a Hebrew word (0)

Rule 16: moved out of it.

| Sub-entry | Text |
|---|---|

### Links led astray by a misread letter (20)

Rule 17: the word stays as the digitization has it; the link leads to the word meant (`[[link]]`).

| Sub-entry | Word | Meant | Aquifer's link | Now |
|---|---|---|---|---|
| BDB04980.7 | אבל | אכל | BDB00067 | BDB00450 |
| BDB05117.4 | חוק | צוק | BDB02917 | H6693 |
| BDB05549.4 | צור | צוד | BDB08097 | BDB08048 |
| BDB05554.1 | נחה | נצה | BDB06027 | H5327A |
| BDB05554.11 | נחה | נצה | BDB06027 | H5327A |
| BDB05566.3 | חלל | צלל | BDB03082 | BDB08169 |
| BDB05566.7 | חפה | צפה | BDB03309 | H6822 |
| BDB05566.8 | חפן | צפן | BDB03314 | BDB08293 |
| BDB05611.6 | מדה | מרה | BDB05043 | BDB05633 |
| BDB05633.10 | רחץ | רצץ | BDB09043 | BDB09276 |
| BDB08120.20 | חנק | צנק | BDB03276 | BDB08238 |
| BDB08188.7 | חלל | צלל | BDB03089 | BDB08169 |
| BDB08201.4 | חמם | צמם | BDB03171 | BDB08206 |
| BDB08206.2 | חמם | צמם | BDB03171 | BDB08206 |
| BDB08287.4 | חפה | צפה | BDB03309 | H6822 |
| BDB08697.1 | קדא | קרא | BDB08691 | BDB08697 |
| BDB09082.3 | רבך | רכך | BDB08867 | H7401 |
| BDB09108.3 | דום | רום | BDB02070 | H7311A |
| BDB10313.2 | פער | קער | BDB07783 | BDB08642 |
| BDB10640.20 | רחה | רצה | BDB09017 | BDB09259 |

### Links put on a word misread by one letter (30)

Rule 17: the word stays as the digitization has it; the link leads where OpenScriptures' does.

| Sub-entry | Word | Meant | Links to |
|---|---|---|---|
| BDB00049.3 | ביה | בית | H1004B |
| BDB00567.6 | אמס | אממ | BDB00582 |
| BDB01146.9 | בזץ | בוצ | BDB01079 |
| BDB01626.3 | נבב | גבב | BDB01569 |
| BDB01741.2 | גזו | גזז | H1494 |
| BDB01994.4 | עלמן ד | אלמנד | H5963 |
| BDB02454.8 | נחל | נצל | BDB06282 |
| BDB02756.1 | חבנ | חבב | H2245 |
| BDB03220.4 | חמס | חממ | BDB03171 |
| BDB03235.4 | צנה | חנה | H2583 |
| BDB03739.2 | ביס | בוס | H0947 |
| BDB04084.1 | צהק | צחק | BDB08120 |
| BDB04652.5 | כִּדְכָּרָה | כרכרה | BDB04671 |
| BDB06947.20 | כֵּית־ע | ביתע | H1041 |
| BDB07170.10 | עַמִּיהוּד | עמיחוד | H5989 |
| BDB07618.2 | פזו | פזז | BDB07621 |
| BDB07653.4 | פִּלֶנֶשׁ | פלגש | BDB07679 |
| BDB08120.17 | חוה | צוה | H6680 |
| BDB08188.5 | חלל | צלל | BDB08169 |
| BDB08312.13 | חפה | צפה | H6823 |
| BDB08312.16 | חוץ | צוצ | H6692A |
| BDB08342.0 | חרר | צרר | BDB08372 |
| BDB09017.2 | רָחִיט | רהיט | BDB08943 |
| BDB09061.13 | רִיעַ | רוע | BDB08983 |
| BDB09426.3 | שכד | שככ | H5526F |
| BDB09815.5 | שְרָיָךְ | שריה | BDB09534 |
| BDB10640.15 | רמת | רמה | BDB09120 |
| BDB10971.3 | יחוּ | יחמ | BDB11023 |
| BDB11017.5 | שֵׁיוֵב | שיזב | BDB11445 |
| BDB11299.3 | פסם | פסס | BDB11304 |

### Links of OpenScriptures not placed (29)

Rule 17: the text neither names the word nor points to it.

| Sub-entry | Word | Links to |
|---|---|---|
| BDB00317.31 | חיאל | BDB03007 |
| BDB00435.9 | יתנ | BDB04281 |
| BDB00590.11 | אמנמ | H0552 |
| BDB01971.1 | יגנ | BDB03781 |
| BDB02292.6 | הדדעזר | H1909 |
| BDB02399.0 | הלזה | BDB02398 |
| BDB02581.3 | זעונ | BDB02682 |
| BDB03962.7 | ימנ | H3226 |
| BDB04999.13 | בצר | H1219 |
| BDB05185.7 | חלה | BDB03072 |
| BDB05185.8 | חול | H2342B |
| BDB05270.13 | מכרה | BDB04402 |
| BDB05298.8 | כרה | H3738B |
| BDB05399.15 | נור | BDB06006 |
| BDB05415.5 | מנ | H4481 |
| BDB05444.2 | נסה | H5254 |
| BDB05516.20 | נפצ | H5310A |
| BDB05549.1 | מוצא | BDB04078 |
| BDB05735.6 | שכר | BDB09950 |
| BDB05923.4 | הי | H1958 |
| BDB06122.6 | כונ | BDB04438 |
| BDB08881.2 | רבצ | H7258 |
| BDB08897.2 | עינר | H5875 |
| BDB08897.2 | עינ | H5875 |
| BDB09828.1 | שחח | BDB09836 |
| BDB10492.11 | תיריא | BDB04130 |
| BDB10640.33 | שור | BDB09815 |
| BDB10750.2 | אפרסתכיא | H0671B |
| BDB10750.5 | צבע | BDB11324 |

### Glosses of OpenScriptures not found in Aquifer's text (631)

Rule 11: not tagged. Mostly a gloss the two digitizations word or spell differently, one printed in another script in Aquifer, or one inside a part already tagged.

| Sub-entry | Gloss |
|---|---|
| BDB00003.1 | while in its freshness |
| BDB00008.5 | ’Abaddôn |
| BDB00018.1 | honor |
| BDB00048.0 | Oh! |
| BDB00071.0 | precious stone |
| BDB00071.0 | stone containing metal |
| BDB00071.1 | midwife’s stool |
| BDB00145.8 | my lord has risen |
| BDB00156.1 | mantle |
| BDB00177.0 | where? |
| BDB00178.2 | pitch one’s tent |
| BDB00178.3 | Ohŏla |
| BDB00178.4 | Ohŏliab |
| BDB00178.4 | Father’s tent |
| BDB00178.6 | tent of high place |
| BDB00193.1 | firebrand |
| BDB00221.9 | terebinth of Paran |
| BDB00250.1 | manly vigor |
| BDB00261.9 | my light is Ēl |
| BDB00291.6 | Yahweh hath heard |
| BDB00300.2 | of She’ĕra |
| BDB00317.1 | one … another |
| BDB00317.2 | father’s brother |
| BDB00317.12 | child’s brother |
| BDB00352.0 | take possession |
| BDB00352.0 | grasp |
| BDB00352.0 | take hold of |
| BDB00352.1 | he has grasped |
| BDB00399.5 | How? |
| BDB00399.6 | whence? |
| BDB00408.0 | alas! |
| BDB00450.0 | cause to devoure |
| BDB00450.2 | consuming |
| BDB00462.1 | husbandman |
| BDB00473.1 | unto י׳ are mine eyes |
| BDB00480.0 | fear & object of fear |
| BDB00480.3 | the (true) God |
| BDB00480.21 | God of fine gold |
| BDB00548.0 | alas! |
| BDB00548.0 | woe! |
| BDB00590.0 | carried by nurse |
| BDB00590.0 | made firm |
| BDB00590.0 | stand firm |
| BDB00590.12 | continuance |
| BDB00611.7 | has been mighty |
| BDB00620.2 | utternace |
| BDB00620.18 | now! |
| BDB00675.0 | be inclined to, friendly, social |
| BDB00678.1 | each woman from her neighbor |
| BDB00704.0 | be bound |
| BDB00830.1 | traveller |
| BDB00830.2 | traveller |
| BDB00844.0 | the Aramæans |
| BDB00844.2 | in Aramaic |
| BDB00911.3 | committing a trespass of offence |
| BDB00975.0 | falthough, in spite of |
| BDB00999.0 | they had made thmselves odious |
| BDB01020.1 | in a state of separation |
| BDB01054.3 | in-coming |
| BDB01116.0 | man’s choice |
| BDB01116.0 | man’s choice |
| BDB01116.0 | man’s choice |
| BDB01116.0 | for this hast thou chosen rather than affliction |
| BDB01116.4 | young men’s village |
| BDB01128.5 | security. |
| BDB01146.0 | distinguish |
| BDB01146.2 | space between two armies |
| BDB01159.22 | place of lamb |
| BDB01159.24 | place of lioness |
| BDB01220.14 | abal-idinna |
| BDB01220.14 | he has given a son |
| BDB01310.11 | like the structure of a city |
| BDB01382.0 | strip. strip off |
| BDB01434.0 | to make yourself fat |
| BDB01447.1 | treaty |
| BDB01456.0 | hasten |
| BDB01456.0 | come quickly |
| BDB01456.0 | pass through |
| BDB01456.0 | cause to flee |
| BDB01468.0 | and he made his camel kneel |
| BDB01483.1 | lightning flashes |
| BDB01504.0 | spiced (oil) |
| BDB01510.1 | male organ of generation |
| BDB01544.7 | majesty of Ēl |
| BDB01615.10 | man of Ēl |
| BDB01626.0 | be thick, massive |
| BDB01632.0 | gather troops |
| BDB01632.10 | Ēl is my fortune |
| BDB01651.13 | tower of God |
| BDB01676.0 | wall off |
| BDB01696.4 | Gog of the land of Magog, prince of Rosh, Meshek, and Tubal |
| BDB01711.5 | Tid‛al king of Goim |
| BDB01725.4 | -place |
| BDB01734.0 | stir up strife |
| BDB01734.0 | quarrel |
| BDB01745.1 | cutting |
| BDB01764.0 | exterminate |
| BDB01789.0 | go around |
| BDB01796.0 | ware |
| BDB01802.2 | Gilboa‛ |
| BDB01808.0 | lay bar |
| BDB01819.0 | roll oneself over and over |
| BDB01855.1 | recompense |
| BDB01855.3 | recompense |
| BDB01872.0 | syeal away |
| BDB01888.2 | and doth not curse |
| BDB01888.2 | to reject as loathsome |
| BDB01914.0 | scrape one’s self |
| BDB01949.0 | bray, pound, grind coarse |
| BDB01952.0 | cast out |
| BDB01975.0 | Dā̌leth |
| BDB02029.0 | behold |
| BDB02034.1 | teat |
| BDB02098.0 | hasten one’s self |
| BDB02161.1 | rest |
| BDB02163.0 | ‘composed and quieted my soul’ |
| BDB02190.1 | against thy mother’s son thou dost allege a fault |
| BDB02197.0 | thresh |
| BDB02197.0 | be fine |
| BDB02197.0 | crush |
| BDB02197.0 | be fine |
| BDB02197.0 | make dust of |
| BDB02197.0 | pulverize |
| BDB02207.0 | become accltstomed, trained |
| BDB02248.0 | Aha! |
| BDB02304.1 | crash, roar, resonance |
| BDB02304.1 | be gentle, quiet |
| BDB02304.2 | majesty |
| BDB02311.12 | appointeth |
| BDB02382.0 | became the property of |
| BDB02391.0 | ye cause me to wonder |
| BDB02391.0 | ye deal hardly with me |
| BDB02409.0 | make one’s boast |
| BDB02409.0 | make one’s boast |
| BDB02409.0 | make a fool of |
| BDB02419.0 | strike down |
| BDB02419.2 | a workman’s hammer |
| BDB02435.2 | be turbulent |
| BDB02444.0 | lo! |
| BDB02444.1 | lo! |
| BDB02444.1 | behold! |
| BDB02454.0 | turn over to |
| BDB02454.0 | turn this way & that |
| BDB02454.1 | Oh, your perversity! |
| BDB02514.0 | drive away and despise, drive |
| BDB02518.1 | as moving to and fro |
| BDB02530.0 | slaughter for divine judgment |
| BDB02541.0 | be clear, bright, transparent |
| BDB02563.0 | move, rise, come forth |
| BDB02597.1 | presumptious |
| BDB02617.0 | be bright |
| BDB02675.0 | fornication was not done |
| BDB02680.1 | Zanu‛a |
| BDB02735.1 | offspring |
| BDB02774.8 | rope |
| BDB02889.0 | cause to be in anguish |
| BDB02902.0 | be firm |
| BDB02917.2 | carry in bosom |
| BDB02946.8 | Ēl sees |
| BDB02946.9 | vision of Ēl |
| BDB02946.11 | Ēl sees |
| BDB02965.1 | bolt |
| BDB02965.1 | lightning-flash |
| BDB02967.8 | strengtheneth |
| BDB02983.0 | make a sin offering |
| BDB02983.0 | purify from sin |
| BDB02983.0 | purify from uncleanness |
| BDB02983.0 | purify oneself from uncleanness |
| BDB03065.0 | make sick |
| BDB03080.1 | unfortunate |
| BDB03080.1 | hapless |
| BDB03112.0 | will brace up, invigorate, thy bones |
| BDB03112.2 | viqour |
| BDB03152.1 | husband’s father |
| BDB03152.2 | husband’s mother |
| BDB03195.0 | let its waters roar and foam |
| BDB03251.11 | Ēl is gracious |
| BDB03272.0 | be polluted |
| BDB03272.0 | pollute |
| BDB03272.0 | make profane |
| BDB03272.0 | godless |
| BDB03360.3 | of the palms |
| BDB03368.0 | be present, settle or dwell |
| BDB03390.0 | thou gavest thee a graving |
| BDB03393.0 | commander’s staff |
| BDB03393.1 | prescribed-portion |
| BDB03439.0 | peel of bark, strip off leaves |
| BDB03476.2 | remain in harvest time |
| BDB03496.0 | be hot |
| BDB03496.0 | be burned |
| BDB03496.0 | burn |
| BDB03496.0 | be scorched |
| BDB03496.0 | burn |
| BDB03502.0 | bore, pierce |
| BDB03536.0 | inpute |
| BDB03536.0 | esteem |
| BDB03536.0 | regard |
| BDB03536.0 | invent |
| BDB03536.0 | be accounted |
| BDB03536.0 | thought |
| BDB03536.0 | esteemed |
| BDB03568.0 | collect, gather |
| BDB03568.2 | gathers in |
| BDB03587.0 | affix one’s seal |
| BDB03591.2 | daughter’s husband |
| BDB03600.0 | shatter |
| BDB03640.6 | is my good |
| BDB03699.1 | judgment |
| BDB03757.1 | husband’s brother |
| BDB03757.3 | do duty of |
| BDB03819.0 | recognize |
| BDB03819.0 | not expect |
| BDB03819.1 | shrewd on |
| BDB03852.0 | break,split |
| BDB03986.5 | furnished with foundations |
| BDB04000.1 | faultfinder |
| BDB04078.3 | place of going out to |
| BDB04078.4 | source |
| BDB04124.0 | be caught by bait |
| BDB04124.3 | a snare |
| BDB04130.5 | appoint terror |
| BDB04154.0 | be stupified |
| BDB04177.5 | lividness |
| BDB04201.0 | have one’s abode |
| BDB04201.8 | time of dwelling |
| BDB04232.0 | be sleep |
| BDB04238.3 | independent |
| BDB04238.5 | opulence |
| BDB04286.0 | presevre alive |
| BDB04316.0 | bands, clusters, constellations |
| BDB04318.0 | be heavy |
| BDB04318.0 | be made heavy |
| BDB04318.0 | be honoured |
| BDB04318.0 | enjoy honour |
| BDB04318.0 | get oneself glory |
| BDB04318.0 | make heavy |
| BDB04318.0 | insensible |
| BDB04318.0 | make honourable |
| BDB04318.0 | glorify |
| BDB04318.0 | be made honourable |
| BDB04318.0 | honoured |
| BDB04318.0 | make heavy |
| BDB04318.0 | make heavy |
| BDB04318.0 | dull |
| BDB04318.0 | unresponsive |
| BDB04318.0 | cause to be honoured |
| BDB04318.0 | make oneself heavy |
| BDB04318.0 | dense |
| BDB04318.0 | numerous |
| BDB04318.0 | honour oneself |
| BDB04318.5 | abundance |
| BDB04318.5 | splendor |
| BDB04334.0 | highway of fuller’s |
| BDB04334.0 | treader’s |
| BDB04334.0 | washer’s |
| BDB04335.4 | Kĕbār |
| BDB04363.2 | lessening |
| BDB04367.2 | act as priest |
| BDB04396.0 | blacksmith's fire-place, hornets' |
| BDB04396.5 | platform |
| BDB04427.0 | be effaced |
| BDB04485.1 | every |
| BDB04528.0 | given thee a title |
| BDB04592.0 | thou didst long sorely for thy father’s house |
| BDB04610.0 | toward the high God? |
| BDB04613.2 | the iniquity of the house of Eli shall not be covered by peace-offering or minchah |
| BDB04629.0 | cave, sepulchre |
| BDB04632.6 | pasture |
| BDB04689.2 | a stumbling |
| BDB04700.0 | an advantage for giving success in wisdom |
| BDB04704.1 | enrolment |
| BDB04704.3 | hand-writing |
| BDB04730.0 | toward |
| BDB04760.1 | the inner man |
| BDB04760.1 | seat of appetites |
| BDB04760.2 | seat of emotions and passions |
| BDB04760.6 | pancake |
| BDB04760.7 | make cakes |
| BDB04799.0 | be thirsty |
| BDB04810.0 | a flaming fire |
| BDB04817.0 | If only …! |
| BDB04817.0 | O that! |
| BDB04817.0 | would that! |
| BDB04829.0 | not depart from thine eyes |
| BDB04829.0 | let them not practice |
| BDB04893.0 | scorn |
| BDB04937.0 | grasp with a twisting motion |
| BDB04940.0 | take in hand |
| BDB04962.1 | tongue |
| BDB04962.1 | tongue |
| BDB05065.0 | what? |
| BDB05065.0 | how? |
| BDB05065.0 | what? |
| BDB05092.0 | mely |
| BDB05125.7 | razor |
| BDB05140.0 | despatch |
| BDB05185.20 | the Mĕḥolathite |
| BDB05218.0 | be in front of, meet |
| BDB05245.0 | who? |
| BDB05245.0 | whose |
| BDB05245.1 | Who is like God? |
| BDB05396.0 | against |
| BDB05396.0 | towards |
| BDB05396.0 | from … even to |
| BDB05399.4 | Mᵉnî |
| BDB05415.1 | offering are |
| BDB05444.0 | be liquified |
| BDB05478.8 | internal organs |
| BDB05478.8 | inward parts |
| BDB05478.8 | intestines |
| BDB05478.8 | belly |
| BDB05478.11 | Mᵉ‛unim |
| BDB05478.11 | Mᵉ‛unites |
| BDB05753.2 | speak in parables |
| BDB05753.2 | sentences of poetry |
| BDB05753.2 | use a proverb |
| BDB05778.8 | the Mishra‛ites |
| BDB05815.0 | we |
| BDB05840.5 | Nebo, protect the boundary! |
| BDB05886.0 | be stricken |
| BDB05891.0 | split |
| BDB05892.0 | taskmaster |
| BDB05892.0 | tyrannize over each other |
| BDB05893.0 | come near |
| BDB05896.0 | offer free-will-offerings |
| BDB05896.2 | freewill offering |
| BDB05928.0 | and cuase to rest there |
| BDB05928.0 | lead to a watering-place |
| BDB05928.0 | bring to a station |
| BDB05941.0 | refrain |
| BDB05943.0 | makes to flourish |
| BDB05948.0 | shudder |
| BDB05957.1 | abode |
| BDB05957.1 | abode of shepherds |
| BDB05963.5 | tranquilizing |
| BDB06021.0 | and ye shale keep the sons of Isr. sacredly separate from their uncleanness |
| BDB06021.3 | be a Nazarite |
| BDB06021.3 | live as a Nazarite |
| BDB06032.3 | palm |
| BDB06038.0 | console oneself |
| BDB06062.0 | practice divination |
| BDB06076.6 | perverted justice |
| BDB06136.0 | Be acquianted with |
| BDB06192.0 | how lovely art thou! |
| BDB06192.0 | to them ... shall be delight |
| BDB06192.12 | dainties |
| BDB06250.2 | take breath |
| BDB06250.2 | refresh oneself |
| BDB06272.0 | engage in struggle |
| BDB06277.1 | everlasting |
| BDB06282.0 | be torn out |
| BDB06282.0 | strip off |
| BDB06293.0 | Keep close |
| BDB06312.3 | freedom from guilt |
| BDB06322.0 | after my skin, which they have struck off |
| BDB06350.0 | one’s hand has reached |
| BDB06383.0 | be equiped with |
| BDB06420.1 | sᵉ’āh |
| BDB06425.4 | Sᵉbā’im |
| BDB06474.0 | be turned |
| BDB06477.0 | thy body a heap of wheat fenced about with lilies |
| BDB06513.1 | offscouring |
| BDB06517.0 | my heart palpitates |
| BDB06517.7 | Sîwān |
| BDB06607.3 | sons of hated |
| BDB06607.9 | Sin-aḩê-irba |
| BDB06643.1 | outpouring |
| BDB06658.2 | threshhold |
| BDB06679.0 | be put to death by stoning |
| BDB06712.0 | with Levitical service |
| BDB06745.0 | pass along |
| BDB06745.0 | cause to pass over |
| BDB06745.0 | bring over |
| BDB06745.0 | he made to pass across |
| BDB06745.8 | ‛Abarim |
| BDB06745.14 | passing |
| BDB06765.2 | lustfulness |
| BDB06770.4 | third Eglath |
| BDB06842.1 | cloud-mass |
| BDB06851.5 | wanr |
| BDB06860.4 | ruin-heap |
| BDB06865.2 | commit iniquity |
| BDB06895.1 | fowls |
| BDB06972.8 | Ēl hath helped |
| BDB07043.0 | be faint |
| BDB07084.11 | Scorpion-pass |
| BDB07084.12 | upward |
| BDB07084.17 | because that |
| BDB07141.0 | he shall not rejoice |
| BDB07151.5 | foothold |
| BDB07161.1 | labor |
| BDB07161.3 | laborer |
| BDB07170.0 | aid |
| BDB07170.0 | In possession of |
| BDB07170.12 | my kinsman is Shadday |
| BDB07183.0 | how is the gold dimmed! |
| BDB07217.1 | dantiness |
| BDB07223.0 | be answered |
| BDB07223.2 | experience |
| BDB07223.2 | occasion |
| BDB07237.0 | mishandle |
| BDB07237.0 | afflict |
| BDB07237.0 | humble |
| BDB07237.0 | afflict |
| BDB07237.0 | humble |
| BDB07237.0 | weaken |
| BDB07237.0 | be afflicted |
| BDB07237.0 | be humbled |
| BDB07237.0 | afflict |
| BDB07237.0 | humble oneself |
| BDB07237.0 | be afflicted |
| BDB07237.0 | humble oneself |
| BDB07259.0 | practise soothsaying |
| BDB07385.0 | take on pledge |
| BDB07399.1 | set |
| BDB07399.1 | between two evenings |
| BDB07399.3 | set |
| BDB07418.4 | lamps of the rows |
| BDB07424.2 | be counted as uncircumcised |
| BDB07449.2 | terror-stricken |
| BDB07453.1 | ‛Arḳa |
| BDB07481.3 | tale the tenth of |
| BDB07510.0 | be smooth |
| BDB07513.4 | ‛Aštōreth |
| BDB07513.4 | ‛Aštart |
| BDB07513.4 | ‛Aštéreth |
| BDB07539.0 | supplicate |
| BDB07564.0 | encounter |
| BDB07564.0 | entreat |
| BDB07607.0 | judgment |
| BDB07646.0 | they separated with the lip |
| BDB07665.2 | trickle |
| BDB07688.2 | a certain one |
| BDB07688.2 | one defined |
| BDB07688.2 | a particular one |
| BDB07688.2 | one not mentioned |
| BDB07711.5 | calling for judgment |
| BDB07738.2 | toward the |
| BDB07774.2 | recompense |
| BDB07780.0 | to impel him |
| BDB07780.0 | be disturbed |
| BDB07783.1 | open wide |
| BDB07788.1 | stripe |
| BDB07813.1 | knob- |
| BDB07813.1 | gourd- |
| BDB07829.0 | shew fruitfulness |
| BDB07842.2 | offspring |
| BDB07876.0 | burst out |
| BDB07876.0 | break out |
| BDB07887.0 | be frustrated |
| BDB07888.0 | cracked through in the earth |
| BDB07888.0 | thou didst divide |
| BDB07893.1 | thing spread |
| BDB07899.1 | fæcal matter |
| BDB07902.4 | fœces |
| BDB07941.0 | be opened |
| BDB07941.0 | be opened |
| BDB07941.0 | loosen thee the fetters of thy neck |
| BDB07953.0 | stones engraved with the engravings of a signet |
| BDB08034.4 | press out oil |
| BDB08048.3 | mountain-fastness |
| BDB08082.2 | blossom |
| BDB08082.2 | flower |
| BDB08082.2 | shining thing |
| BDB08101.6 | my rock is Ēl |
| BDB08120.15 | Ṣiyyôn |
| BDB08120.15 | Zion |
| BDB08201.2 | bound |
| BDB08206.0 | grow abundantly |
| BDB08206.4 | woman’s veil |
| BDB08212.4 | top |
| BDB08212.4 | wooly |
| BDB08258.1 | veil |
| BDB08263.1 | insignificance |
| BDB08263.6 | Ṣâ‛îr |
| BDB08283.0 | overlaid with gold |
| BDB08312.8 | stylus-point |
| BDB08312.24 | Tyrian |
| BDB08347.8 | be stricken with leprosy |
| BDB08372.2 | rival |
| BDB08437.3 | be honored |
| BDB08437.3 | honor as sacred |
| BDB08437.3 | keep oneself apart |
| BDB08437.3 | cause himself to be hallowed |
| BDB08437.3 | be observed as holy |
| BDB08437.3 | consecrate oneself |
| BDB08479.0 | fulfil |
| BDB08479.0 | build |
| BDB08500.0 | let us cause he sickening dread |
| BDB08524.10 | incense-altar |
| BDB08615.1 | acquisition |
| BDB08615.4 | possession of |
| BDB08652.0 | they drew themselves together |
| BDB08656.4 | boundary |
| BDB08656.5 | from the ends of |
| BDB08662.1 | ruled |
| BDB08679.3 | at the end |
| BDB08710.0 | cause |
| BDB08710.3 | accident |
| BDB08710.3 | chance |
| BDB08710.3 | fortune |
| BDB08730.0 | make a baldness … for |
| BDB08741.1 | rays at his side(s) he had |
| BDB08767.2 | inkhorn |
| BDB08782.0 | shew stubbornness |
| BDB08786.1 | turner's work |
| BDB08804.0 | appear |
| BDB08804.0 | be seen |
| BDB08804.0 | be visible |
| BDB08804.0 | his bones are not detected |
| BDB08804.0 | look at each other |
| BDB08804.0 | shew |
| BDB08804.0 | cause to experience |
| BDB08804.2 | seeing |
| BDB08804.3 | seer |
| BDB08804.4 | vision |
| BDB08829.0 | take sum of |
| BDB08892.4 | cheat |
| BDB08909.0 | backbite |
| BDB08910.0 | make a twinkilng |
| BDB08931.0 | upon the neck |
| BDB08933.1 | defiant |
| BDB08933.4 | behavior |
| BDB08949.0 | drink one's fill |
| BDB08962.0 | be lift up |
| BDB08962.0 | rear |
| BDB08962.0 | take up |
| BDB08962.0 | set up |
| BDB08962.0 | erect |
| BDB08962.0 | set on high |
| BDB08962.0 | lift up |
| BDB08962.0 | lift up |
| BDB08962.0 | remove |
| BDB08962.0 | lift off and present |
| BDB08962.0 | contribute |
| BDB08962.0 | offer |
| BDB08962.0 | be taken off |
| BDB08962.0 | be abolished |
| BDB08962.0 | and he shall exalt and magnify himself above |
| BDB08962.14 | uprising |
| BDB09046.0 | be gone for |
| BDB09059.0 | thou wilt dash in pieces |
| BDB09086.7 | riding seat |
| BDB09096.2 | tender |
| BDB09096.2 | delicate |
| BDB09096.2 | soft |
| BDB09100.3 | informer |
| BDB09105.1 | know |
| BDB09113.3 | deceit |
| BDB09113.3 | treachery |
| BDB09179.6 | woman |
| BDB09202.2 | cause to thunder |
| BDB09285.2 | prefume |
| BDB09294.0 | I was skillfully wrought |
| BDB09297.0 | with gold overlayeth it |
| BDB09356.0 | be high |
| BDB09364.1 | land |
| BDB09383.0 | fix |
| BDB09383.0 | I will make him for a sign |
| BDB09383.0 | there was set before him |
| BDB09486.12 | Sē‛ir |
| BDB09576.0 | towards |
| BDB09578.1 | drawing-place |
| BDB09591.0 | seek |
| BDB09591.0 | desire |
| BDB09591.8 | Shᵉ’ōl |
| BDB09591.8 | place of inquiry |
| BDB09605.0 | trample on |
| BDB09610.6 | Shᵉbâ |
| BDB09636.3 | Shᵉbāṭ |
| BDB09653.7 | cause take an oath |
| BDB09692.0 | go astray |
| BDB09696.1 | go astray |
| BDB09698.0 | where hast thou not been ravished? |
| BDB09707.0 | slay |
| BDB09707.0 | we are utterly ruined |
| BDB09707.0 | assault not his dwelling-place |
| BDB09707.0 | violently destroy |
| BDB09707.0 | be devastated |
| BDB09739.0 | relinguish |
| BDB09914.0 | take one's stand |
| BDB09940.2 | neighbor |
| BDB09945.0 | become drunken |
| BDB09945.0 | make drunken |
| BDB09945.0 | wilt thou make thyself drunken |
| BDB09945.1 | intoxicating drink |
| BDB10001.3 | live at peace |
| BDB10001.10 | bribe |
| BDB10032.2 | divide into three parts |
| BDB10070.0 | thou shalt cause |
| BDB10128.0 | be on one's guard |
| BDB10128.17 | gaol |
| BDB10214.0 | blind yourselves and be blind! |
| BDB10214.0 | and its eyes besmear! |
| BDB10223.0 | reckon |
| BDB10236.2 | dung |
| BDB10246.0 | my opponent-at-law |
| BDB10246.5 | hath judged |
| BDB10300.2 | watering-trough |
| BDB10307.4 | levelling instrument |
| BDB10313.0 | it sank down |
| BDB10317.2 | casing |
| BDB10389.1 | drinking-bout |
| BDB10473.0 | they made a reconnaissance at Bethel |
| BDB10541.7 | fatal thing |
| BDB10561.1 | fulness |
| BDB10623.1 | tambourine |
| BDB10626.0 | they sewed together |
| BDB10635.0 | clap |
| BDB10635.0 | a horn shall be blown |
| BDB10635.0 | who is there that will strike himself |
| BDB10635.0 | into my hand? |
| BDB10680.0 | they shall perish |
| BDB10680.0 | destroy |
| BDB10720.0 | lo! |
| BDB10868.1 | dwelling-place |
| BDB10902.0 | lo! |
| BDB10902.0 | behold! |
| BDB10959.2 | sight |
| BDB10959.2 | visibility |
| BDB11006.0 | judgment |
| BDB11053.3 | kōr |
| BDB11131.0 | who? |
| BDB11132.0 | more then |
| BDB11178.1 | tranquilizing |
| BDB11194.5 | Nᵉthinîn |
| BDB11206.2 | prefect |
| BDB11230.0 | pass away |
| BDB11268.1 | she |
| BDB11308.0 | half-mina |
| BDB11522.6 | doorkeeper |

### Bold text that isn't a label (5)

Rule 9: left as bold text (`[bold_label]` kind `text`).

| Sub-entry | Text | What it is |
|---|---|---|
| BDB02646.0 | ad. | the start of ad fin., the rest of which isn't bold |
| BDB06076.0 | Be GFM | scholars' sigla (Be, GFM: Bertheau, G. F. Moore) |
| BDB07287.1 | tw<m;Arp'[} | garbled Hebrew (עֲפַר מָוֶת, Ps 22:16, in a Latin-letter font, reversed) |
| BDB08510.3 | Ez | the book abbreviation of the reference that follows (Ez 16:47) |
| BDB08870.1 | H. | van der Hooght's edition, in a note on the text |
<!-- /quirks -->
