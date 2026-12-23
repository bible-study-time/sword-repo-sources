"""Every published Strong's lexicon, read by JSword (the library of
AndBible and other Java front ends): Strong's numbers found however they
are spelled, extra keys followed to their entry, and every Bible reference
a verse of the module's declared Versification. Runs against each JSword
build named in JSWORD_CLASSPATHS (Java classpaths separated by ";", e.g.
CrossWire's and AndBible's); skipped when it is unset or Java is missing.
Each build reads the modules in JSWORD_JOBS processes side by side (2 when
unset; each may take 400 MB)."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from swordtools.build import committed_files, is_extension, MODULES, load_config
from swordtools.versification import LENINGRAD, in_leningrad
from swordtools.zld import read_zld, resolve_links

ROOT = Path(__file__).resolve().parent.parent
JOBS = int(os.environ.get("JSWORD_JOBS", "2"))
CLASSPATHS = [c for c in os.environ.get("JSWORD_CLASSPATHS", "").split(";") if c]


def modules():
    for d in sorted(p.parent for p in MODULES.glob("*/module.toml")):
        config = load_config(d)
        # a pack has no entries to read; a draft's text isn't committed
        if not is_extension(config) and not config["module"].get("draft"):
            yield d, config["module"], config["conf"]


def fits_leningrad(ref):
    """Whether the Hebrew Bible has a reference's every verse. BDB cites the
    New Testament, and verses that don't exist (MODULE.md lists them,
    tests/test_bdb.py holds the list complete): JSword is to agree on which."""
    ends = [end.split(".") for end in ref.split("-")]
    return all(e[0] in LENINGRAD and (len(e) < 3 or in_leningrad(e[0], int(e[1]), int(e[2]))) for e in ends)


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
            if m.get("in_repo", True):
                with zipfile.ZipFile(ROOT / "repo" / "zip" / f"{m['name']}.zip") as z:
                    files = {n: z.read(n) for n in z.namelist()}
            else:
                files = committed_files(d)
            for name, data in files.items():
                (sword / name).parent.mkdir(parents=True, exist_ok=True)
                (sword / name).write_bytes(data)
            stored = dict(read_zld({ext: files[f"{m['data_path']}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}))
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
                    cls.expected[("verse", m["name"], ref)] = "ok" if m["name"] != "BDB" or fits_leningrad(ref) else "bad"
        # every JOBS-th command to each process, so they end together
        cls.parts = []
        for i in range(JOBS):
            cls.parts.append(tmp / f"commands{i}.tsv")
            cls.parts[i].write_text("".join("\t".join(c) + "\n" for c in commands[i::JOBS]), "utf-8")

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

                def read(i):
                    (tmp / f"home{i}").mkdir(exist_ok=True)
                    return subprocess.run(["java", "-Xmx400m", "-Xss512k", f"-Duser.home={tmp / f'home{i}'}",
                                           "-cp", f"{out}:{cp}", "JSwordCheck", tmp / "sword", self.parts[i]],
                                          check=True, capture_output=True, timeout=1200).stdout.decode("utf-8")
                with ThreadPoolExecutor(JOBS) as pool:
                    got = {tuple(line.split("\t")[:3]): line.split("\t", 3)[3]
                           for text in pool.map(read, range(JOBS)) for line in text.splitlines()}
                wrong = [(c, got.get(c, "")[:80]) for c, want in self.expected.items() if got.get(c) != want]
                self.assertEqual(wrong[:10], [], f"{len(wrong)} of {len(self.expected)} wrong")
