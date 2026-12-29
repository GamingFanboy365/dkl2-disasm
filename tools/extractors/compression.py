"""Decoders for the three compression formats (see docs/engine.md).

    huffman(rom, bank, addr)  -> (tile bytes, consumed)          routine 00:3a23
    lz(rom, bank, addr)       -> (map bytes, consumed)           routine 00:3b92
    tilemap(rom, bank, addr)  -> ((width, height, bytes), consumed)       00:3a7e

rom is a common.Rom. `consumed` counts whole ROM bytes, so bank:addr+consumed is
the first byte after the block. Nothing here writes files.
"""

HUFFMAN_TREE = 0x3D00  # three 256-byte pages: branch 0, branch 1, node flags
HUFFMAN_ROOT = 0xFE


def huffman(rom, bank, addr):
    """Decode a tile block: a tile count (0 = 256), then MSB-first codes.

    All blocks share one tree in bank 0. For node n, page 0 / page 1 hold what a
    0 / 1 bit leads to, and bit 3 / bit 7 of page 2 say whether that is another
    node (set) or a finished byte (clear). `consumed` includes the zero byte that
    follows every block: the game's bit reader fetches it as look-ahead.
    """
    data, start = rom.data, rom.off(bank, addr)
    tree = data[HUFFMAN_TREE:HUFFMAN_TREE + 0x300]
    size = (data[start] or 256) * 16
    pos, out, node = start + 1, bytearray(), HUFFMAN_ROOT
    while len(out) < size:
        cur = data[pos]
        pos += 1
        for shift in range(7, -1, -1):
            if cur >> shift & 1:
                value, inner = tree[0x100 + node], tree[0x200 + node] & 0x80
            else:
                value, inner = tree[node], tree[0x200 + node] & 0x08
            if inner:
                node = value
                continue
            out.append(value)
            node = HUFFMAN_ROOT
            if len(out) == size:
                break
    return bytes(out), pos + 1 - start


def lz(rom, bank, addr):
    """Decode the nibble-oriented LZ stream used by level maps (high nibble first)."""
    data = rom.data
    start = rom.off(bank, addr)
    pos = start * 2  # in nibbles
    out = bytearray()

    def nibble():
        nonlocal pos
        value = data[pos >> 1]
        value = value & 15 if pos & 1 else value >> 4
        pos += 1
        return value

    def byte():
        return nibble() << 4 | nibble()

    while True:
        op = nibble()
        if op < 0xC:
            value = op << 4 | nibble()
            if value < 0xBE:                    # literal byte
                out.append(value)
            elif value == 0xBE:                 # ascending run
                first = byte()
                out += bytes(first + i & 0xFF for i in range(nibble() + 3))
            else:                               # repeated byte pair
                pair = bytes((byte(), byte()))
                out += pair * (nibble() + 2)
        elif op == 0xC:                         # copy from earlier output
            low = byte()
            distance = ((nibble() if low & 1 else 0) << 8 | low) >> 1
            count = nibble()
            if count == 0xF:
                count = byte()
            for _ in range((count + 4 & 0xFF) or 256):
                out.append(out[-1 - distance])
        elif op == 0xD:                         # long run sharing a high nibble
            high = nibble() << 4
            count = byte() + 1 & 0xFF
            out += bytes(high | nibble() for _ in range(19 + (count or 256)))
        elif op == 0xE:                         # short run sharing a high nibble
            high = nibble()
            if high == 0xE:                     # end of data
                return bytes(out), (pos + 1 >> 1) - start
            out += bytes(high << 4 | nibble() for _ in range(nibble() + 4))
        else:                                   # run of one byte
            value, count = byte(), nibble()
            count = count + 3 if count < 8 else ((count & 7) << 4 | nibble()) + 11
            out += bytes((value,)) * count


def tilemap(rom, bank, addr):
    """Decode a screen map: width, height, then LSB-first delta codes, row by row.

    00 repeats the previous tile, 01 is previous - 1, 10 is previous + 1 and
    11 is followed by a literal byte (also LSB first). "Previous" starts at 1.
    """
    data, start = rom.data, rom.off(bank, addr)
    width, height = data[start], data[start + 1]
    pos, bits, left = start + 2, 0, 0

    def bit():
        nonlocal pos, bits, left
        if not left:
            bits, left, pos = data[pos], 8, pos + 1
        value, bits, left = bits & 1, bits >> 1, left - 1
        return value

    value, out = 1, bytearray()
    for _ in range(width * height):
        if bit():
            if bit():
                value = sum(bit() << i for i in range(8))
            else:
                value += 1
        elif bit():
            value -= 1
        value &= 0xFF
        out.append(value)
    return (width, height, bytes(out)), pos - start
