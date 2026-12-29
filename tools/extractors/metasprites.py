"""Metasprites: every animation frame of the Kongs, enemies and objects (docs/sprites.md).

For each set this writes one transparent PNG per frame, a sheet of all frames
aligned on their common origin, and a JSON file with the sprite layout, tile
addresses and the animation scripts that show the set. Sets and frames the game
never shows have "unused" in their name.
"""
from .common import CLEAR, Canvas, save_json, tile

DESCRIPTION = "composed sprites of all characters, enemies and objects (PNG + JSON)"

SETS = (0x06, 0x4001)       # far pointers: bank, big-endian address
SET_COUNT = 137
CHARACTERS = (0x02, 0x4001)  # per character: state handlers, animation scripts
PALETTE = {1: 3, 2: 2, 3: 1}  # OBP0 = $6c, set at 00:379b
KONG_LETTERS = 0x35         # four 16x16 letters stored as one frame
LETTER_STEPS = (0x00, 0x1F91)  # Y, X steps used for them and for other 16x16 items
SHEET_COLUMNS = 8

SET_NAMES = ("krook klampon flitter klomp cat_o9_tails cat_o9_tails cat_o9_tails cat_o9_tails_spin "
             "cart_kremling k_rool_blunderbuss klinger klobber_walk klobber_barrel kannon "
             "kannon_hurt k_rool k_rool_blunderbuss kleaver king_zing krow kongs_floating "
             "kruncha_walk kruncha_angry kruncha_hurt neek puftup_swim puftup_inflate "
             "treasure_chest flotsam krockhead zinger click_clack_walk click_clack_flipped spiny "
             "dixie_walk dixie_run dixie_idle dixie_helicopter dixie_jump dixie_turn dixie_climb "
             "dixie_climb_turn dixie_roll dixie_hang dixie_duck dixie_swim mini_necky lockjaw_swim "
             "lockjaw_bite shuri dixie_spin dixie_die klinger_fall kong_letters banana_coin "
             "kremkoin dk_coin unused_coin banana_bunch extra_life_balloon smoke_puff "
             "barrel_cannon tnt_barrel dixie_pick_up dixie_carry dixie_throw dixie_carry_idle "
             "explosion hook dixie_hook hot_air_balloon diddy_walk diddy_duck diddy_climb "
             "diddy_climb_turn diddy_cartwheel diddy_hook diddy_pick_up diddy_carry diddy_throw "
             "diddy_spin diddy_die diddy_swim rambi_run rambi_idle rambi_jump dixie_swim_turn "
             "diddy_swim_turn diddy_turn diddy_run diddy_carry_idle diddy_idle diddy_hang "
             "squitter_run squitter_jump squawks diddy_jump enguarde skull_cart squitter_web "
             "squawks_egg krook_hook ghost_rope water_splash wrinkly_kong funky_kong barrel crate "
             "tire bonus_barrel star_barrel doorway symbol_barrels dk_barrel no_animal_sign "
             "animal_barrels kongs_honey_wall cannon_and_cannonballs rattly diddy_cart dixie_cart "
             "falling_figure mario yoshi unused_debris klubba big_coins donkey_kong chequered_flag "
             "krow_egg krow_egg_shards screech track_gate clapper_idle clapper_blow rambi_charge "
             "sinking_ship").split()
# Sets that share another set's data, and sets and frames that nothing selects.
ALIASES = {0x04: 0x06, 0x05: 0x06, 0x09: 0x10}
UNUSED_SETS = {0x39, 0x7C}
UNUSED_FRAMES = {
    0x25: [1], 0x26: [0, 1, 12], 0x27: [0, 2], 0x29: [1], 0x2A: [0, 3], 0x3E: [4], 0x45: [0],
    0x4A: [1], 0x4B: [0], 0x4C: [0], 0x4D: [1, 3], 0x4F: [1, 4, 7], 0x53: [13], 0x58: [1],
    0x59: [8], 0x61: [14], 0x6A: [4], 0x70: [2], 0x75: [2, 3]}
CHARACTER_NAMES = "diddy dixie rambi squawks enguarde squitter rattly cart".split()

