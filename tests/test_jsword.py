"""Every published Strong's lexicon, read by JSword (the library of
AndBible and other Java front ends): Strong's numbers found however they
are spelled, extra keys followed to their entry, and every Bible reference
a verse of the module's declared Versification. Runs against each JSword
build named in JSWORD_CLASSPATHS (Java classpaths separated by ";", e.g.
CrossWire's and AndBible's); skipped when it is unset or Java is missing."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

from swordtools.build import is_extension, MODULES, load_config
from swordtools.zld import read_zld, resolve_links

ROOT = Path(__file__).resolve().parent.parent
CLASSPATHS = [c for c in os.environ.get("JSWORD_CLASSPATHS", "").split(";") if c]


def modules():
    for d in sorted(p.parent for p in MODULES.glob("*/module.toml")):
        config = load_config(d)
        if not is_extension(config):  # a pack has no entries to read
            yield d, config["module"], config["conf"]


@unittest.skipUnless(CLASSPATHS and shutil.which("java") and shutil.which("javac"),
                     "JSWORD_CLASSPATHS isn't set, or Java isn't installed")
class JSwordTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        tmp = Path(cls.tmp.name)
        sword = tmp / "sword"
        commands, cls.expected = [], {}
        for d, m, conf in modules():
            with zipfile.ZipFile(ROOT / "repo" / "zip" / f"{m['name']}.zip") as z:
                z.extractall(sword)
                stored = dict(read_zld({ext: z.read(f"{m['data_path']}.{ext}") for ext in ("idx", "dat", "zdx", "zdt")}))
            entries = resolve_links(stored)
            if {"GreekDef", "HebrewDef"} & set(conf.get("Feature", [])):
                # every 25th Strong's number, as a front end asks for it
                # (G25) and padded (G0025, 00025), and every extra key
                for k in sorted(k for k in stored if re.fullmatch(r"[GH]\d{4}", k))[::25]:
                    for ask in (k[0] + str(int(k[1:])), k, "0" + k[1:]):
                        commands.append(("lookup", m["name"], ask))
                        cls.expected[("lookup", m["name"], ask)] = entries[k]
                for k in sorted(k for k, t in stored.items() if t.startswith("@LINK ") and not re.fullmatch(r"[GH]\d{4}", k))[::25]:
                    commands.append(("lookup", m["name"], k))
                    cls.expected[("lookup", m["name"], k)] = entries[k]
            if "Versification" in conf:
                tei = (d / m["tei"]).read_text("utf-8")
                for ref in sorted(set(re.findall(r'osisRef="([^"]+)"', tei))):
                    commands.append(("verse", m["name"], ref))
                    cls.expected[("verse", m["name"], ref)] = "ok"
        (tmp / "commands.tsv").write_text("".join("\t".join(c) + "\n" for c in commands), "utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_jsword_reads_every_strongs_lexicon(self):
        tmp = Path(self.tmp.name)
        for n, cp in enumerate(CLASSPATHS):
            with self.subTest(classpath=cp):
                out = tmp / f"classes{n}"
                subprocess.run(["javac", "-nowarn", "-cp", cp, "-d", out, ROOT / "tests" / "jsword" / "JSwordCheck.java"],
                               check=True, capture_output=True, timeout=600)
                run = subprocess.run(["java", "-Xmx400m", "-Xss512k", "-Duser.home=" + str(tmp), "-cp", f"{out}:{cp}",
                                      "JSwordCheck", tmp / "sword", tmp / "commands.tsv"],
                                     check=True, capture_output=True, timeout=1200)
                got = {tuple(line.split("\t")[:3]): line.split("\t", 3)[3]
                       for line in run.stdout.decode("utf-8").splitlines()}
                wrong = [(c, got.get(c, "")[:80]) for c, want in self.expected.items() if got.get(c) != want]
                self.assertEqual(wrong[:10], [], f"{len(wrong)} of {len(self.expected)} wrong")
