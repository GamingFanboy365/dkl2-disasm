"""Level, bonus-room and warp-room maps (format: docs/levels.md).

For every room this writes NAME.png, the whole map drawn with its own tileset
at 1:1, and NAME.json with the header, the metatile grid and the objects.
Rooms that no level leads to are included with "unused" in their name.
"""
from .common import Canvas, save_json, tile
from .compression import huffman, lz

DESCRIPTION = "full maps of all levels, bonus rooms and warps (PNG + JSON)"

BANK = 0x10          # room headers, object sets, collision
LEVELS, ROOMS, TILESETS = 46, 65, 13
# Big-endian pointers to the bank's tables, at these addresses.
P_LEVELS, P_MAPS, P_TILES, P_METATILES = 0x4001, 0x4003, 0x4005, 0x4007
P_LISTS, P_LEVEL_SETS, P_ROOMS, P_ROOM_SETS = 0x4009, 0x400B, 0x400D, 0x400F
DEFAULT_Y = (0x1F, 0x4300)  # per tileset: y offset of objects that give none

LEVEL_NAMES = """Mainbrace Mayhem|Topsail Trouble|Slime Climb|Pirate Panic|Gangplank Galley|Rattle Battle
Arctic Abyss|Clapper's Cavern|Black Ice Battle|Kannon's Klaim|Squawks's Shaft|Windy Well|Ghostly Grove
Gusty Glade|Web Woods|Bramble Blast|Bramble Scramble|Screech's Sprint|Jungle Jinx|Klobber Karnage
Animal Antics|Target Terror|Rickety Race|Krazy Koaster|Hothead Hop|Redhot Ride|Fiery Furnace|Barrel Bayou
Krockhead Klamber|Mudhole Marsh|Dungeon Danger|Chain Link Chamber|Toxic Tower|Hornet Hole|Rambi Rumble
Parrot Chute Panic|Lockjaw's Locker|Lava Lagoon|Glimmer's Galleon|Krow's Nest|Kleaver's Kiln
King Zing Sting|Kreepy Krow|Stronghold Showdown|Krocodile Kore|K. Rool Duel""".replace("\n", "|").split("|")
TILESET_NAMES = ["rigging", "ship deck", "ice", "mine", "forest", "bramble", "jungle", "roller coaster",
                 "volcano", "marsh", "dungeon", "beehive", "ship hold"]
ACTORS = {i: n for i, n in (e.split(" ", 1) for e in """1 Neek|2 Klinger|3 Kruncha|4 Spiny|5 Klomp|6 rival coaster car
7 Flitter|8 KONG letter|9 coin|10 DK Coin|11 banana bunch|12 red balloon|13 barrel cannon|14 TNT barrel|15 hook
16 hot-air balloon|17 level target|18 Klampon|19 Flitter (horizontal)|20 Zinger|21 Zinger (horizontal)|22 Flotsam
23 Kaboing|24 bonus barrel|25 star barrel|26 doorway|27 invincibility barrel|28 DK barrel|29 animal barrel
30 no-animal sign|31 Krockhead|32 Krockhead (springy)|36 Klobber|37 Krook (walking)|38 barrel|39 crate
40 rolling barrel|41 Krook (standing)|43 Click-Clack|46 Kannon|49 ghost rope|50 Lockjaw|51 Shuri|52 Mini-Necky
53 Puftup (horizontal)|54 Puftup (vertical)|55 Puftup (still)|56 Zinger (circling)|57 chest|58 cannonball
59 bonus cannon|60 Krockhead barrel|65 player coaster car|67 King K. Rool|68 Krow|69 King Zing|70 Kleaver
75 race DK Coin|76 track switch barrel|77 track gate|82 Clapper|83 bonus coin|84 bonus DK Coin|85 light barrel
91 Donkey Kong|95 Screech""".replace("\n", "|").split("|"))}
STAGE_TYPES = ["find the token", "collect the stars", "destroy them all", "warp"]


def slug(text):
    return "".join(c if c.isalnum() else "_" for c in text.lower().replace("'", "").replace(".", ""))\
        .replace("__", "_").strip("_")


class Tables:
    def __init__(self, rom):
        self.rom = rom
        self.tilesets = {}

    def far(self, table, index):
        """Entry of a table of bank + big-endian address, given the address of the table's pointer."""
        a = self.rom.be16(BANK, table) + 3 * index
        return self.rom.u8(BANK, a), self.rom.be16(BANK, a + 1)

    def header(self, table, index, size):
        a = self.rom.be16(BANK, self.rom.be16(BANK, table) + 2 * index)
        return a, self.rom.bytes(BANK, a, size)

    def map(self, index):
        """Return (bank, addr, width, height, cells). Cells with bit 7 set hold an object id."""
        bank, a = self.far(P_MAPS, index)
        w, h = self.rom.u8(bank, a), self.rom.u8(bank, a + 1)
        cells, used = lz(self.rom, bank, a + 2)
        # Object ids follow the stream, one for each marked cell in reading order.
        ids = iter(self.rom.bytes(bank, a + 2 + used, sum(c >> 7 for c in cells)))
        return bank, a, w, h, [next(ids) if c & 0x80 else c for c in cells][:w * h]

    def object(self, table, world, index):
        """Look an object id up in a world's set: metatile below it, and its record."""
        bank, a = self.far(table, world)
        a += 3 * index
        under, group, entry = self.rom.bytes(bank, a, 3)
        bank, b = self.far(P_LISTS, group)
        return under, group, entry, self.rom.bytes(bank, b + 8 * entry, 8)

    def metatiles(self, tileset):
        """128 metatiles as lists of 32 pixel rows."""
        if tileset not in self.tilesets:
            gfx, _ = huffman(self.rom, *self.far(P_TILES, tileset))
            # Levels run with BGP = $1B, which reverses the four shades.
            tiles = [[[3 - c for c in row] for row in tile(gfx, i)] for i in range(0, len(gfx), 16)]
            tiles += [[[3] * 8] * 8] * (256 - len(tiles))
            a = self.rom.be16(BANK, P_METATILES) + 6 * tileset
            base, bank = self.rom.le16(BANK, a), self.rom.u8(BANK, a + 2)
            blocks = []
            for m in range(128):
                # The 16 tiles of a metatile are 256 bytes apart, row by row.
                t = [tiles[self.rom.u8(bank, (base + m + 0x100 * k - 0x4000) % 0x4000 + 0x4000)] for k in range(16)]
                blocks.append([b"".join(bytes(t[r * 4 + c][y]) for c in range(4)) for r in range(4) for y in range(8)])
            self.tilesets[tileset] = blocks
        return self.tilesets[tileset]


