"""Builds modules and the repository.

    python3 -m swordtools.build            every module under modules/
    python3 -m swordtools.build dodson     just these (repo/ still lists all)
    python3 -m swordtools.build --check    rebuild in memory; fail if the
                                           committed TEI or repo/ differ

Per module directory (modules/<name>/): module.toml (configuration),
MODULE.md (why it exists and what is in it; its counts block is kept up to
date by the build), FIXES.md (what was wrong in the sources, every instance;
its quirks block likewise), sources/ (pinned inputs, sha256-checked; see swordtools.sources
for the ones fetched rather than committed), merge.py (sources -> TEI
entries, or a Bible's verses).
The TEI file (a Bible's OSIS file) is written next to module.toml and
committed; the SWORD module is built from it, never from the sources
directly. An extension pack
(kind = "extension", swordtools.extension) has no merge.py or TEI: its
files are pinned sources, carried unaltered. A module marked ``draft = true``
is left out of repo/ and of a build of everything; named, it is built into
.cache/draft/ (ignored by git), its MODULE.md counts brought up to date. One
marked ``in_repo = false`` is offered from the public repository only
(publish.toml): built, committed and checked like the rest, but its zip goes
to .cache/draft/ instead of repo/, which is shipped whole.
"""

import argparse
import importlib.util
import sys
import tomllib
from pathlib import Path

from swordtools.conf import render_conf
from swordtools.extension import extension_files
from swordtools.osis import commentary_entries, module_entries as osis_entries, render_commentary, render_osis
from swordtools.repo import module_zip, mods_d_tar_gz, write_repo
from swordtools.sources import source_path
from swordtools.tei import module_entries, render_tei, strongs_number_keys
from swordtools.versification import VERSIFICATIONS
from swordtools.zld import ENTRIES_PER_BLOCK, build_zld
from swordtools.ztext import build_ztext

ROOT = Path(__file__).resolve().parent.parent
MODULES = ROOT / "modules"
REPO = ROOT / "repo"
DRAFTS = ROOT / ".cache" / "draft"


def load_config(module_dir):
    return tomllib.loads((module_dir / "module.toml").read_text("utf-8"))


def check_sources(module_dir, config):
    """Verifies every pinned source (fetching any not committed) and returns
    {file name: local path}, which the build passes on to merge.py."""
    return {s["file"]: source_path(module_dir, s) for s in config.get("sources", [])}


def run_merge(module_dir, config, paths):
    spec = importlib.util.spec_from_file_location(f"modules.{module_dir.name}.merge", module_dir / "merge.py")
    merge = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(merge)
    config = dict(config, source_paths=paths)
    return merge.merge(module_dir, config)


def conf_fields(config, install_size=None):
    """install_size fills an InstallSize given as "computed"."""
    m = config["module"]
    fields = [("DataPath", "./" + m["data_path"]), ("ModDrv", m["driver"])]
    for key, value in config["conf"].items():
        for v in value if isinstance(value, list) else [value]:
            if key == "InstallSize" and v == "computed":
                if install_size is None:
                    raise ValueError(f"{m['name']}: InstallSize is computed only for an extension pack")
                v = install_size
            fields.append((key, v))
    return fields


def is_extension(config):
    return config["module"].get("kind") == "extension"


def in_repo(config):
    return config["module"].get("in_repo", True) and not config["module"].get("draft")


def is_bible(config):
    return config["module"]["driver"] == "zText"


def is_commentary(config):
    return config["module"]["driver"] == "zCom"


def text_file(config):
    """The name of the module's plain text: a Bible's or a commentary's OSIS,
    else TEI."""
    return config["module"]["osis" if is_bible(config) or is_commentary(config) else "tei"]


def module_files(config, text):
    """The module's files at their SWORD paths, from its TEI or OSIS text."""
    m, conf = config["module"], config["conf"]
    if is_bible(config):
        v11n = conf["Versification"]
        entries = osis_entries(text, VERSIFICATIONS[v11n]["nt"])
        files = {m["data_path"] + name: data for name, data in build_ztext(entries, v11n, conf["BlockType"]).items()}
    elif is_commentary(config):
        data = build_ztext(commentary_entries(text), conf["Versification"], conf["BlockType"])
        files = {m["data_path"] + name: content for name, content in data.items()}
    elif m["driver"] == "zLD":
        files = {f"{m['data_path']}.{ext}": data for ext, data in build_zld(module_entries(text), m.get("entries_per_block", ENTRIES_PER_BLOCK)).items()}
    else:
        raise ValueError(f"driver {m['driver']} isn't supported yet")
    files["mods.d/" + m["conf_file"]] = render_conf(m["name"], conf_fields(config))
    return files


COUNTS_START = "<!-- counts: generated by swordtools.build -->"
COUNTS_END = "<!-- /counts -->"
# A merge may also return stats["quirks_md"], Markdown listing its source
# quirks; the build keeps it in FIXES.md, between these markers.
QUIRKS_START = "<!-- quirks: generated by swordtools.build -->"
QUIRKS_END = "<!-- /quirks -->"


def counts_block(stats):
    lines = [COUNTS_START]
    lines += [f"- {k.replace('_', ' ')}: {v}" for k, v in stats.items() if isinstance(v, int)]
    lines.append(COUNTS_END)
    return "\n".join(lines)


def replace_block(text, start_marker, end_marker, block, what):
    start, end = text.find(start_marker), text.find(end_marker)
    if start < 0 or end < 0:
        raise ValueError(f"no {what} block")
    return text[:start] + block + text[end + len(end_marker):]


