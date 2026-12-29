"""Backgrounds, tilesets, fonts, animated tiles, screens and the Super Game Boy border.

tilesets/   level tilesets, through the pointer table in the bank $10 header
screens/    full-screen pictures composed from their tiles and tilemap
tiles/      the tiles of those screens, and other compressed tile blocks
fonts/      font, digits, HUD and animated tiles, which are stored uncompressed
sgb/        the Super Game Boy border in colour

Text that the game prints on top of a screen at run time is not included.
"""
import struct
import zlib

from . import compression
from .common import Canvas, tile, tilesheet

DESCRIPTION = "backgrounds, tilesets, fonts, screens and the SGB border (PNG)"

# name: tiles, tilemap. Both compressed, addresses as in the code that loads them.
SCREENS = {
    "game_over": ((0x04, 0x6770), (0x04, 0x6703)),
    "file_select": ((0x1C, 0x6FF9), (0x15, 0x7C30)),
    "kong_kollege": ((0x04, 0x72E2), (0x04, 0x722F)),
    "funky_flights": ((0x04, 0x7941), (0x04, 0x78C9)),
    "klubbas_kiosk": ((0x1C, 0x4000), (0x1C, 0x4767)),
    "video_game_heroes": ((0x1C, 0x6006), (0x04, 0x7EF5)),
    "title": ((0x15, 0x407A), (0x15, 0x4001)),
    "logos": ((0x1F, 0x66CA), (0x15, 0x4B7E)),
    "bonus_destroy_them_all": ((0x1C, 0x55E7), (0x1C, 0x5A5B)),
    "bonus_collect_the_stars": ((0x1C, 0x5AAE), (0x1C, 0x5FA2)),
    "bonus_find_the_token": ((0x1C, 0x5086), (0x1C, 0x5573)),
    "ending": ((0x1B, 0x7938), (0x1B, 0x7CFB)),
}
WORLD_TABLE = (0x02, 0x77AD)        # one (tiles, tilemap) far pointer pair per map:
WORLDS = ["crocodile_isle", "gangplank_galleon", "krem_cauldron", "krazy_kremland",
          "gloomy_gulch", "k_rools_keep", "lost_world", "flying_krock"]
TILESET_TABLE = (0x10, 0x4005, 13)  # address of a big endian pointer to far pointers

# Other compressed tile blocks. Sprites are 8x16 pairs.
BLOCKS = {
    "coins_spinning": (0x04, 0x70A8, True),
    "map_icons": (0x1C, 0x763D, True),
    "map_strip": (0x1C, 0x75EA, False),
    "map_diddy": (0x1F, 0x627C, True),
    "map_dixie": (0x1F, 0x642A, True),
    "map_alternate_marker": (0x1F, 0x65E1, True),
    "map_arrows": (0x1F, 0x6684, True),
}
# Uncompressed tiles in bank $1F: name, address, tile count, 8x16
RAW = [
    ("animation_1", 0x430D, 8, False),
    ("animation_2_4", 0x438D, 10, False),
    ("animation_3", 0x442D, 8, False),
    ("animation_5", 0x44AD, 8, False),
    ("animation_6", 0x452D, 10, False),
    ("digits_8x16", 0x45CD, 20, True),
    ("heart", 0x470D, 2, False),
    ("banana", 0x472D, 8, True),
    ("star", 0x47B5, 8, True),
    ("partner_icons", 0x4835, 28, True),
    ("partner_icon_blank", 0x49F5, 4, True),
    ("sparkle", 0x4A35, 4, True),
    ("leaf", 0x4A75, 4, False),
    ("small_circle", 0x4AB5, 2, False),
    ("font_letters", 0x4AD5, 26, False),
    ("font_digits", 0x4C75, 10, False),
    ("font_punctuation", 0x4D15, 15, False),
]
SGB_TILES = ((0x04, 0x44E0), (0x04, 0x5235))
SGB_MAP = (0x04, 0x5D7F)


def far_pointer(rom, bank, addr):
    """Far pointers are stored as bank, high byte, low byte."""
    return rom.u8(bank, addr), rom.be16(bank, addr + 1)


def compose(tiles, width, height, cells):
    """Draw a tilemap whose tile 0 is loaded at $9000 (tile 128 on is at $8800)."""
    c = Canvas(width * 8, height * 8, 0)
    for i, n in enumerate(cells):
        if n * 16 + 16 <= len(tiles):
            c.tile(tile(tiles, n * 16), i % width * 8, i // width * 8)
    return c


def save_rgba(pixels, width, height, path):
    def chunk(tag, body):
        return struct.pack(">I", len(body)) + tag + body + struct.pack(">I", zlib.crc32(tag + body))
    raw = b"".join(b"\0" + bytes(pixels[y * width * 4:(y + 1) * width * 4]) for y in range(height))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def sgb_border(rom, path):
    """32x28 SNES tilemap, 4bpp tiles and three palettes, as sent by CHR_TRN and PCT_TRN."""
    chars = b"".join(compression.huffman(rom, *src)[0] for src in SGB_TILES)
    screen = compression.huffman(rom, *SGB_MAP)[0]
    colours = [v[0] for v in struct.iter_unpack("<H", screen[0x800:0x860])]
    out = bytearray(256 * 224 * 4)
    for cell in range(32 * 28):
        entry, = struct.unpack_from("<H", screen, cell * 2)
        o = (entry & 0xFF) * 32
        if o + 32 > len(chars):
            continue
        palette = (entry >> 10 & 7) - 4
        lo, hi = tile(chars, o), tile(chars, o + 16)
        for y in range(8):
            for x in range(8):
                sy, sx = 7 - y if entry & 0x8000 else y, 7 - x if entry & 0x4000 else x
                index = lo[sy][sx] | hi[sy][sx] << 2
                if index and 0 <= palette < 3:
                    v = colours[palette * 16 + index]
                    p = ((cell // 32 * 8 + y) * 256 + cell % 32 * 8 + x) * 4
                    out[p:p + 4] = bytes((v >> s & 31) * 255 // 31 for s in (0, 5, 10)) + b"\xff"
    save_rgba(out, 256, 224, path)


def extract(rom, out):
    count = 0
    bank, addr, n = TILESET_TABLE
    table = rom.be16(bank, addr)
    for i in range(n):
        tilesheet(compression.huffman(rom, *far_pointer(rom, bank, table + i * 3))[0],
                  out / "tilesets" / f"tileset_{i:02d}.png")
        count += 1

    screens = dict(SCREENS)
    bank, addr = WORLD_TABLE
    for i, name in enumerate(WORLDS):
        screens[f"map_{i}_{name}"] = tuple(far_pointer(rom, bank, addr + i * 6 + k) for k in (0, 3))
    for name, (gfx, tmap) in screens.items():
        tiles = compression.huffman(rom, *gfx)[0]
        (w, h, cells), _ = compression.tilemap(rom, *tmap)
        tilesheet(tiles, out / "tiles" / f"{name}.png")
        compose(tiles, w, h, cells).save(out / "screens" / f"{name}.png")
        count += 2

    for name, (bank, addr, tall) in BLOCKS.items():
        tilesheet(compression.huffman(rom, bank, addr)[0], out / "tiles" / f"{name}.png", tall=tall)
        count += 1
    for name, addr, n, tall in RAW:
        tilesheet(rom.bytes(0x1F, addr, n * 16), out / "fonts" / f"{name}.png", tall=tall)
        count += 1

    sgb_border(rom, out / "sgb" / "border.png")
    return count + 1