def describe(record, x, y, default_y, stars):
    """Turn an 8-byte object record into something readable. Offsets are in 2-pixel steps."""
    def at(v, dy=0):
        return [x + (v >> 4) * 2, y + ((v & 15) * 2 or dy)]
    if record[0] == 0:
        n = min(record[1], 6)
        return {"kind": "stars" if stars else "bananas", "positions": [at(v) for v in record[2:2 + n]]}
    return {"kind": "actor", "type": record[0], "name": ACTORS.get(str(record[0])), "position": at(record[1], default_y),
            "params": list(record[2:])}


def draw(cells, w, h, blocks):
    c = Canvas(w * 32, h * 32)
    for r in range(h):
        row = [blocks[m] for m in cells[r * w:r * w + w]]
        for y in range(32):
            c.px[r * 32 + y] = bytearray(b"".join(b[y] for b in row))
    return c


def room(t, h, is_level, out, name, extra):
    map_id, tileset, world, flags = h[0], h[1], h[2], h[3]
    bank, a, w, hgt, cells = t.map(map_id)
    default_y = t.rom.u8(DEFAULT_Y[0], DEFAULT_Y[1] + tileset)
    objects = []
    for i, c in enumerate(cells):
        if c & 0x80:
            under, group, entry, rec = t.object(P_LEVEL_SETS if is_level else P_ROOM_SETS, world, c & 0x7F)
            cells[i] = under & 0x7F
            col, row = i % w, i // w
            objects.append({"id": c & 0x7F, "cell": [col, row], "list": group, "entry": entry,
                            **describe(rec, col * 32, row * 32, default_y, not is_level and h[7] == 1)})
    info = {
        **extra, "map": map_id, "map_address": f"{bank:02x}:{a:04x}", "width": w, "height": hgt,
        "tileset": tileset, "tileset_name": TILESET_NAMES[tileset], "object_set": world,
        "flags": f"{flags:02x}", "music": h[4], "water_row": None if h[5] == 0xFF else h[5],
        ("water_motion" if flags & 0x40 else "wind"): None if h[6] == 0xFF else h[6],
        "metatiles": [bytes(cells[r * w:r * w + w]).hex(" ") for r in range(hgt)], "objects": objects,
    }
    draw(cells, w, hgt, t.metatiles(tileset)).save(out / (name + ".png"))
    save_json(info, out / (name + ".json"))
    return 2


def extract(rom, out):
    t, files, parents = Tables(rom), 0, {}
    for i in range(LEVELS):
        a, h = t.header(P_LEVELS, i, 20)
        for slot, r in enumerate(h[17:20]):
            if r != 0xFF:
                parents.setdefault(r & 0x7F, []).append((i, slot))
        extra = {"kind": "level", "id": i, "name": LEVEL_NAMES[i], "header": f"{BANK:02x}:{a:04x}",
                 "start": list(h[7:9]), "halfway": list(h[9:11]),
                 "exits": [list(h[11 + 2 * s:13 + 2 * s]) for s in range(3) if h[17 + s] != 0xFF],
                 "rooms": [r & 0x7F for r in h[17:20] if r != 0xFF]}
        files += room(t, h, True, out / "levels", f"{i:02x}_{slug(LEVEL_NAMES[i])}", extra)
    addrs = [t.far(P_MAPS, t.header(P_ROOMS, i, 12)[1][0]) for i in range(ROOMS)]
    for i in range(ROOMS):
        a, h = t.header(P_ROOMS, i, 12)
        kind = "warp" if h[7] == 3 else "bonus"
        users = parents.get(i, [])
        if users:
            name = f"{i:02x}_{kind}_{slug(LEVEL_NAMES[users[0][0]])}"
        elif any(addrs[p] == addrs[i] for p in parents):
            name = f"{i:02x}_unused_placeholder"  # shares another room's map
        else:
            name = f"{i:02x}_unused_{kind}"
        extra = {"kind": kind, "id": i, "unused": not users, "header": f"{BANK:02x}:{a:04x}",
                 "entered_from": [LEVEL_NAMES[p] for p, _ in users], "stage_type": STAGE_TYPES[h[7]],
                 # Both counters are BCD.
                 "seconds": int(f"{h[8]:02x}"), "goal": int(f"{h[9]:02x}"), "start": list(h[10:12])}
        files += room(t, h, False, out / "rooms", name, extra)
    return files
