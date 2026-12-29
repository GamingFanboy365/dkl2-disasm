"""SM83 (Game Boy CPU) instruction decoder producing RGBDS syntax."""
R8 = ["b", "c", "d", "e", "h", "l", "[hl]", "a"]
R16 = ["bc", "de", "hl", "sp"]
R16S = ["bc", "de", "hl", "af"]
R16M = ["[bc]", "[de]", "[hl+]", "[hl-]"]
CC = ["nz", "z", "nc", "c"]
ALU = ["add a, ", "adc a, ", "sub ", "sbc a, ", "and ", "xor ", "or ", "cp "]
ROT = ["rlc", "rrc", "rl", "rr", "sla", "sra", "swap", "srl"]
ILLEGAL = {0xD3, 0xDB, 0xDD, 0xE3, 0xE4, 0xEB, 0xEC, 0xED, 0xF4, 0xFC, 0xFD}


class Ins:
    """One decoded instruction.

    text  : mnemonic with {} where the operand goes
    kind  : None, 'n8', 'n16', 'a16', 'a8', 'rel', 'e8'
    val   : operand value (absolute address for 'rel')
    flow  : None, 'jp', 'jr', 'call', 'rst', 'ret', 'jphl'
    cond  : True when the flow change is conditional
    """
    __slots__ = ("addr", "op", "size", "text", "kind", "val", "flow", "cond")

    def __init__(s, addr, op, size, text, kind=None, val=None, flow=None, cond=False):
        s.addr, s.op, s.size, s.text, s.kind = addr, op, size, text, kind
        s.val, s.flow, s.cond = val, flow, cond


def decode(rd, a):
    """Decode at CPU address a; rd(addr) returns a byte or None. None if invalid."""
    o = rd(a)
    if o is None or o in ILLEGAL:
        return None
    b1, b2 = rd(a + 1), rd(a + 2)
    x, y, z = o >> 6, (o >> 3) & 7, o & 7

    def n8(t, k="n8"):
        return None if b1 is None else Ins(a, o, 2, t, k, b1)

    def n16(t, k="n16", flow=None, cond=False):
        if b1 is None or b2 is None:
            return None
        return Ins(a, o, 3, t, k, b1 | b2 << 8, flow, cond)

    def one(t, flow=None, cond=False, val=None):
        return Ins(a, o, 1, t, None, val, flow, cond)

    def jr(t, cond):
        if b1 is None:
            return None
        return Ins(a, o, 2, t, "rel", (a + 2 + (b1 ^ 0x80) - 0x80) & 0xFFFF, "jr", cond)

    if o == 0xCB:
        if b1 is None:
            return None
        r, n = R8[b1 & 7], (b1 >> 3) & 7
        t = f"{ROT[n]} {r}" if b1 < 0x40 else f"{['', 'bit', 'res', 'set'][b1 >> 6]} {n}, {r}"
        return Ins(a, o, 2, t)
    if x == 1:
        return one("halt" if o == 0x76 else f"ld {R8[y]}, {R8[z]}")
    if x == 2:
        return one(ALU[y] + R8[z])
    if x == 0:
        p, q = y >> 1, y & 1
        if z == 0:
            if y == 0: return one("nop")
            if y == 1: return n16("ld [{}], sp", "a16")
            if y == 2: return Ins(a, o, 2, "stop", "n8", b1) if b1 == 0 else None
            if y == 3: return jr("jr {}", False)
            return jr(f"jr {CC[y - 4]}, {{}}", True)
        if z == 1:
            return one(f"add hl, {R16[p]}") if q else n16(f"ld {R16[p]}, {{}}")
        if z == 2:
            return one(f"ld a, {R16M[p]}") if q else one(f"ld {R16M[p]}, a")
        if z == 3: return one(("dec " if q else "inc ") + R16[p])
        if z == 4: return one("inc " + R8[y])
        if z == 5: return one("dec " + R8[y])
        if z == 6: return n8(f"ld {R8[y]}, {{}}")
        return one(["rlca", "rrca", "rla", "rra", "daa", "cpl", "scf", "ccf"][y])
    if o == 0xC3: return n16("jp {}", "a16", "jp")
    if o == 0xCD: return n16("call {}", "a16", "call")
    if o == 0xC9: return one("ret", "ret")
    if o == 0xD9: return one("reti", "ret")
    if o == 0xE9: return one("jp hl", "jphl")
    if o == 0xE0: return n8("ldh [{}], a", "a8")
    if o == 0xF0: return n8("ldh a, [{}]", "a8")
    if o == 0xE2: return one("ldh [c], a")
    if o == 0xF2: return one("ldh a, [c]")
    if o == 0xEA: return n16("ld [{}], a", "a16")
    if o == 0xFA: return n16("ld a, [{}]", "a16")
    if o == 0xE8: return n8("add sp, {}", "e8")
    if o == 0xF8: return n8("ld hl, sp + {}", "e8")
    if o == 0xF9: return one("ld sp, hl")
    if o == 0xF3: return one("di")
    if o == 0xFB: return one("ei")
    if z == 0: return one(f"ret {CC[y]}", "ret", True)
    if z == 2: return n16(f"jp {CC[y]}, {{}}", "a16", "jp", True)
    if z == 4: return n16(f"call {CC[y]}, {{}}", "a16", "call", True)
    if z == 1: return one(f"pop {R16S[y >> 1]}")
    if z == 5: return one(f"push {R16S[y >> 1]}")
    if z == 6: return n8(ALU[y] + "{}")
    if z == 7: return one(f"rst ${o & 0x38:02x}", "rst", False, o & 0x38)
    return None
