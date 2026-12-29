"""Super Game Boy palettes.

sgb_palettes.json  the 21 palette packets of bank $04, the world map palettes and the border palettes
sgb_palettes.png   one row per packet: two palettes of four colours
border.png         the three border palettes, 16 colours each

A packet is sent by 04:4232 as PAL01 or PAL23. All four palettes share colour 0,
so the second palette of a packet has only three colours of its own.
"""
import struct
import zlib

from .common import save_json
from .compression import huffman

DESCRIPTION = "Super Game Boy palettes (JSON and colour swatches)"

PACKET_TABLE = (0x04, 0x4283, 21)   # big endian pointers
WORLD_TABLE = (0x02, 0x71DE, 8)     # packet number for each world map
LEVEL_FIRST = 6                     # tileset t uses packet t + 6 (00:3061)
BORDER = (0x04, 0x5D7F)             # compressed PCT_TRN data: tilemap, then colours at $800
COMMANDS = {0: ("PAL01", (0, 1)), 1: ("PAL23", (2, 3))}
CELL = 24


def rgb(value):
    """BGR555 -> 8-bit (r, g, b)"""
    return tuple((value >> s & 31) * 255 // 31 for s in (0, 5, 10))


def colour(value):
    return {"bgr555": f"{value:04x}", "rgb": "#%02x%02x%02x" % rgb(value)}


def swatches(rows, path):
    """Write rows of colours as an RGB PNG; None leaves a white gap."""
    width = max(map(len, rows))
    raw = b"".join((b"\0" + b"".join(bytes(rgb(c) if c is not None else (255, 255, 255)) * CELL
                                     for c in row + [None] * (width - len(row)))) * CELL for row in rows)

    def chunk(tag, body):
        return struct.pack(">I", len(body)) + tag + body + struct.pack(">I", zlib.crc32(tag + body))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x89PNG\r\n\x1a\n"
                     + chunk(b"IHDR", struct.pack(">IIBBBBB", width * CELL, len(rows) * CELL, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def extract(rom, out):
    bank, table, count = PACKET_TABLE
    packets, rows = [], []
    for i in range(count):
        addr = rom.be16(bank, table + i * 2)
        data = rom.bytes(bank, addr + 1, rom.u8(bank, addr))    # length, then the packet
        name, numbers = COMMANDS[data[0] >> 3]
        c = struct.unpack_from("<7H", data, 1)
        first, second = list(c[:4]), [c[0], *c[4:]]
        packets.append({"id": i, "address": f"{bank:02x}:{addr:04x}", "command": name,
                        f"palette{numbers[0]}": [colour(v) for v in first],
                        f"palette{numbers[1]}": [colour(v) for v in second]})
        rows.append(first + [None] + second)

    border = struct.unpack_from("<48H", huffman(rom, *BORDER)[0], 0x800)
    border = [list(border[i:i + 16]) for i in range(0, 48, 16)]
    save_json({"packets": packets,
               "world_map_packets": list(rom.bytes(*WORLD_TABLE)),
               "first_level_packet": LEVEL_FIRST,
               "border": [[colour(v) for v in row] for row in border]}, out / "sgb_palettes.json")
    swatches(rows, out / "sgb_palettes.png")
    swatches(border, out / "border.png")
    return 3
