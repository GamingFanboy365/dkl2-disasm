"""Object types, spawn records and object animation scripts (see docs/objects.md)."""
import csv
import json

DESCRIPTION = "object types with handlers and sprite sets, spawn records, animation scripts (JSON, CSV)"

TYPES = (0x1F, 0x4001, 0x61)     # 4 bytes each: sprite memory class, init index, update index, unused
INIT, UPDATE = 0x4001, 0x411B    # bank 3: bank, handler (big endian)
SETS = (0x10, 0x4955, 0x27)      # spawn record sets: bank, pointer (big endian)
SETS_END = 0x6588                # end of the last set's object records

# id: (name, first animation scripts as bank:address, meaning of spawn bytes 2 and up)
WALK = ("flip", "turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends", "left", "right")
FLY_Y = ("flip", "0 patrols the Y range, 1 broken rope mode (never placed)", "top", "bottom", "speed up", "speed down")
TIMER = ("duration in units of 64 frames",)
OBJECTS = {
    0x00: ("Banana formation", (), ("count", "offsets")),
    0x01: ("Neek", ("03:6987",), WALK),
    0x02: ("Klinger", ("03:708c",), FLY_Y),
    0x03: ("Kruncha", ("03:7103",), WALK),
    0x04: ("Spiny", ("03:6a6a",), WALK),
    0x05: ("Klomp", ("03:6aaf",), WALK),
    0x06: ("Rival coaster car", ("03:4ac0",), ()),
    0x07: ("Flitter (vertical)", ("03:6b19",), FLY_Y),
    0x08: ("KONG letter", ("03:6602",), ("letter 0-3",)),
    0x09: ("Coin", ("03:672d",), ("0 Banana Coin, 1 Kremkoin, 2 DK Coin",)),
    0x0A: ("DK Coin", ("03:672d",), ("always 2",)),
    0x0B: ("Banana bunch", ("03:65d6",), ()),
    0x0C: ("Red balloon", ("03:6773",), ()),
    0x0D: ("Barrel cannon", (), ("mode: bits 0-1 movement, 2-4 aiming, 7 hidden", "launch strength",
                                        "range: left or up, right or down", "directions: at rest, firing",
                                        "speed or first swing step", "0 = fires at any time, else at stops")),
    0x0E: ("TNT barrel", ("03:60b8",), ()),
    0x0F: ("Hook", ("03:5b8a",), ("bit 7 invisible",)),
    0x10: ("Hot-air balloon", ("03:5afa",), ()),
    0x11: ("Level target", ("03:5a3d",), ()),
    0x12: ("Klampon", ("03:69ee",), WALK),
    0x13: ("Flitter (horizontal)", ("03:6b14",), WALK),
    0x14: ("Zinger (vertical)", ("03:6b95",), FLY_Y),
    0x15: ("Zinger (horizontal)", ("03:6b90",), WALK),
    0x16: ("Flotsam", ("03:6f5f",), WALK),
    0x17: ("Kaboing", ("03:701c",), ("flip", "1 = turns before each jump", "jump speed", "X speed")),
    0x18: ("Bonus barrel", ("03:6154",), ("bonus exit", "$80 = invisible")),
    0x19: ("Star barrel", ("03:58c9",), ("1 = player continues facing left",)),
    0x1A: ("Doorway", ("03:579c",), ("0 invisible and open, 1 breakable wall, 2 only a picture once opened", "exit, 3 = leave")),
    0x1B: ("Invincibility barrel", ("03:581a",), ()),
    0x1C: ("DK barrel", ("03:5857",), ()),
    0x1D: ("Animal barrel", ("03:597b",), ("character 2-6",)),
    0x1E: ("No-animal sign", ("03:56d7",), ("flip", "reward id, $ff none", "reward parameter", "animal, 0 = any")),
    0x1F: ("Krockhead", ("03:55cd",), ("0 stays, 1 bobs, 2 up while the timer runs",)),
    0x20: ("Krockhead (springy)", ("03:55d1",), ()),
    0x21: ("Squawks's egg", ("03:518d",), ()),
    0x22: ("Squitter's web", ("03:52cc",), ()),
    0x23: ("Krook's hook", ("03:539e",), ()),
    0x24: ("Klobber", ("03:50bd",), ()),
    0x25: ("Krook (walking)", ("03:4edf",), WALK),
    0x26: ("Barrel", ("03:608d",), ()),
    0x27: ("Crate", ("03:5d18",), ()),
    0x28: ("Rolling barrel", ("03:608d",), ()),
    0x29: ("Krook (standing)", ("03:4e08",), ("flip",)),
    0x2A: ("Splash", ("03:5100",), ()),
    0x2B: ("Click-Clack", ("03:6909",), WALK),
    0x2C: ("Funky Kong (shop)", ("03:4d19",), ()),
    0x2D: ("Wrinkly Kong", ("03:4cf1",), ()),
    0x2E: ("Kannon", ("03:4dcc",), ("flip", "0 cannonballs, 1 barrels", "delay")),
    0x2F: ("Fired barrel", ("03:5ff1",), ("flip", "X speed")),
    0x30: ("File cursor", ("03:4cd6",), ()),
    0x31: ("Ghost rope", ("03:4c73",), ("phase",)),
    0x32: ("Lockjaw", ("03:6dda",), WALK),
    0x33: ("Shuri", ("03:6cd4",), ()),
    0x34: ("Mini-Necky", ("03:6c45",), ("flip", "dive: 0 when the player is near, 1 after a delay, 2 both")),
    0x35: ("Puftup (horizontal)", ("03:6ef5",), WALK),
    0x36: ("Puftup (vertical)", ("03:6edb",), FLY_Y),
    0x37: ("Puftup (still)", ("03:6edb", "03:6f05"), ("flip", "0 inflates and deflates")),
    0x38: ("Zinger (circling)", ("03:6b95",), ("flip", "start angle", "end angle", "step", "radius")),
    0x39: ("Chest", ("03:5f82",), ("extra hits", "reward id", "reward parameter")),
    0x3A: ("Cannonball", ("03:5de1",), ()),
    0x3B: ("Bonus cannon", ("03:5e50",), ("bonus exit", "nonzero = invisible")),
    0x3C: ("Krockhead barrel", ("03:54a1",), TIMER),
    0x3D: ("Cast screen character", ("03:4d35",), ()),
    0x3E: ("Puff", ("03:4d42",), ()),
    0x3F: ("Falling figure (K. Rool Duel ending)", ("03:4d56",), ()),
    0x40: ("Kong in the coaster car", (), ()),
    0x41: ("Coaster car", ("03:4ba7",), ()),
    0x42: ("Rival coaster rider", ("03:4b2d",), ()),
    0x43: ("King K. Rool", ("05:6a3d",), ()),
    0x44: ("Krow", ("05:6cc1",), ()),
    0x45: ("King Zing", ("05:7446",), ()),
    0x46: ("Kleaver", ("05:71c3",), ()),
    0x47: ("Klubba", ("03:493e",), ()),
    0x48: ("Ranking figure", ("03:491b", "03:492a", "03:4cd6"), ("0 Mario, 1 Yoshi, 2 Diddy",)),
    0x49: ("Fired cannonball", ("03:5de1",), ("flip", "X speed")),
    0x4A: ("Rival counter", ("03:48f7",), ()),
    0x4B: ("Race DK Coin", ("03:672d",), ("always 2",)),
    0x4C: ("Track barrel", ("03:57e2", "03:57e6"), ("0 check mark, 1 cross",)),
    0x4D: ("Track gate", ("03:4758",), ("0 or 1: which switch state opens it",)),
    0x4E: ("Krow's egg", ("03:44df",), ("0 beside Krow, 1 and 2 falling",)),
    0x4F: ("Krow's egg (climb)", ("03:44e3",), ()),
    0x50: ("Egg to throw", ("03:458d",), ()),
    0x51: ("Lost partner", ("03:46c3", "03:46b1"), ()),
    0x52: ("Clapper", ("03:4658",), TIMER),
    0x53: ("Bonus prize coin", ("03:672d",), ("0 Banana Coin, 1 Kremkoin",)),
    0x54: ("Bonus prize DK Coin", ("03:672d",), ("always 2",)),
    0x55: ("Light barrel", ("03:5429",), TIMER),
    0x56: ("Kleaver's fireball", ("03:5c57",), ("flip", "X speed")),
    0x57: ("Fireball with cannonball", ("03:5c08",), ()),
    0x58: ("Launched cannonball", ("03:5de1",), ()),
    0x59: ("King Zing's Zinger", ("03:45e1",), ()),
    0x5A: ("Krow's Mini-Necky", ("03:45ad",), ("flip",)),
    0x5B: ("Donkey Kong (tied up)", ("05:7508",), ()),
    0x5C: ("Donkey Kong (on a rope)", ("05:756a",), ()),
    0x5D: ("Empty type (never spawned)", (), ()),
    0x5E: ("Bouncing cannonball", ("03:5cbe",), ("flip", "bounce speed")),
    0x5F: ("Screech", ("03:4357",), ()),
    0x60: ("Sinking isle", ("03:4241",), ()),
}

