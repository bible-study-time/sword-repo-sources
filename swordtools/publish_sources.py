"""Writes one branch of the public sources (github.com/bible-study-time/
sword-repo-sources):

    python3 -m swordtools.publish_sources stable|beta ["commit subject"]

Takes the last commit of the branch checked out, keeps only the modules
publish.toml lists for that branch (with their files and README.md's `only`
parts), rebuilds repo/ and runs the tests on the result, then commits it to
the local branch public-stable or public-beta, whose history holds nothing
else. Every other branch has unfinished modules in its history, so only these
two may be pushed there:

    git push public public-beta:beta
"""

import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*args, **kwargs):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, stdout=subprocess.PIPE, **kwargs).stdout


def leave_out(tree, branch):
    """Removes from an exported tree what the branch doesn't offer."""
    config = tomllib.loads((tree / "publish.toml").read_text(encoding="utf-8"))
    folders = {tomllib.loads(toml.read_text(encoding="utf-8"))["module"]["name"]: toml.parent for toml in (tree / "modules").glob("*/module.toml")}
    kept = config[branch]
    keep = {path for name in kept for path in config["module_files"].get(name, [])}
    out = [name for name in folders if name not in kept]
    for path in {path for name in out for path in config["module_files"].get(name, [])} - keep | set(config["private"]["files"]):
        (tree / path).unlink()
    readme = tree / "README.md"
    text = readme.read_text(encoding="utf-8")
    text = re.sub(r"<!-- only: (.*?) -->\n(.*?)<!-- /only -->\n\n?", lambda m: m[2] + "\n" if set(m[1].split()) & set(kept) else "", text, flags=re.S)
    text = text.replace("# study-app-data\n", "# Bible Study Time: sources of the SWORD modules\n", 1)
    text = "".join(line for line in text.splitlines(keepends=True) if not (line.split(" ", 1)[0].endswith(".py") and "/" in line.split(" ", 1)[0] and not (tree / line.split(" ", 1)[0]).exists()))
    for name in out:
        text = re.sub(rf"^\| \[{name}\]\(.*\n", "", text, flags=re.M)
        shutil.rmtree(folders[name])
    readme.write_text(text, encoding="utf-8")
    listed = {b: [name for name in config[b] if name in kept] for b in ("stable", "beta")}
    files = {name: paths for name, paths in config["module_files"].items() if name in kept}
    (tree / "publish.toml").write_text(
        "# Which modules each branch of the published repository offers\n# (github.com/bible-study-time/sword-repo).\n"
        + "".join(f"{b} = {json.dumps(names)}\n" for b, names in listed.items())
        + "\n[module_files]\n" + "".join(f"{name} = {json.dumps(paths)}\n" for name, paths in files.items())
        + "\n[private]\nfiles = []\n",
        encoding="utf-8",
    )


def main(argv):
    if not argv or argv[0] not in ("stable", "beta"):
        raise SystemExit(__doc__)
    branch = f"public-{argv[0]}"
    subject = argv[1] if len(argv) > 1 else "Sources of the published modules"
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp) / "tree"
        tree.mkdir()
        with tarfile.open(fileobj=io.BytesIO(git("archive", "HEAD"))) as tar:
            tar.extractall(tree, filter="data")
        leave_out(tree, argv[0])
        for command in (["swordtools.build"], ["unittest", "discover", "-s", "tests", "-t", "."]):
            subprocess.run([sys.executable, "-B", "-m", *command], cwd=tree, check=True)
        env = os.environ | {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
        git("--work-tree", str(tree), "add", "-A", ".", env=env, cwd=tree)
        written = git("write-tree", env=env).decode().strip()
    parent = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "-q", "--verify", f"refs/heads/{branch}"], capture_output=True, text=True).stdout.strip()
    if parent and git("rev-parse", f"{parent}^{{tree}}").decode().strip() == written:
        print(f"{branch}: nothing changed")
        return
    commit = git("commit-tree", written, *(["-p", parent] if parent else []), "-m", subject).decode().strip()
    git("update-ref", f"refs/heads/{branch}", commit)
    print(f"{branch}: {commit[:8]} {subject}")


if __name__ == "__main__":
    main(sys.argv[1:])
