"""SWORD zText (compressed Bible) module files.

Layout, as SWORD's zVerse driver writes it (checked against osis2mod in
tests/test_ztext.py), one set of three files per testament (``ot``, ``nt``;
one without text has none). The second letter of the extension is the block
type: v verse, c chapter, b book.

- ``ot.czv``: per index slot 10 bytes: uint32 block number, uint32 offset in
  the decompressed block, uint16 size (little endian); all zero for a slot
  without text. The slots: the module's introduction, the testament's, then
  per book its introduction, per chapter its introduction and its verses.
  The New Testament's file starts with the same two slots, the first unused.
- ``ot.czs``: per block 12 bytes: uint32 offset into .czz, uint32
  compressed size, uint32 decompressed size.
- ``ot.czz``: the zlib-compressed blocks, one after another.
"""

import struct
import zlib

from swordtools.versification import VERSIFICATIONS

BLOCK_LETTERS = {"CHAPTER": "c", "BOOK": "b"}
MAX_ENTRY_BYTES = 0xFFFF  # the size field is 16 bits


def slots(versification, testament):
    """{key: index slot}: "" the testament's introduction, "Gen" a book's,
    "Gen.1" a chapter's, "Gen.1.1" a verse."""
    out = {"": 1}
    for book, chapters in VERSIFICATIONS[versification][testament].items():
        out[book] = len(out) + 1
        for c, verses in enumerate(chapters, 1):
            out[f"{book}.{c}"] = len(out) + 1
            for v in range(1, verses + 1):
                out[f"{book}.{c}.{v}"] = len(out) + 1
    return out


def _block_of(key, block_type):
    parts = key.split(".")
    if len(parts) == 1:
        return key  # the testament's and a book's introduction
    return parts[0] + "." if block_type == "BOOK" else ".".join(parts[:2])


def build_ztext(entries, versification="KJV", block_type="CHAPTER"):
    """entries: iterable of (key, text), keys as in slots(), in canonical
    order; the testament's introduction as "ot:" or "nt:". Returns
    {file name: bytes}."""
    letter = BLOCK_LETTERS[block_type]
    by_testament = {"ot": {}, "nt": {}}
    index = {t: slots(versification, t) for t in by_testament}
    for key, text in entries:
        if key in ("ot:", "nt:"):
            testament, key = key[:2], ""
        else:
            testament = next((t for t in index if key in index[t]), None)
            if testament is None:
                raise ValueError(f"{key} is not in the {versification} numbering")
        if key in by_testament[testament]:
            raise ValueError(f"duplicate entry {key}")
        data = text.encode("utf-8")
        if len(data) > MAX_ENTRY_BYTES:
            raise ValueError(f"{key}: {len(data)} bytes, more than a zText entry holds")
        by_testament[testament][key] = data

    files = {}
    for testament, texts in by_testament.items():
        if not any(texts.values()):
            continue
        slot = index[testament]
        last = max(slot.values())
        v = bytearray(10 * (last + 1))
        s, z = bytearray(), bytearray()
        block, block_name, block_no = bytearray(), None, 0

        def flush():
            compressed = zlib.compress(bytes(block), 9)
            s.extend(struct.pack("<III", len(z), len(compressed), len(block)))
            z.extend(compressed)

        for key in sorted(texts, key=slot.get):
            data = texts[key]
            if not data:
                continue
            name = _block_of(key, block_type)
            if name != block_name:
                if block_name is not None:
                    flush()
                    block_no += 1
                block, block_name = bytearray(), name
            struct.pack_into("<IIH", v, 10 * slot[key], block_no, len(block), len(data))
            block += data
        flush()
        files[f"{testament}.{letter}zv"] = bytes(v)
        files[f"{testament}.{letter}zs"] = bytes(s)
        files[f"{testament}.{letter}zz"] = bytes(z)
    return files


def read_ztext(files, versification="KJV"):
    """files: {file name: bytes}. Returns {key: text}, the reverse of
    build_ztext, for tests and checks; reads osis2mod's files too."""
    out = {}
    for testament in ("ot", "nt"):
        name = next((n for n in files if n.startswith(testament + ".") and n.endswith("zv")), None)
        if name is None:
            continue
        v, s, z = files[name], files[name[:-1] + "s"], files[name[:-1] + "z"]
        blocks = {}
        for key, slot in slots(versification, testament).items():
            if 10 * slot + 10 > len(v):
                continue
            block_no, offset, size = struct.unpack_from("<IIH", v, 10 * slot)
            if not size:
                continue
            if block_no not in blocks:
                at, length, _ = struct.unpack_from("<III", s, 12 * block_no)
                # osis2mod leaves unused bytes after a block's data.
                blocks[block_no] = zlib.decompressobj().decompress(z[at:at + length])
            out[key or testament + ":"] = blocks[block_no][offset:offset + size].decode("utf-8")
    return out