# Animation script commands: argument count, and which of them end a script
ARGS = {0x80: 2, 0x81: 1, 0x82: 2, 0x83: 2, 0x84: 1, 0x85: 1, 0x90: 0, 0x91: 1, 0x93: 3, 0x95: 0,
        0x96: 0, 0x97: 1, 0x98: 1, 0x99: 0, 0x9A: 0, 0x9C: 1, 0x9E: 0, 0x9F: 2}
WORDS = {0x80: "jump", 0x81: "sprite_set", 0x82: "target_speed", 0x83: "loop", 0x84: "loop_count",
         0x85: "state", 0x90: "turn", 0x91: "x_speed", 0x93: "jump_if", 0x95: "stop", 0x96: "remove",
         0x97: "y_speed", 0x98: "timer", 0x99: "skip_unless_timer_0", 0x9A: "extra_life", 0x9C: "wait",
         0x9E: "no_floor", 0x9F: "sound"}
# Sprite sets that a handler picks instead of a script
FIXED_SETS = {0x08: [0x35], 0x09: [0x36, 0x37, 0x38], 0x0A: [0x38], 0x0D: [0x3D], 0x1D: [0x73],
              0x40: [0x77, 0x78], 0x4B: [0x38], 0x53: [0x36, 0x37], 0x54: [0x38]}