# Animation scripts started by object code (ld bc, script).
OBJECT_SCRIPTS = {
    0x03: ("4241 4357 44df 44e3 44f0 45ad 45e1 4658 466a 46b1 46c3 4758 475c 4777 48f7 491b 492a "
           "493e 4ac0 4ac4 4aca 4b2d 4ba7 4c10 4c73 4cd6 4cf1 4d19 4d35 4d42 4d56 4dcc 4dd3 4ddf "
           "4e08 4ef4 4f00 4f0c 50bd 50cf 50e1 5100 518d 52cc 52d1 52da 539e 53a9 5429 542d 54a1 "
           "54a5 55cd 55d1 55d5 56d7 579c 57e2 57e6 581a 5857 58c9 58d6 597c 5a3d 5a41 5afa 5b8a "
           "5c08 5c1e 5c57 5cbe 5de1 5e50 5f72 5f82 5ff1 6068 60bb 6154 65d6 672d 6738 673c 6773 "
           "677d 6909 691b 6927 6938 6944 6958 6999 69a5 6a00 6a0c 6a18 6a7c 6a88 6ac1 6acd 6b26 "
           "6b32 6ba2 6baf 6c45 6c55 6c70 6cd4 6ce2 6ced 6dea 6df5 6e01 6edb 6ee3 6f05 6f25 6f30 "
           "6f6f 6f7a 701c 702f 708c 7099 709d 7120 7145"),
    0x05: ("680b 69d3 69ea 69f0 69fa 69ff 6a0b 6a3d 6a41 6cc1 6ccc 6f58 71c3 71d6 71f9 7206 722c "
           "7242 724a 7281 7446 744f 7467 7508 7519 7528 756a 758e")}
# Script commands: name, argument bytes. Two interpreters read them: objects at
# 00:1a60 and the player at 00:1294. Bytes below $80 show frame n >> 2 for (n & 3) + 3 ticks.
COMMON = {
    0x80: ("jump", 2), 0x81: ("set", 1), 0x82: ("speed_xy", 2), 0x83: ("loop", 2),
    0x84: ("loop_count", 1), 0x90: ("turn", 0), 0x91: ("speed_x", 1), 0x93: ("jump_if", 3),
    0x95: ("hold", 0), 0x97: ("speed_y", 1), 0x9C: ("wait", 1)}
OBJECT_OPS = {**COMMON, 0x85: ("variable", 1), 0x88: ("nothing", 0), 0x96: ("remove", 0),
              0x98: ("timer", 1), 0x99: ("skip_if_timer", 0), 0x9A: ("extra_life", 0),
              0x9E: ("clear_flag", 0), 0x9F: ("sound", 2)}
PLAYER_OPS = {**COMMON, 0x85: ("state", 1), 0x86: ("hold_and_flag", 0), 0x87: ("wait_floor", 1),
              0x88: ("target_y", 1), 0x89: ("target_x", 1), 0x92: ("late_speed_y", 2),
              0x94: ("wait_jump", 1), 0x96: ("hold", 0), 0x9B: ("visible", 1), 0x9D: ("variable", 1)}
ENDS = {"jump", "hold", "remove", "state", "hold_and_flag", "visible"}


def signed(v):
    return v - 256 if v > 127 else v


def read_set(rom, number):
    """Decode a set: count, count * (sprites, tile pointer), then Y, X steps for each sprite."""
    p = SETS[1] + 3 * number
    bank, addr = rom.u8(SETS[0], p), rom.be16(SETS[0], p + 1)
    count = rom.u8(bank, addr)
    layout = addr + 1 + 3 * count
    frames = []
    for i in range(count):
        info = addr + 1 + 3 * i
        sprites, pointer = rom.u8(bank, info), rom.be16(bank, info + 1)
        tiles = (pointer >> 11, (pointer & 0x7FF) * 0x20)
        x = y = 0
        parts = []
        for s in range(sprites):
            y += signed(rom.u8(bank, layout))
            x += signed(rom.u8(bank, layout + 1))
            parts.append((x, y, s))
            layout += 2
        frames.append({"tiles": tiles, "parts": parts})
    return bank, addr, layout, frames


def split_letters(rom, frame):
    """The KONG letters hold 8 sprites without steps; one letter is drawn from two of them."""
    out = []
    for letter in range(4):
        x = y = 0
        parts = []
        for s in range(2):
            y += signed(rom.u8(LETTER_STEPS[0], LETTER_STEPS[1] + 2 * s))
            x += signed(rom.u8(LETTER_STEPS[0], LETTER_STEPS[1] + 2 * s + 1))
            parts.append((x, y, 2 * letter + s))
        out.append({"tiles": frame["tiles"], "parts": parts})
    return out


def bounds(frames):
    xs = [p[0] for f in frames for p in f["parts"]]
    ys = [p[1] for f in frames for p in f["parts"]]
    return min(xs), min(ys), max(xs) + 8, max(ys) + 16


def draw(rom, canvas, frame, ox, oy):
    """Draw a frame with its origin at ox, oy. Of overlapping sprites the hardware shows the one
    further left, and at equal X the later one, because the OAM buffer is filled from the end."""
    bank, addr = frame["tiles"]
    for x, y, s in sorted(frame["parts"], key=lambda p: (-p[0], p[2])):
        data = rom.bytes(bank, addr + 32 * s, 32)
        for half in range(2):
            rows = [[PALETTE.get(c, 0) for c in row] for row in tile(data, 16 * half)]
            canvas.tile(rows, ox + x, oy + y + 8 * half, zero_clear=True)


