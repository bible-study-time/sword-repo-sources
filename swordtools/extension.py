"""Extension packs: modules that carry files for a front end instead of text.

A pack's module.toml has ``kind = "extension"`` in ``[module]``. It has no
merge.py and no TEI: its files are pinned sources, copied unaltered into
the module at the paths its ``[[carry]]`` entries give (relative to
DataPath). Its .conf says what it provides:

    ExtensionFormat=1                 the format's version
    ExtensionType=Fonts               what kind of pack it is
    ProvidesFont=name;path            a carried font file
    ProvidesFont=name;url;sha256=...  a font the front end downloads at
                                      install, from a pinned URL
    ProvidesFontAxis=name;wght|wdth;min;max
                                      what a font file covers: its weights
                                      (CSS numbers) or widths (CSS
                                      percentages). A static face takes one
                                      wght line when its weight isn't 400
                                      ("Bold" lines are 700 without one).
    ProvidesFontRole=font;lang;primary|auxiliary

The build checks every ProvidesFont line against the pinned sources (a
path must be carried; a URL must be a pinned source with the same sha256,
which is fetched and checked like any other) and computes InstallSize: the
carried files plus the downloaded fonts, the size once installed. A conf
value of "computed" is where InstallSize goes.
"""

FONT_ROLES = ("primary", "auxiliary")
# The ranges CSS allows for font-weight and font-stretch.
FONT_AXES = {"wght": (1, 1000), "wdth": (1, 1000)}


def _values(conf, key):
    value = conf.get(key, [])
    return value if isinstance(value, list) else [value]


def parse_provides_font(line):
    """'name;path' or 'name;url;sha256=hex' -> (name, target, sha256 or None)."""
    parts = line.split(";")
    if len(parts) == 2:
        return parts[0], parts[1], None
    if len(parts) == 3 and parts[2].startswith("sha256="):
        return parts[0], parts[1], parts[2][len("sha256="):]
    raise ValueError(f"ProvidesFont={line}: expected name;path or name;url;sha256=...")


def extension_files(config, source_bytes):
    """The pack's data files at their SWORD paths, the conf fields'
    computed InstallSize, and its stats.

    source_bytes: {source file name: bytes}, every [[sources]] entry,
    already sha256-checked."""
    m, conf = config["module"], config["conf"]
    for key in ("ExtensionFormat", "ExtensionType"):
        if key not in conf:
            raise ValueError(f"{m['name']}: an extension pack needs {key}")
    sources = {s["file"]: s for s in config.get("sources", [])}
    by_url = {s["url"]: s for s in sources.values()}

    files, carried = {}, set()
    for c in config.get("carry", []):
        if c["source"] not in sources:
            raise ValueError(f"{m['name']}: carried file {c['source']} isn't a pinned source")
        files[m["data_path"] + c["path"]] = source_bytes[c["source"]]
        carried.add(c["path"])

    fonts, downloaded = set(), 0
    stats = {"fonts_carried": 0, "fonts_downloaded": 0}
    for line in _values(conf, "ProvidesFont"):
        name, target, sha = parse_provides_font(line)
        fonts.add(name)
        if target.startswith("https://"):
            source = by_url.get(target)
            if source is None:
                raise ValueError(f"{m['name']}: ProvidesFont {name}'s URL isn't a pinned source")
            if sha != source["sha256"]:
                raise ValueError(f"{m['name']}: ProvidesFont {name}'s sha256 differs from its pinned source's")
            downloaded += len(source_bytes[source["file"]])
            stats["fonts_downloaded"] += 1
        else:
            if sha is not None:
                raise ValueError(f"{m['name']}: ProvidesFont {name} is carried, so it takes no sha256")
            if target not in carried:
                raise ValueError(f"{m['name']}: ProvidesFont {name}'s file {target} isn't carried")
            stats["fonts_carried"] += 1
    for line in _values(conf, "ProvidesFontAxis"):
        parts = line.split(";")
        try:
            name, axis, low, high = parts[0], parts[1], float(parts[2]), float(parts[3])
            least, most = FONT_AXES[axis]
            ok = len(parts) == 4 and name in fonts and least <= low <= high <= most
        except (IndexError, KeyError, ValueError):
            ok = False
        if not ok:
            raise ValueError(f"{m['name']}: ProvidesFontAxis={line}: expected a provided font;wght|wdth;min;max")
    for line in _values(conf, "ProvidesFontRole"):
        parts = line.split(";")
        if len(parts) != 3 or parts[0] not in fonts or parts[2] not in FONT_ROLES:
            raise ValueError(f"{m['name']}: ProvidesFontRole={line}: expected a provided font;language;primary|auxiliary")

    install_size = sum(len(b) for b in files.values()) + downloaded
    stats["carried_files"] = len(files)
    stats["install_size"] = install_size
    return files, install_size, stats
