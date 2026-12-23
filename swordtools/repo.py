"""A SWORD repository tree in the zip-per-module layout (the one AndBible
reads):

    repo/mods.d.tar.gz        every module's .conf, as mods.d/<name>.conf
    repo/zip/<Module>.zip     one module: its .conf plus its data files,
                              at their SWORD paths

Output is deterministic (fixed timestamps, sorted members), so rebuilding
an unchanged module leaves repo/ byte-identical and git shows no change.
"""

import gzip
import io
import tarfile
import zipfile
from pathlib import Path

FIXED_ZIP_TIME = (2026, 1, 1, 0, 0, 0)


# Compressed data (a dictionary's .zdt, a Bible's .czz) this large is stored as
# it is, so a reader can take one block straight from the zip instead of
# unpacking it all.
STORED_BYTES = 8_000_000
STORED_SUFFIXES = (".zdt", ".czz", ".bzz")


def module_zip(files):
    """files: {sword path: bytes}."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, FIXED_ZIP_TIME)
            info.compress_type = zipfile.ZIP_STORED if name.endswith(STORED_SUFFIXES) and len(files[name]) >= STORED_BYTES else zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, files[name])
    return buf.getvalue()


def mods_d_tar_gz(confs):
    """confs: {conf file name: bytes}."""
    tar_buf = io.BytesIO()
    with tarfile.open(fileobj=tar_buf, mode="w", format=tarfile.USTAR_FORMAT) as t:
        for name in sorted(confs):
            info = tarfile.TarInfo("mods.d/" + name)
            info.size = len(confs[name])
            info.mtime = 0
            info.mode = 0o644
            t.addfile(info, io.BytesIO(confs[name]))
    out = io.BytesIO()
    with gzip.GzipFile(fileobj=out, mode="wb", mtime=0, filename="") as g:
        g.write(tar_buf.getvalue())
    return out.getvalue()


def write_repo(repo_dir, modules):
    """modules: list of (module name, conf file name, {sword path: bytes})
    -- the files include mods.d/<conf file name>. Rewrites repo_dir."""
    repo_dir = Path(repo_dir)
    (repo_dir / "zip").mkdir(parents=True, exist_ok=True)
    keep = {f"{name}.zip" for name, _, _ in modules}
    for old in (repo_dir / "zip").glob("*.zip"):
        if old.name not in keep:
            old.unlink()
    confs = {}
    for name, conf_name, files in modules:
        confs[conf_name] = files["mods.d/" + conf_name]
        (repo_dir / "zip" / f"{name}.zip").write_bytes(module_zip(files))
    (repo_dir / "mods.d.tar.gz").write_bytes(mods_d_tar_gz(confs))
