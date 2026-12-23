# Dodson Greek-English Lexicon: corrections and source quirks

What was found in the sources of this module, and what the build does about it.
The module itself is described in [MODULE.md](MODULE.md).

## Source quirks

- `dodson.xml` has two entries for 0030 (ἀγγεῖον, ου, τό and ἄγγος, -εος,
  τό) and 0518 (ἀγγέλλω and ἀπαγγέλλω); ἀγγεῖον and ἀπαγγέλλω, CrossWire's
  headwords, are used.
- Headwords that differ from CrossWire's (the xml's are used): 0005 Ἀββά
  (CrossWire Ἀββᾶ), 0008 Ἀβιαθάρ, ὁ (Ἀβιάθαρ, ὁ), 0013 Ἅγαβος, ου, ὁ
  (Ἀγαβος, ου, ὁ), 0028 Ἁγάρ, ἡ (Ἅγαρ, ἡ).
- G-K numbers `dodson.csv` gives to several Strong's numbers; the key
  leads to the dictionary word:

  | G-K | Leads to | Also listed under |
  |---|---|---|
  | 0165 | 0159 αἴτιος | 0158 αἴτιον |
  | 0515 | 0483 ἀντιλέγω | 0471 ἀντεῖπον |
  | 0584 | 0550 ἀπεῖπον | 0561 ἀπέναντι |
  | 0600 | 0568 ἀπέχω | 0567 ἀπέχομαι |
  | 0721 | 0681 ἅπτω | 0680 ἅπτομαι |
  | 0806 | 0757 ἄρχω | 0756 ἄρχομαι |
  | 0898 | 0845 αὐτόπτης | 0847 αὐτοῦ |
  | 1145 | 1065 γε | 1489 εἴγε, 1490 εἰ δὲ μήγε |
  | 1254 | 1161 δέ | 1490 εἰ δὲ μήγε |
  | 1281 | 1182 δέκατος | 1181 δεκάτη |
  | 1623 | 1487 εἰ | 1489 εἴγε, 1490 εἰ δὲ μήγε |
  | 1757 | 1619 ἐκτενῶς | 1617 ἐκτενέστερον |
  | 1788 | 1646 ἐλάχιστος | 1647 ἐλαχιστότερος |
  | 2266 | 2068 ἐσθίω | 5315 φάγω |
  | 2452 | 2234 ἡδέως | 2236 ἥδιστα |
  | 2819 | 2570 καλός | 2566 κάλλιον |
  | 3306 | 3004 λέγω | 2046 ἐρεῶ |
  | 3370 | 3062 λοιπός | 3063 λοιπόν, 3064 λοιποῦ |
  | 3505 | 3187 μείζων | 3185 μεῖζον |
  | 3506 | 3189 μέλας | 3188 μέλαν |
  | 3590 | 3361 μή | 1490 εἰ δὲ μήγε |
  | 3625 | 3398 μικρός | 3397 μικρόν |
  | 4015 | 3748 ὅστις | 3755 ὅτου |
  | 4498 | 4183 πολύς | 4118 πλεῖστος, 4119 πλείων |
  | 4505 | 4190 πονηρός | 4191 πονηρότερα |
  | 4597 | 4302 προλέγω | 4277 προέπω, 4280 προερέω |
  | 4625 | 4302 προλέγω | 4277 προέπω, 4280 προερέω |
  | 4632 | 4308 προοράω | 4275 προείδω |
  | 4728 | 4387 πρότερος | 4386 πρότερον |
  | 5080 | 4705 σπουδαῖος | 4706 σπουδαιότερον |
  | 5081 | 4709 σπουδαίως | 4708 σπουδαιοτέρως |
  | 5441 | 5030 ταχέως | 5032 τάχιον, 5033 τάχιστα |
  | 5444 | 5036 ταχύς | 5035 ταχύ |
  | 5639 | 5225 ὑπάρχω | 5224 ὑπάρχοντα |
  | 5731 | 5306 ὕστερος | 5305 ὕστερον |

  Two of these are errors in `dodson.csv`: 0584 is ἀπεῖπον's number, not
  ἀπέναντι's (0561; its own is 0595), and 0898 is αὐτόπτης's, not the
  adverb αὐτοῦ's (0847), which would sort after GK0899 αὐτός. 4632 comes
  from the numbering, not an error: Strong's gives προοράω's aorist
  προεῖδον its own entry, προείδω (4275), where G-K counts it under
  προοράω. 4597 is G-K's number for προεῖπον, the aorist of προλέγω, so it
  leads to προλέγω like 4625, not to προέπω (4277), Strong's headword for
  the aorist forms.
- Not errors: CrossWire's glosses use typographic apostrophes (one’s) where
  the xml has plain ones (one's); the xml's are used.
