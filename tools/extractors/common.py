"""Shared helpers for the asset extractors (standard library only)."""
import hashlib
import json
import struct
import zlib

SHA1 = "89cc4f01653a6105ee5c00e10fc65aa1437fd320"
GREYS = [(255, 255, 255), (170, 170, 170), (85, 85, 85), (0, 0, 0)]
CLEAR = 4  # pixel value for transparent


class Rom:
    """The user's ROM, addressed by bank and CPU address."""

    def __init__(self, path, force=False):
        self.data = open(path, "rb").read()
        if hashlib.sha1(self.data).hexdigest() != SHA1 and not force:
            raise SystemExit(f"{path} is not the USA/Europe ROM (expected SHA-1 {SHA1})")

    @staticmethod
    def off(bank, addr):
        return addr if addr < 0x4000 else bank * 0x4000 + addr - 0x4000

    def u8(self, bank, addr):
        return self.data[self.off(bank, addr)]

    def le16(self, bank, addr):
        o = self.off(bank, addr)
        return self.data[o] | self.data[o + 1] << 8

    def be16(self, bank, addr):
        o = self.off(bank, addr)
        return self.data[o] << 8 | self.data[o + 1]

    def bytes(self, bank, addr, n):
        o = self.off(bank, addr)
        return self.data[o:o + n]


def tile(data, o=0):
    """Decode one 16-byte 2bpp tile into 8 rows of 8 colour indices."""
    rows = []
    for y in range(8):
        lo, hi = data[o + y * 2], data[o + y * 2 + 1]
        rows.append([(lo >> b & 1) | (hi >> b & 1) << 1 for b in range(7, -1, -1)])
    return rows


class Canvas:
    """A small indexed image. Values 0-3 are Game Boy shades, CLEAR is transparent."""

    def __init__(self, w, h, fill=CLEAR):
        self.w, self.h = w, h
        self.px = [bytearray([fill]) * w for _ in range(h)]

    def tile(self, rows, x, y, zero_clear=False, xflip=False, yflip=False):
        for j in range(8):
            for i in range(8):
                c = rows[7 - j if yflip else j][7 - i if xflip else i]
                if zero_clear and not c:
                    continue
                if 0 <= x + i < self.w and 0 <= y + j < self.h:
                    self.px[y + j][x + i] = c

    def save(self, path, scale=1):
        path.parent.mkdir(parents=True, exist_ok=True)
        raw = bytearray()
        for row in self.px:
            line = bytes(row) if scale == 1 else bytes(v for v in row for _ in range(scale))
            raw += (b"\0" + line) * scale

        def chunk(t, d):
            return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
        pal = b"".join(bytes(c) for c in GREYS) + b"\0\0\0"
        with open(path, "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\n"
                    + chunk(b"IHDR", struct.pack(">IIBBBBB", self.w * scale, self.h * scale, 8, 3, 0, 0, 0))
                    + chunk(b"PLTE", pal) + chunk(b"tRNS", b"\xff\xff\xff\xff\0")
                    + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def tilesheet(data, path, cols=16, tall=False):
    """Save raw 2bpp data as a PNG sheet. tall=True lays tiles out as 8x16 pairs."""
    n = len(data) // 16
    if not n:
        return
    if tall:
        pairs = (n + 1) // 2
        c = Canvas(cols * 8, ((pairs + cols - 1) // cols) * 16)
        for i in range(n):
            c.tile(tile(data, i * 16), i // 2 % cols * 8, i // 2 // cols * 16 + i % 2 * 8)
    else:
        c = Canvas(cols * 8, ((n + cols - 1) // cols) * 8)
        for i in range(n):
            c.tile(tile(data, i * 16), i % cols * 8, i // cols * 8)
    c.save(path)


def save_json(obj, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1) + "\n", encoding="utf-8")
