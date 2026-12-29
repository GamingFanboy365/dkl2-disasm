#!/usr/bin/env python3
"""Generate RGBDS source for Donkey Kong Land 2 from baserom.gb + config/.

    python3 tools/disasm.py [--rom baserom.gb] [--out asm] [--check]

Code is found by recursive descent from config/entries.txt, following calls and
jumps and tracking the MBC1 bank through `ld a, N / ld [$2000], a`.
Everything else is described by config/regions.txt. Bytes that neither pass
claims are emitted as `db` blocks marked UNKNOWN and counted as not done.
"""
import argparse
import bisect
import collections
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sm83 import decode  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZE, BANK = 0x80000, 0x4000
# Region kinds. The value says whether a region counts as "identified".
KINDS = {"data", "farptrs", "ptrs", "ptrs_be", "words", "gfx", "tilemap", "packed", "text",
         "music", "header", "unused", "leftover", "code"}


def off(b, a):
    return a if a < BANK else b * BANK + a - BANK


def loc(o):
    return (0, o) if o < BANK else (o // BANK, o % BANK + BANK)


def lines(name):
    """Yield (where, fields, comment) from config/NAME.txt or config/NAME/*.txt."""
    base = os.path.join(ROOT, "config", name)
    files = [base + ".txt"] if os.path.exists(base + ".txt") else sorted(glob.glob(base + "/*.txt"))
    for path in files:
        for n, raw in enumerate(open(path, encoding="utf-8"), 1):
            body, _, note = raw.rstrip("\n").partition(";")
            if body.strip():
                yield f"{os.path.relpath(path, ROOT)}:{n}", body.split(), note.strip()


def baddr(t):
    b, a = t.split(":")
    b, a = int(b, 16), int(a, 16)
    if a < BANK and b or a >= BANK and not b or not 0 <= a < 0x8000 or b > 31:
        raise ValueError(f"bad bank:address {t}")
    return b, a


class Project:
    def __init__(s, rom):
        s.rom = rom
        s.sym, s.note, s.ram, s.ramnote, s.hw = {}, {}, {}, {}, {}
        s.code, s.kind, s.regions = {}, [None] * SIZE, []
        s.refs, s.ibank, s.problems = collections.defaultdict(set), {}, []
        s.targets, s.farbank = {}, {}
        s.load()

    def load(s):
        names = set()
        for n, f, note in lines("symbols"):
            o = off(*baddr(f[0]))
            if o in s.sym:
                s.problems.append(f"{n}: duplicate address {f[0]} ({s.sym[o]}), skipped")
                continue
            if f[1][0] != ".":  # local names only have to be unique inside their parent
                if f[1] in names:
                    s.problems.append(f"{n}: duplicate name {f[1]}, skipped")
                    continue
                names.add(f[1])
            s.sym[o] = f[1]
            if note:
                s.note[o] = note
        for n, f, note in lines("ram"):
            a = int(f[0], 16)
            if a in s.ram or f[1] in s.ram.values():
                s.problems.append(f"{n}: duplicate RAM entry {f[0]} {f[1]}, skipped")
                continue
            s.ram[a] = f[1]
            s.ramnote[a] = note
        for n, f, note in lines("hardware"):
            s.hw[int(f[0], 16)] = f[1]
        for n, f, note in lines("regions"):
            b, a = baddr(f[0])
            e, k = int(f[1], 16), f[2]
            if not (k in KINDS or re.fullmatch(r"rows[1-9][0-9]?", k)) or not a < e <= (0x8000 if b else BANK):
                s.problems.append(f"{n}: bad region, skipped")
                continue
            r = (off(b, a), off(b, a) + e - a, k, f[3] if len(f) > 3 else None, note)
            if any(s.kind[r[0]:r[1]]):
                s.problems.append(f"{n}: overlaps another region, skipped")
                continue
            if r[3] and r[3] in names and s.sym.get(r[0]) != r[3]:
                s.problems.append(f"{n}: duplicate name {r[3]}, skipped")
                continue
            if r[3]:
                names.add(r[3])
            s.regions.append(r)
            s.kind[r[0]:r[1]] = [k] * (r[1] - r[0])
        s.regions.sort()
        s.entries = [(off(*baddr(f[0])), int(f[1], 16) if len(f) > 1 else None)
                     for _, f, _ in lines("entries")]
        for n, f, note in lines("banks"):
            s.farbank[off(*baddr(f[0]))] = int(f[1], 16)

    def reader(s, b):
        def rd(a):
            if a < BANK or b and a < 0x8000:
                return s.rom[off(b, a)]
        return rd

    def trace(s):
        owner = {}
        work = [(o, b) for o, b in reversed(s.entries)]
        while work:
            o, cur = work.pop()
            areg = None
            while True:
                if o in s.code:
                    break
                b, a = loc(o)
                if s.kind[o] not in (None, "code", "unused"):
                    s.problems.append(f"{b:02x}:{a:04x} code runs into {s.kind[o]} region")
                    break
                ins = decode(s.reader(b), a)
                if ins is None:
                    s.problems.append(f"{b:02x}:{a:04x} invalid opcode reached")
                    break
                clash = [x for x in range(o, o + ins.size) if x in owner]
                if clash:
                    s.problems.append(f"{b:02x}:{a:04x} overlaps instruction")
                    break
                s.code[o] = ins
                for x in range(o, o + ins.size):
                    owner[x] = o
                if b == 0 and o in s.farbank:
                    cur = s.farbank[o]
                # constant tracking of A for bank switches
                if ins.op == 0x3E:
                    areg = ins.val
                elif ins.op == 0xEA and 0x2000 <= ins.val < 0x4000:
                    cur = areg & 31 if areg is not None else None
                elif ins.op == 0xAF:
                    areg = 0
                elif ins.flow or ins.text.startswith(("ld a,", "pop af", "ldh a,", "inc a", "dec a",
                                                      "add a", "adc", "sub", "sbc", "and", "xor", "or ",
                                                      "cpl", "swap a", "srl a", "rl", "rr")):
                    areg = None
                if ins.kind in ("a16", "rel") and ins.flow or ins.flow == "rst":
                    t = ins.val
                    if t < 0x8000:
                        tb = b if b else cur
                        if t < BANK or tb:
                            to = off(tb or 0, t)
                            s.targets[o] = to
                            s.refs[to].add(o)
                            work.append((to, cur if b == 0 else b))
                        else:
                            s.problems.append(f"{b:02x}:{a:04x} unknown bank for target {t:04x}")
                if ins.flow in ("jp", "jr", "ret", "jphl") and not ins.cond:
                    break
                o += ins.size
        s.owner = owner

    # ---- naming ---------------------------------------------------------
    def basename(s, o):
        """The label at o without its parent. Local labels start with a dot."""
        if o in s.sym:
            return s.sym[o]
        b, a = loc(o)
        if o in s.code:
            called = any(s.code[r].flow in ("call", "rst") for r in s.refs[o])
            if called or not s.refs[o] or o in s.entryset:
                return f"Func_{b:02x}_{a:04x}"
            return f".l_{a:04x}"
        return f"Data_{b:02x}_{a:04x}"

    def scopes(s):
        """Find the global label each local label belongs to."""
        s.entryset = {e for e, _ in s.entries}
        s.parent, seen, cur, bank = {}, {}, None, None
        for o in sorted(s.emitted):
            if o // BANK != bank:
                bank, cur = o // BANK, None
            n = s.basename(o)
            if n[0] != ".":
                cur = o
                continue
            b, a = loc(o)
            if cur is None:
                sys.exit(f"{b:02x}:{a:04x} local label {n} has no parent")
            if (cur, n) in seen:
                s.problems.append(f"{b:02x}:{a:04x} duplicate local label {n} in {s.basename(cur)}")
                n = s.sym[o] = f"{n}_{a:04x}"
            seen[cur, n] = o
            s.parent[o] = cur

    def label(s, o, at=None):
        """Name of o as written at offset `at` (short form inside the same parent)."""
        n = s.basename(o)
        if n[0] != ".":
            return n
        return n if at is not None and s.scope(at) == s.parent[o] else s.basename(s.parent[o]) + n

    def scope(s, o):
        return s.globals[bisect.bisect_right(s.globals, o) - 1]

    def operand(s, o, ins):
        v = ins.val
        if ins.kind == "n8":
            return f"${v:02x}"
        if ins.kind == "e8":
            return str((v ^ 0x80) - 0x80)
        if ins.kind == "a8":
            v |= 0xFF00
            return s.hw.get(v) or s.ram.get(v) or f"$ff{v & 255:02x}"
        if o in s.targets:
            t = s.targets[o]
            return s.label(t, o) if t in s.emitted else f"${v:04x}"
        if v >= 0x8000:
            return s.hw.get(v) or s.ram.get(v) or f"${v:04x}"
        if ins.kind == "a16" and ins.op in (0xEA, 0x08):
            return "rROMB0" if v == 0x2000 else "rRAMG" if v == 0 else f"${v:04x}"
        b, _ = loc(o)
        if 0x150 <= v and (v < BANK or b):
            t = off(b, v)
            if t in s.emitted and (t in s.sym or t in s.code and s.refs[t]):
                return s.label(t, o)
        return f"${v:04x}"

    # ---- output ---------------------------------------------------------
    def emit(s, out):
        os.makedirs(out, exist_ok=True)
        rstart = {r[0]: r for r in s.regions}
        # Every address that will get a label: only instruction starts and data starts.
        s.emitted = set()
        for t in set(s.refs) | set(s.sym) | {e for e, _ in s.entries}:
            if s.owner.get(t, t) == t:
                s.emitted.add(t)
            else:
                b, a = loc(t)
                s.problems.append(f"{b:02x}:{a:04x} label falls inside an instruction")
        s.emitted |= set(rstart)
        for r in s.regions:
            if r[3]:
                s.sym.setdefault(r[0], r[3])
        s.scopes()
        s.globals = sorted(o for o in s.emitted if o not in s.parent)
        for b in range(32):
            with open(os.path.join(out, f"bank_{b:02x}.asm"), "w", encoding="utf-8") as f:
                f.write(f"; Bank ${b:02x} - generated by tools/disasm.py, do not edit.\n")
                sect = f'"Bank {b:02x}", ' + ("ROM0[$0000]" if b == 0 else f"ROMX[$4000], BANK[${b:x}]")
                f.write(f"SECTION {sect}\n")
                s.bank(f, b, rstart)
        with open(os.path.join(out, "main.asm"), "w") as f:
            f.write('; generated by tools/disasm.py\nINCLUDE "defs.inc"\n')
            f.writelines(f'INCLUDE "bank_{b:02x}.asm"\n' for b in range(32))
        with open(os.path.join(out, "defs.inc"), "w") as f:
            f.write("; generated by tools/disasm.py\nDEF rRAMG EQU $0000\nDEF rROMB0 EQU $2000\n")
            for a, n in sorted(list(s.hw.items()) + list(s.ram.items())):
                note = s.ramnote.get(a)
                f.write(f"DEF {n} EQU ${a:04x}" + (f" ; {note}" if note else "") + "\n")

    def head(s, f, o):
        b, a = loc(o)
        f.write("\n")
        if o in s.note:
            for part in s.note[o].split(" | "):
                f.write(f"; {part}\n")
        rs = sorted(s.refs.get(o, ()))
        far = [r for r in rs if s.code[r].flow in ("call", "rst")]
        if far:
            t = ", ".join("%02x:%04x" % loc(r) for r in far[:6])
            f.write(f"; called from {t}{' ...' if len(far) > 6 else ''}\n")
        n = s.basename(o)
        f.write(f"{n}{':' if n[0] == '.' else '::'} ; {b:02x}:{a:04x}\n")

    def bank(s, f, b, rstart):
        o, end = b * BANK, (b + 1) * BANK
        while o < end:
            if o in s.code:
                ins = s.code[o]
                if o in s.emitted:
                    s.head(f, o)
                t = ins.text.replace("{}", s.operand(o, ins)) if ins.kind else ins.text
                if ins.kind == "e8":
                    t = t.replace("+ -", "- ")
                # rgbasm may shrink or reject these, so they are spelled out
                if ins.op == 0x10:
                    t = "db $10, $00 ; stop"
                elif ins.op in (0xEA, 0xFA, 0x08) and ins.val >= 0xFF00:
                    t += " ; (long form)"
                f.write(f"\t{t}\n")
                if ins.flow in ("jp", "jr", "ret", "jphl") and not ins.cond:
                    f.write("\n")
                o += ins.size
                continue
            stop = o + 1
            k = s.kind[o]
            while stop < end and stop not in s.code and stop not in s.emitted and s.kind[stop] == k:
                stop += 1
            r = rstart.get(o)
            if o in s.emitted or k:
                s.head(f, o) if o in s.emitted else None
                if r:
                    f.write(f"; [{k}] {stop - o} bytes" + (f": {r[4]}" if r[4] else "") + "\n")
            if not k:
                f.write(f"; UNKNOWN {stop - o} bytes at {b:02x}:{loc(o)[1]:04x}\n")
            s.data(f, b, o, stop, k)
            o = stop

    def data(s, f, b, o, stop, k):
        d = s.rom
        if k in ("ptrs", "ptrs_be", "words") and (stop - o) % 2 == 0:
            for x in range(o, stop, 2):
                v = d[x] | d[x + 1] << 8 if k != "ptrs_be" else d[x] << 8 | d[x + 1]
                t = off(b, v) if 0x150 <= v < 0x8000 and (b or v < BANK) else None  # 0 is a null pointer
                name = s.label(t) if k != "words" and t in s.emitted else f"${v:04x}"
                f.write(f"\tdw {name}\n" if k != "ptrs_be" else f"\tdb HIGH({name}), LOW({name})\n")
            return
        if k == "farptrs" and (stop - o) % 3 == 0:
            for x in range(o, stop, 3):
                tb, v = d[x], d[x + 1] << 8 | d[x + 2]
                t = off(tb, v) if 0x150 <= v < 0x8000 and tb < 32 and (tb or v < BANK) else None
                if t in s.emitted and (v >= BANK) == bool(tb):
                    n = s.label(t)
                    f.write(f"\tdb BANK({n}), HIGH({n}), LOW({n})\n")
                else:
                    f.write(f"\tdb ${tb:02x}, ${d[x + 1]:02x}, ${d[x + 2]:02x}\n")
            return
        if stop - o >= 32 and len(set(d[o:stop])) == 1:
            f.write(f"\tds {stop - o}, ${d[o]:02x}\n")
            return
        n = int(k[4:]) if k and k.startswith("rows") else 16
        for x in range(o, stop, n):
            row = d[x:min(x + n, stop)]
            f.write("\tdb " + ", ".join(f"${v:02x}" for v in row) + "\n")


def build(rom_path):
    rom = open(rom_path, "rb").read()
    if len(rom) != SIZE:
        sys.exit("baserom must be the 512 KiB USA/Europe ROM")
    p = Project(rom)
    p.trace()
    return p


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rom", default=os.path.join(ROOT, "baserom.gb"))
    ap.add_argument("--out", default=os.path.join(ROOT, "asm"))
    ap.add_argument("--check", action="store_true", help="fail when the trace finds problems")
    a = ap.parse_args()
    p = build(a.rom)
    p.emit(a.out)
    for x in sorted(set(p.problems)):
        print("warning:", x, file=sys.stderr)
    print(f"{len(p.code)} instructions, {sum(i.size for i in p.code.values())} code bytes")
    if a.check and p.problems:
        sys.exit(1)
