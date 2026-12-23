"""Checks whether any module's pinned sources have changed upstream.

    python3 -m swordtools.check_sources [--report FILE]

For each module.toml [[sources]] entry it fetches the upstream's current
file and compares its sha256 with the pinned one. Where the current file
is fetched from:

- the entry's ``latest`` URL, when it has one;
- a raw.githubusercontent.com URL pinned to a commit: the same path at
  the repository's HEAD;
- otherwise the pinned URL itself (an unversioned download, e.g.
  CrossWire's package zips).

An entry with ``check = false`` is reported as "not checked" with its
``note`` (a publisher whose downloads refuse scripted fetches), and never
flags the run.

Prints one line per source; exits 1 when anything changed or couldn't be
fetched, and with --report writes a Markdown summary (the scheduled GitHub
workflow posts it as an issue). Nothing in the repository is changed:
updating a source is a deliberate edit (new file, URL and sha256 in
module.toml, then a rebuild).
"""

import argparse
import hashlib
import re
import sys
import urllib.request

from swordtools.build import MODULES, load_config

GITHUB_RAW_PINNED = re.compile(r"^(https://raw\.githubusercontent\.com/[^/]+/[^/]+/)[0-9a-f]{40}(/.+)$")


def latest_url(source):
    if "latest" in source:
        return source["latest"]
    m = GITHUB_RAW_PINNED.match(source["url"])
    return f"{m.group(1)}HEAD{m.group(2)}" if m else source["url"]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "study-app-data source check"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def check(fetch=fetch):
    """Returns [(module, file, url, status)], status "unchanged",
    "changed" or "error: ..."."""
    results = []
    for toml in sorted(MODULES.glob("*/module.toml")):
        module = toml.parent.name
        for source in load_config(toml.parent).get("sources", []):
            if source.get("check") is False:
                results.append((module, source["file"], source["url"], f"not checked: {source.get('note', '')}".rstrip(": ")))
                continue
            url = latest_url(source)
            try:
                digest = hashlib.sha256(fetch(url)).hexdigest()
                status = "unchanged" if digest == source["sha256"] else "changed"
            except Exception as e:  # any failure is reported, never fatal
                status = f"error: {e}"
            results.append((module, source["file"], url, status))
    return results


def report(results):
    lines = ["Upstream sources that differ from the pinned copies:", ""]
    for module, file, url, status in results:
        if status != "unchanged" and not status.startswith("not checked"):
            lines.append(f"- **{module}** `sources/{file}`: {status} ({url})")
    lines += ["", "To take an update: replace the file in sources/, update its url and sha256 "
              "in module.toml, rebuild, and review the TEI diff."]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--report")
    args = ap.parse_args(argv)
    results = check()
    for module, file, url, status in results:
        print(f"{module}/sources/{file}: {status}")
    flagged = [r for r in results if r[3] != "unchanged" and not r[3].startswith("not checked")]
    if flagged and args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            f.write(report(results))
    sys.exit(1 if flagged else 0)


if __name__ == "__main__":
    main()
