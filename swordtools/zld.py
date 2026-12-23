"""SWORD zLD (compressed lexicon/dictionary) module files.

Layout, as SWORD's zStr driver writes it (checked byte for byte against
CrossWire's Dodson 1.0):

- ``<prefix>.idx``: per key, sorted: uint32 offset into .dat, uint32 size of
  the .dat record (little endian).
- ``<prefix>.dat``: per key: ``KEY\\r\\n``, uint32 block number, uint32 entry
  number within the block, then ``\\r\\n`` (not counted in the .idx size).
- ``<prefix>.zdx``: per block: uint32 offset into .zdt, uint32 size.
- ``<prefix>.zdt``: zlib-compressed blocks, each followed by ``\\r\\n``.
  A decompressed block is uint32 entry count, then per entry uint32 offset
  (from the block's start) and uint32 size, then the entry texts, each
  ending in a NUL byte that its size includes.

Keys are stored upper-cased and sorted by byte value, which is how SWORD
looks them up. An entry whose text is ``@LINK <key>`` is a redirect.
"""

import struct
import zlib
from pathlib import Path

ENTRIES_PER_BLOCK = 30  # CrossWire's tei2mod default, seen in Dodson 1.0


def _sorted_entries(entries):
    seen = {}
    for key, text in entries:
        k = key.upper()
        if k in seen:
            raise ValueError(f"duplicate key {k}")
        seen[k] = text
    return sorted(seen.items(), key=lambda kv: kv[0].encode("utf-8"))


def build_zld(entries, entries_per_block=ENTRIES_PER_BLOCK):
    """entries: iterable of (key, text). Returns {ext: bytes} for
    idx, dat, zdx, zdt."""
    items = _sorted_entries(entries)
    idx, dat, zdx, zdt = bytearray(), bytearray(), bytearray(), bytearray()
    for start in range(0, len(items), entries_per_block):
        block_no = start // entries_per_block
        chunk = items[start:start + entries_per_block]
        texts = [text.encode("utf-8") for _, text in chunk]
        header = bytearray(struct.pack("<I", len(chunk)))
        offset = 4 + 8 * len(chunk)
        for t in texts:
            header += struct.pack("<II", offset, len(t) + 1)
            offset += len(t) + 1
        block = bytes(header) + b"".join(t + b"\0" for t in texts)
        compressed = zlib.compress(block, 9)
        zdx += struct.pack("<II", len(zdt), len(compressed))
        zdt += compressed + b"\r\n"
        for seq, (key, _) in enumerate(chunk):
            record = key.encode("utf-8") + b"\r\n" + struct.pack("<II", block_no, seq)
            idx += struct.pack("<II", len(dat), len(record))
            dat += record + b"\r\n"
    return {"idx": bytes(idx), "dat": bytes(dat), "zdx": bytes(zdx), "zdt": bytes(zdt)}


def read_zld(files):
    """files: {ext: bytes}. Returns [(key, text)] in .idx order -- the
    reverse of build_zld, for tests."""
    idx, dat, zdx, zdt = files["idx"], files["dat"], files["zdx"], files["zdt"]
    blocks = {}
    out = []
    for i in range(0, len(idx), 8):
        offset, size = struct.unpack_from("<II", idx, i)
        record = dat[offset:offset + size]
        key, ptr = record.split(b"\r\n", 1)
        block_no, seq = struct.unpack("<II", ptr[:8])
        if block_no not in blocks:
            zoff, zsize = struct.unpack_from("<II", zdx, block_no * 8)
            blocks[block_no] = zlib.decompress(zdt[zoff:zoff + zsize])
        block = blocks[block_no]
        eoff, esize = struct.unpack_from("<II", block, 4 + seq * 8)
        out.append((key.decode("utf-8"), block[eoff:eoff + esize].rstrip(b"\0").decode("utf-8")))
    return out


def write_zld(prefix, entries, **kw):
    """Writes <prefix>.idx/.dat/.zdx/.zdt; returns their paths."""
    prefix = Path(prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = []
    for ext, data in build_zld(entries, **kw).items():
        path = prefix.with_name(prefix.name + "." + ext)
        path.write_bytes(data)
        paths.append(path)
    return paths


def resolve_links(entries):
    """{key: text} with each @LINK replaced by its target's text. A link
    must lead straight to a stored entry: one to a missing key or to
    another link raises (JSword re-reads a link's target as a new lookup,
    so chains are best avoided)."""
    out = {}
    for key, text in entries.items():
        if text.startswith("@LINK "):
            target = text[6:]
            if target not in entries or entries[target].startswith("@LINK "):
                raise ValueError(f"{key}: {text} doesn't lead to a stored entry")
            text = entries[target]
        out[key] = text
    return out
