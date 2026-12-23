"""A module's pinned inputs.

Each module.toml ``[[sources]]`` entry names a file, the URL it came from
(at a fixed commit or version) and its sha256. Most are committed under
``modules/<name>/sources/``. One with ``fetch = true`` is too large to
commit: it is downloaded from its URL on first use into ``.cache/sources/``
(ignored by git) and checked like the rest, so a build still reads exactly
the pinned bytes.
"""

import hashlib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "sources"


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": "study-app-data build"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def check(name, source, data):
    digest = hashlib.sha256(data).hexdigest()
    if digest != source["sha256"]:
        raise ValueError(f"{name}: {source['file']} sha256 {digest} != module.toml's {source['sha256']}")


def source_path(module_dir, source, fetch=download):
    """The verified local copy of one [[sources]] entry."""
    module_dir = Path(module_dir)
    if not source.get("fetch"):
        path = module_dir / "sources" / source["file"]
        check(module_dir.name, source, path.read_bytes())
        return path
    path = CACHE / module_dir.name / source["file"]
    if path.exists():
        check(module_dir.name, source, path.read_bytes())
        return path
    data = fetch(source["url"])
    check(module_dir.name, source, data)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".part")
    tmp.write_bytes(data)
    tmp.replace(path)
    return path
