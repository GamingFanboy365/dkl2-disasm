"""All strings of the game, decoded through its own tables (see docs/screens.md).

text/text.json  every string with its ROM address, grouped by screen
text/text.txt   the same as plain text

Strings are read by the routine at 00:0552: characters from $20 on go through a
tile table, $FF or any byte below $20 ends the string.
"""
from .common import save_json

DESCRIPTION = "all strings with their addresses (JSON and plain text)"

GLYPH_TABLE = (0, 0x0578, 67)       # tile number for characters $20-$62
FONT = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/!%',.-:;?\u00a9\u25bc\u2195\u25b2\u2122"
SKIP, BLANK = 0xFF, 0xFE            # table values: leave the tile alone, draw tile 0

# Runs of strings that code addresses directly: name, bank, start, end
RUNS = [
    ("file select captions", 0x02, 0x5FFE, 0x6025),
    ("copyright", 0x05, 0x62A0, 0x62CA),
    ("bonus stage goals", 0x05, 0x63A7, 0x63E0),
    ("erase confirmation", 0x05, 0x6561, 0x658A),
]
SHOPS = [("Funky's Flights", 0x6936), ("Kong Kollege", 0x6B5D), ("Klubba's Kiosk", 0x6D8E)]
SHOP_LISTS = ("greetings", "farewells", "refusals")
NAMES = [("places", 0x7B1D, 10), ("levels", 0x7BC1, 46)]
CAST = (0x05, 0x5741)
CREDITS = (0x05, 0x59AB)


class Decoder:
    def __init__(self, rom):
        self.rom = rom
        self.table = rom.bytes(*GLYPH_TABLE)

    def glyph(self, c, map_font):
        value = self.table[c - 0x20] if c - 0x20 < len(self.table) else SKIP
        if value in (SKIP, BLANK):
            return " "
        # World maps load no digits: 02:7241 leaves three punctuation tiles in the place of 0-2.
        return FONT[value + 13] if map_font and 0x1A <= value <= 0x1C else FONT[value]

    def string(self, bank, addr, map_font=False):
        """Returns (text, address after the terminator)."""
        out = ""
        while True:
            c = self.rom.u8(bank, addr)
            addr += 1
            if c < 0x20 or c == 0xFF:
                return out.strip(), addr
            out += self.glyph(c, map_font)

    def strings(self, bank, addr, count, map_font=False):
        out = []
        for _ in range(count):
            line, addr = self.string(bank, addr, map_font)
            out.append(line)
        return out, addr

    def raw(self, bank, addr, credits=False):
        """Text of the cast list (plain ASCII) and of the credits, which have their own character code."""
        out = ""
        while (c := self.rom.u8(bank, addr)) != 0xFF:
            if credits and 0x20 < c < 0x41:
                c = ord(FONT[c - 0x16])
            out += chr(c)
            addr += 1
        return out.strip(), addr + 1


def entry(bank, addr, lines, **extra):
    return {"address": f"{bank:02x}:{addr:04x}", "lines": lines, **extra}


def shop(rom, dec, header):
    """Header: three pointers to lists of four messages, option count, option pointers, free option."""
    out = {}
    for i, name in enumerate(SHOP_LISTS):
        table = rom.be16(2, header + i * 2)
        out[name] = []
        for k in range(4):
            addr = rom.be16(2, table + k * 2)
            out[name].append(entry(2, addr, dec.strings(2, addr + 1, rom.u8(2, addr))[0]))
    out["options"] = []
    for k in range(rom.u8(2, header + 6) + 1):
        addr = rom.be16(2, header + 7 + k * 2)
        out["options"].append(entry(2, addr, [dec.string(2, addr + 1)[0]], type=rom.u8(2, addr)))
    return out


def cast(rom, dec):
    bank, addr = CAST
    out = []
    while (first := rom.u8(bank, addr)) != 0xFE:
        start = addr
        addr += 1 if first == 0xFF else 2
        line, addr = dec.raw(bank, addr)
        out.append(entry(bank, start, [line], kind="heading" if first == 0xFF else "name"))
    return out


def credits(rom, dec):
    bank, addr = CREDITS
    count, addr, out = rom.u8(bank, addr), addr + 1, []
    for _ in range(count):
        blank, column = rom.u8(bank, addr), rom.u8(bank, addr + 1)
        line, end = dec.raw(bank, addr + 2, credits=True)
        out.append(entry(bank, addr, [line], blank_rows=blank, column=column))
        addr = end
    return out


def dump(node, title, out):
    """Flatten the JSON structure to readable text."""
    if isinstance(node, dict) and "lines" in node:
        out.append(f"[{node['address']}] " + " / ".join(node["lines"]))
    elif isinstance(node, dict):
        for key, value in node.items():
            dump(value, f"{title} - {key}" if title else key, out)
    else:
        out += ["", f"== {title}"]
        for item in node:
            dump(item, title, out)


def extract(rom, out):
    dec, doc = Decoder(rom), {}
    for name, bank, start, end in RUNS:
        doc[name] = []
        while start < end:
            line, after = dec.string(bank, start)
            doc[name].append(entry(bank, start, [line]))
            start = after
    for name, header in SHOPS:
        doc[name] = shop(rom, dec, header)
    for name, table, count in NAMES:
        addrs = [rom.be16(2, table + i * 2) for i in range(count)]
        doc[name] = [entry(2, a, dec.strings(2, a, 2, map_font=True)[0], id=i) for i, a in enumerate(addrs)]
    doc["cast"] = cast(rom, dec)
    doc["staff credits"] = credits(rom, dec)

    save_json(doc, out / "text.json")
    lines = []
    dump(doc, "", lines)
    (out / "text.txt").write_text("\n".join(lines).lstrip("\n") + "\n", encoding="utf-8")
    return 2