def documents(module_dir, stats):
    """{path: text} of the module's documents, their generated parts brought
    up to date: MODULE.md's counts block and, if the merge lists its source
    quirks, FIXES.md's quirks block."""
    path = module_dir / "MODULE.md"
    docs = {path: replace_block(path.read_text("utf-8"), COUNTS_START, COUNTS_END, counts_block(stats), f"{module_dir.name} MODULE.md counts")}
    if "quirks_md" in stats:
        path = module_dir / "FIXES.md"
        block = f"{QUIRKS_START}\n{stats['quirks_md'].strip()}\n{QUIRKS_END}"
        docs[path] = replace_block(path.read_text("utf-8"), QUIRKS_START, QUIRKS_END, block, f"{module_dir.name} FIXES.md quirks")
    return docs


def build_extension(module_dir, config, paths):
    """Returns (config, None, files, stats): a pack has no TEI."""
    m = config["module"]
    if m["driver"] != "RawGenBook":
        raise ValueError(f"{m['name']}: an extension pack uses ModDrv=RawGenBook, so SWORD installers accept it")
    files, install_size, stats = extension_files(config, {name: p.read_bytes() for name, p in paths.items()})
    files["mods.d/" + m["conf_file"]] = render_conf(m["name"], conf_fields(config, install_size))
    return config, None, files, stats


def build_module(module_dir):
    """Returns (config, text, files, stats); text (TEI or OSIS) is None for
    an extension pack."""
    config = load_config(module_dir)
    paths = check_sources(module_dir, config)
    if is_extension(config):
        return build_extension(module_dir, config, paths)
    entries, stats = run_merge(module_dir, config, paths)
    if is_bible(config):
        conf = config["conf"]
        text = render_osis(entries, config["module"]["name"], conf["Description"], conf["Lang"], conf["Versification"])
        return config, text, module_files(config, text), stats
    if is_commentary(config):
        text = render_commentary(entries, config["module"]["name"], config["conf"]["Description"], config["conf"]["Lang"], config["conf"]["Versification"])
        return config, text, module_files(config, text), stats
    if {"GreekDef", "HebrewDef"} & set(config["conf"].get("Feature", [])):
        entries = strongs_number_keys(entries)
    text = render_tei(entries, config["conf"]["Description"])
    return config, text, module_files(config, text), stats


def committed_files(module_dir):
    """The files of a module as its committed text has it."""
    config = load_config(module_dir)
    return module_files(config, (module_dir / text_file(config)).read_text("utf-8"))


def write_draft_zip(name, files):
    DRAFTS.mkdir(parents=True, exist_ok=True)
    path = DRAFTS / f"{name}.zip"
    path.write_bytes(module_zip(files))
    return path


def build_draft(module_dir):
    config, text, files, stats = build_module(module_dir)
    path = write_draft_zip(config["module"]["name"], files)
    if text is not None:
        (DRAFTS / text_file(config)).write_text(text, "utf-8")
    for doc, content in documents(module_dir, stats).items():
        doc.write_text(content, "utf-8")
    print(f"{module_dir.name} (draft): {path.relative_to(ROOT)}, {path.stat().st_size / 1e6:.1f} MB")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("modules", nargs="*")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    all_dirs = sorted(p.parent for p in MODULES.glob("*/module.toml"))
    wanted = set(args.modules) or {d.name for d in all_dirs}
    unknown = wanted - {d.name for d in all_dirs}
    if unknown:
        sys.exit(f"no such module: {', '.join(sorted(unknown))}")

    drafts = [d for d in all_dirs if load_config(d)["module"].get("draft")]
    all_dirs = [d for d in all_dirs if d not in drafts]
    for d in drafts:
        if d.name in args.modules:
            build_draft(d)
    if args.modules and wanted <= {d.name for d in drafts}:
        return

    built, stale = [], []
    for d in all_dirs:
        if d.name in wanted:
            config, text, files, stats = build_module(d)
            outputs = list(documents(d, stats).items())
            if text is not None:
                outputs.append((d / text_file(config), text))
            for path, content in outputs:
                if args.check:
                    if not path.exists() or path.read_text("utf-8") != content:
                        stale.append(str(path.relative_to(ROOT)))
                else:
                    path.write_text(content, "utf-8")
            counts = ", ".join(f"{k.replace('_', ' ')} {v}" for k, v in stats.items() if isinstance(v, int))
            print(f"{d.name}: {counts}")
            if not in_repo(config):
                if not args.check:
                    write_draft_zip(config["module"]["name"], files)
                continue
        else:
            # Unchanged modules go into repo/ from their committed text; an
            # extension pack has none, so it is built from its sources.
            config = load_config(d)
            if not in_repo(config):
                continue
            if is_extension(config):
                config, _, files, _ = build_module(d)
            else:
                files = committed_files(d)
        built.append((config["module"]["name"], config["module"]["conf_file"], files))

    if args.check:
        for name, _, files in built:
            path = REPO / "zip" / f"{name}.zip"
            if not path.exists() or path.read_bytes() != module_zip(files):
                stale.append(str(path.relative_to(ROOT)))
        confs = {conf: files["mods.d/" + conf] for _, conf, files in built}
        if (REPO / "mods.d.tar.gz").read_bytes() != mods_d_tar_gz(confs):
            stale.append("repo/mods.d.tar.gz")
        if stale:
            sys.exit("out of date (run python3 -m swordtools.build): " + ", ".join(stale))
        print("up to date")
    else:
        write_repo(REPO, built)


if __name__ == "__main__":
    main()