def read_script(rom, bank, start, ops, scripts):
    """Decode a script and everything it jumps to into scripts[(bank, address)]."""
    if (bank, start) in scripts:
        return
    steps = scripts[bank, start] = []
    a = start
    while 0x4000 <= a < 0x8000:
        code = rom.u8(bank, a)
        a += 1
        if code < 0x80:
            steps.append({"frame": code >> 2, "ticks": (code & 3) + 3})
            continue
        if code not in ops:
            steps.append({"unknown": f"${code:02x}"})
            return
        name, size = ops[code]
        step = {"op": name}
        if name in ("jump", "loop", "jump_if"):
            target = rom.be16(bank, a + size - 2)
            step["to"] = f"{bank:02x}:{target:04x}"
            if name == "jump_if":
                step["condition"] = rom.u8(bank, a)
            if not start <= target < a:
                read_script(rom, bank, target, ops, scripts)
        elif size:
            args = list(rom.bytes(bank, a, size))
            step["args"] = args if name in ("set", "wait", "loop_count") else [signed(v) for v in args]
        steps.append(step)
        a += size
        if name in ENDS:
            return


def animations(rom):
    scripts, users = {}, {}
    for bank, text in OBJECT_SCRIPTS.items():
        for a in text.split():
            read_script(rom, bank, int(a, 16), OBJECT_OPS, scripts)
    bank, table = CHARACTERS
    for c, name in enumerate(CHARACTER_NAMES):
        handlers, states = rom.be16(bank, table + 4 * c), rom.be16(bank, table + 4 * c + 2)
        for s in range((states - handlers) // 2):  # both tables have one entry per state
            a = rom.be16(bank, states + 2 * s)
            if a:
                read_script(rom, bank, a, PLAYER_OPS, scripts)
                users.setdefault((bank, a), []).append(f"{name} state ${s:02x}")
    out = {}
    for (b, a), steps in sorted(scripts.items()):
        out[f"{b:02x}:{a:04x}"] = {"used_by": users.get((b, a), []), "steps": steps}
    return out


def extract(rom, out):
    scripts = animations(rom)
    files = 0
    index = []
    for number in range(SET_COUNT):
        name = f"{number:02x}_{SET_NAMES[number]}"
        if number in ALIASES:
            index.append({"set": number, "name": SET_NAMES[number], "same_as": ALIASES[number],
                          "unused": True})
            continue
        if number in UNUSED_SETS and "unused" not in name:
            name += "_unused"
        bank, addr, end, frames = read_set(rom, number)
        if number == KONG_LETTERS:
            frames = split_letters(rom, frames[0])
        x0, y0, x1, y1 = bounds(frames)
        w, h = x1 - x0, y1 - y0
        columns = min(SHEET_COLUMNS, len(frames))
        sheet = Canvas(columns * w, (len(frames) + columns - 1) // columns * h)
        listing = []
        for i, frame in enumerate(frames):
            fx0, fy0, fx1, fy1 = bounds([frame])
            unused = number in UNUSED_SETS or i in UNUSED_FRAMES.get(number, ())
            file = f"frame_{i:02d}{'_unused' if unused else ''}.png"
            c = Canvas(fx1 - fx0, fy1 - fy0, CLEAR)
            draw(rom, c, frame, -fx0, -fy0)
            c.save(out / name / file)
            draw(rom, sheet, frame, i % columns * w - x0, i // columns * h - y0)
            tb, ta = frame["tiles"]
            listing.append({
                "file": file, "unused": unused, "width": fx1 - fx0, "height": fy1 - fy0,
                "origin": [-fx0, -fy0], "tiles": f"{tb:02x}:{ta:04x}",
                "sprites": [{"x": x, "y": y, "tiles": f"{tb:02x}:{ta + 32 * s:04x}"}
                            for x, y, s in frame["parts"]]})
            files += 1
        sheet.save(out / name / "sheet.png")
        used = [k for k, v in scripts.items()
                if any(s.get("op") == "set" and s["args"][0] == number for s in v["steps"])]
        info = {"set": number, "name": SET_NAMES[number], "unused": number in UNUSED_SETS,
                "address": f"{bank:02x}:{addr:04x}", "end": f"{bank:02x}:{end:04x}",
                "sheet": {"cell": [w, h], "columns": columns, "origin": [-x0, -y0]},
                "scripts": used, "frames": listing}
        save_json(info, out / name / "set.json")
        files += 2
        index.append({"set": number, "name": SET_NAMES[number], "folder": name, "frames": len(frames),
                      "unused": number in UNUSED_SETS,
                      "unused_frames": UNUSED_FRAMES.get(number, [])})
    save_json(index, out / "index.json")
    save_json(scripts, out / "animations.json")
    return files + 2