def script(rom, bank, addr):
    """Decode one script up to its jump, stop or remove command."""
    out = []
    while True:
        op = rom.u8(bank, addr)
        addr += 1
        if op < 0x80:
            out.append({"frame": op >> 2, "wait": (op & 3) + 3})
            continue
        n = ARGS.get(op)
        if n is None:        # the interpreter skips unknown commands
            continue
        args = rom.bytes(bank, addr, n)
        addr += n
        step = {"do": WORDS[op]}
        if op in (0x80, 0x83):
            step["to"] = f"{args[0] << 8 | args[1]:04x}"
        elif op == 0x93:
            step["when"] = {2: "timer 0", 3: "timer running"}.get(args[0], "always")
            step["to"] = f"{args[1] << 8 | args[2]:04x}"
        elif op == 0x9C:
            step["frames"] = (args[0] & 3) + 3
        elif op in (0x82, 0x91, 0x97):
            step["speed"] = [v - 256 if v > 127 else v for v in args]
        elif n:
            step["value"] = args[0] if n == 1 else list(args)
        out.append(step)
        if op in (0x80, 0x95, 0x96):
            return out


def handler(rom, table, index):
    o = table + 3 * index
    return f"{rom.u8(3, o):02x}:{rom.be16(3, o + 1):04x}"


def spawn_records(rom):
    """All 8-byte spawn records, grouped as in the ROM."""
    bank, table, count = SETS
    starts = [rom.be16(bank, table + 3 * i + 1) for i in range(count)] + [SETS_END]
    for s in range(count):
        for i, a in enumerate(range(starts[s], starts[s + 1], 8)):
            r = rom.bytes(bank, a, 8)
            yield {"set": s, "index": i, "address": f"{bank:02x}:{a:04x}", "id": r[0],
                   "name": OBJECTS[r[0]][0],
                   # bananas use the offset byte differently: the count is in byte 1
                   "offset": None if not r[0] else [(r[1] >> 4) * 2, (r[1] & 15) * 2],
                   "bytes": list(r[1:] if not r[0] else r[2:])}


def extract(rom, out):
    out.mkdir(parents=True, exist_ok=True)
    records = list(spawn_records(rom))
    in_sets = {}
    for r in records:
        in_sets[r["id"]] = in_sets.get(r["id"], 0) + 1

    types, scripts = [], {}
    bank, table, count = TYPES
    for i in range(count):
        name, starts, params = OBJECTS[i]
        size, init, update, _ = rom.bytes(bank, table + 4 * i, 4)
        sets = list(FIXED_SETS.get(i, ()))
        for a in starts:
            b, p = (int(x, 16) for x in a.split(":"))
            if i == 0x08:      # hidden or fixed frame, the handler does the rest
                break
            scripts[a] = script(rom, b, p)
            sets += [s["value"] for s in scripts[a] if s.get("do") == "sprite_set" and s["value"] not in sets]
        types.append({"id": i, "name": name, "sprite_memory": size, "init_index": init, "update_index": update,
                      "init": handler(rom, INIT, init), "update": handler(rom, UPDATE, update),
                      "sprite_sets": sets, "animation": list(starts), "parameters": list(params),
                      "spawn_records": in_sets.get(i, 0)})

    for fname, data in (("types.json", types), ("spawn_records.json", records), ("animations.json", scripts)):
        (out / fname).write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    with open(out / "types.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "name", "init", "update", "sprite_sets", "sprite_memory", "spawn_records", "parameters"])
        for t in types:
            w.writerow([f"{t['id']:02x}", t["name"], t["init"], t["update"],
                        " ".join(f"{s:02x}" for s in t["sprite_sets"]), t["sprite_memory"],
                        t["spawn_records"], "; ".join(t["parameters"])])
    with open(out / "spawn_records.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["set", "index", "address", "id", "name", "offset_x", "offset_y", "bytes"])
        for r in records:
            w.writerow([f"{r['set']:02x}", r["index"], r["address"], f"{r['id']:02x}", r["name"],
                        *(r["offset"] or ("", "")), " ".join(f"{b:02x}" for b in r["bytes"])])
    return 5
