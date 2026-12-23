"""Every published module, opened by SWORD itself (mod2imp): it must list
the same keys with the same texts as the files the build wrote. Catches a
module that is byte-correct by our own reader but that SWORD can't open.
Skipped where SWORD's tools aren't installed (e.g. on GitHub)."""

import os
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

from swordtools.build import MODULES, committed_files, is_extension, load_config
from swordtools.zld import read_zld

REPO = Path(__file__).resolve().parent.parent / "repo"


def parse_imp(text):
    """mod2imp's output: "$$$KEY" lines, each followed by the entry text."""
    entries = {}
    for chunk in text.split("$$$")[1:]:
        key, _, body = chunk.partition("\n")
        entries[key] = body.rstrip("\n")
    return entries


@unittest.skipUnless(shutil.which("mod2imp"), "SWORD's tools aren't installed")
class SwordToolsTest(unittest.TestCase):
    def test_sword_reads_every_module(self):
        for d in sorted(p.parent for p in MODULES.glob("*/module.toml")):
            config = load_config(d)
            if is_extension(config) or config["module"].get("draft"):
                continue  # test_sword_lists_extension_packs; a draft's text isn't committed
            m = config["module"]
            with self.subTest(module=m["name"]), tempfile.TemporaryDirectory() as home:
                if m.get("in_repo", True):
                    with zipfile.ZipFile(REPO / "zip" / f"{m['name']}.zip") as z:
                        files = {n: z.read(n) for n in z.namelist()}
                else:
                    files = committed_files(d)
                for name, data in files.items():
                    (Path(home) / name).parent.mkdir(parents=True, exist_ok=True)
                    (Path(home) / name).write_bytes(data)
                files = {ext: files[f"{m['data_path']}.{ext}"] for ext in ("idx", "dat", "zdx", "zdt")}
                out = subprocess.run(["mod2imp", m["name"]], env={**os.environ, "SWORD_PATH": home},
                                     capture_output=True, text=True, check=True, timeout=600).stdout
                expected = dict(read_zld(files))
                self.assertGreater(len(expected), 0)
                self.assertEqual(parse_imp(out), expected)

    @unittest.skipUnless(shutil.which("diatheke"), "diatheke isn't installed")
    def test_sword_lists_extension_packs(self):
        """A pack has no book files: SWORD lists it as an empty general book
        and opens it without an error, so its installers accept it."""
        for d in sorted(p.parent for p in MODULES.glob("*/module.toml")):
            config = load_config(d)
            if not is_extension(config):
                continue
            m = config["module"]
            with self.subTest(module=m["name"]), tempfile.TemporaryDirectory() as home:
                with zipfile.ZipFile(REPO / "zip" / f"{m['name']}.zip") as z:
                    z.extractall(home)
                env = {**os.environ, "SWORD_PATH": home}
                listing = subprocess.run(["diatheke", "-b", "system", "-k", "modulelist"], env=env,
                                         capture_output=True, text=True, check=True, timeout=60).stdout
                self.assertIn(f"{m['name']} : {config['conf']['Description']}", listing.split("Generic Books:")[1])
                subprocess.run(["diatheke", "-b", m["name"], "-k", "/"], env=env, capture_output=True, check=True, timeout=60)
