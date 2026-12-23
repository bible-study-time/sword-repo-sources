"""Writes one branch of the public SWORD repository into its local clone:

    python3 -m swordtools.publish stable|beta <clone>

The clone must have that branch checked out, with nothing uncommitted. The
modules are those publish.toml names for the branch, taken as built from
repo/zip/ (a draft from .cache/draft/). Writes mods.d.tar.gz, zip/ and
README.md, removing a zip no longer listed; committing, tagging
(<Module>-<version>, on stable) and pushing are left to the caller.
"""

import subprocess
import sys
import tomllib
import zipfile
from pathlib import Path

from swordtools.repo import mods_d_tar_gz

ROOT = Path(__file__).resolve().parent.parent

README = """# Bible Study Time: SWORD repository

Modules made for the Bible Study Time app, in the SWORD format.

- Branch `stable`: finished modules.
- Branch `beta`: modules still being tested, and everything in `stable`.

`mods.d.tar.gz` lists the modules; `zip/<Module>.zip` holds each one.

| Module | Name | Version | Licence | Size |
|---|---|---|---|---|
{rows}

Each module has its own licence and credits its sources: see the
`DistributionLicense`, `About` and `TextSource` lines of its `.conf` file, and
the licence files in the font packs.
"""


def module_file(name):
    for folder in (ROOT / "repo" / "zip", ROOT / ".cache" / "draft"):
        if (folder / f"{name}.zip").exists():
            return folder / f"{name}.zip"
    raise SystemExit(f"{name}: not built")


def branch_files(names, find=module_file):
    """{path in the repository: bytes} for the modules."""
    files, confs, rows = {}, {}, []
    for name in names:
        source = find(name)
        with zipfile.ZipFile(source) as z:
            conf_name, = [n for n in z.namelist() if n.startswith("mods.d/")]
            conf = z.read(conf_name)
        fields = dict(line.split("=", 1) for line in reversed(conf.decode("utf-8").splitlines()) if "=" in line)
        confs[conf_name.removeprefix("mods.d/")] = conf
        files[f"zip/{name}.zip"] = source.read_bytes()
        size = len(files[f"zip/{name}.zip"]) / 1e6
        rows.append(f"| {name} | {fields['Description']} | {fields['Version']} | {fields['DistributionLicense']} | {'under 0.1' if size < 0.05 else f'{size:.1f}'} MB |")
    files["mods.d.tar.gz"] = mods_d_tar_gz(confs)
    files["README.md"] = README.format(rows="\n".join(rows)).encode("utf-8")
    return files


def main(argv):
    if len(argv) != 2 or argv[0] not in ("stable", "beta"):
        raise SystemExit(__doc__)
    branch, clone = argv[0], Path(argv[1])
    git = lambda *args: subprocess.run(["git", "-C", str(clone), *args], check=True, capture_output=True, text=True).stdout.strip()
    if git("branch", "--show-current") != branch:
        raise SystemExit(f"{clone} doesn't have {branch} checked out")
    if git("status", "--porcelain"):
        raise SystemExit(f"{clone} has uncommitted changes")
    names = tomllib.loads((ROOT / "publish.toml").read_text(encoding="utf-8"))[branch]
    files = branch_files(names)
    (clone / "zip").mkdir(exist_ok=True)
    for old in (clone / "zip").glob("*.zip"):
        if f"zip/{old.name}" not in files:
            old.unlink()
    for path, data in files.items():
        (clone / path).write_bytes(data)
    print(f"{branch}: {', '.join(names)}")


if __name__ == "__main__":
    main(sys.argv[1:])
