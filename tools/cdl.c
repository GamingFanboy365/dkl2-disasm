/* cdl.c - headless Game Boy (DMG, MBC1) emulator that logs how each ROM byte is used.
 *
 * usage: cdl rom out.cdl [options] < script
 *   out.cdl   one record per ROM byte: u8 flags, u8 pad, u16 bank|, u16 pc  (see struct rec)
 *             followed by an indirect-jump edge list (see dump()).
 * script lines (stdin):
 *   run N            run N frames with the current buttons
 *   keys HEX         set held buttons (bit7..0 = down up left right start select B A)
 *   rand N SEED MASK N frames of random input limited to MASK, plus a rightward bias
 *   poke ADDR VAL    write a byte of RAM/HRAM (hex)
 *   hook BB:AAAA ADDR VAL   when executing that address, write VAL to ADDR (hex)
 *   save N / load N  snapshot slots 0-15
 *   shot FILE        write a PGM screenshot
 *   dump FILE        dump the 64K address space
 *   print TEXT       echo TEXT with frame number and PC
 *   peek ADDR        print a byte
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32;
#define ROMSZ 0x80000
enum { F_OP = 1, F_ARG = 2, F_DATA = 4 };
static struct rec { u8 flags, rbank; u16 rpc; } log_[ROMSZ];
static u8 rom[ROMSZ];
static struct st {
    u8 vram[0x2000], sram[0x8000], wram[0x2000], oam[0xA0], io[0x80], hram[0x80];
    u8 a, f, b, c, d, e, h, l; u16 sp, pc; u8 ime, halt, bank, ie, keys, ramen;
    int dot; u32 div, tacc; int eidelay, wly;
} s, slots[16];
static u8 fb[144][160];
static long frame; static int locked, draw = 1;
static struct { u8 used, bank, val; u16 pc, addr; } hooks[32]; static int nhooks;
static struct edge { u32 from, to; } edges[20000]; static int nedges;
static u8 ibank; static u16 ipc;

static u32 roff(u16 a) { return a < 0x4000 ? a : ((s.bank & 31) << 14) | (a & 0x3FFF); }
static u8 raw(u16 a) {
    if (a < 0x8000) return rom[roff(a)];
    if (a < 0xA000) return s.vram[a & 0x1FFF];
    if (a < 0xC000) return s.ramen ? s.sram[a & 0x1FFF] : 0xFF;
    if (a < 0xFE00) return s.wram[a & 0x1FFF];
    if (a < 0xFEA0) return s.oam[a - 0xFE00];
    if (a < 0xFF00) return 0;
    if (a == 0xFFFF) return s.ie;
    if (a >= 0xFF80) return s.hram[a & 0x7F];
    if (a == 0xFF00) {
        u8 r = s.io[0] & 0x30, k = 0;
        if (!(r & 0x20)) k |= (s.keys & 1) | (s.keys & 2) | (s.keys & 4) | (s.keys & 8);
        if (!(r & 0x10)) k |= ((s.keys >> 4) & 15);
        return 0xC0 | r | (~k & 15);
    }
    if (a == 0xFF04) return s.div >> 8;
    if (a == 0xFF0F) return s.io[0x0F] | 0xE0;
    if (a == 0xFF41) {
        int m = 0;
        if (s.io[0x40] & 0x80) m = s.io[0x44] >= 144 ? 1 : s.dot < 80 ? 2 : s.dot < 252 ? 3 : 0;
        return 0x80 | (s.io[0x41] & 0x78) | m | (s.io[0x44] == s.io[0x45] ? 4 : 0);
    }
    return s.io[a & 0x7F];
}
static u8 rd(u16 a) {
    if (a < 0x8000) {
        struct rec *r = &log_[roff(a)];
        if (!(r->flags & F_DATA)) { r->flags |= F_DATA; r->rbank = ipc < 0x4000 ? 0 : ibank; r->rpc = ipc; }
    }
    return raw(a);
}
static void wr(u16 a, u8 v) {
    if (a < 0x2000) { s.ramen = (v & 15) == 10; return; }
    if (a < 0x4000) { v &= 31; s.bank = v ? v : 1; return; }
    if (a < 0x8000) return;
    if (a < 0xA000) { s.vram[a & 0x1FFF] = v; return; }
    if (a < 0xC000) { if (s.ramen) s.sram[a & 0x1FFF] = v; return; }
    if (a < 0xFE00) { s.wram[a & 0x1FFF] = v; return; }
    if (a < 0xFEA0) { s.oam[a - 0xFE00] = v; return; }
    if (a < 0xFF00) return;
    if (a == 0xFFFF) { s.ie = v; return; }
    if (a >= 0xFF80) { s.hram[a & 0x7F] = v; return; }
    if (a == 0xFF04) { s.div = 0; return; }
    if (a == 0xFF44) return;
    if (a == 0xFF46) { for (int i = 0; i < 160; i++) s.oam[i] = raw((v << 8) + i); }
    if (a == 0xFF40 && !(v & 0x80)) { s.io[0x44] = 0; s.dot = 0; s.wly = 0; }
    if (a == 0xFF02 && (v & 0x81) == 0x81) { s.io[1] = 0xFF; s.io[0x0F] |= 8; v &= 0x7F; }
    s.io[a & 0x7F] = v;
}
static void line(int y) {
    u8 lc = s.io[0x40], idx[160] = {0};
    for (int x = 0; x < 160; x++) {
        int wx = s.io[0x4B] - 7, win = (lc & 0x20) && y >= s.io[0x4A] && x >= wx, px, py; u16 map;
        if (!(lc & 1)) { fb[y][x] = 0; continue; }
        if (win) { px = x - wx; py = s.wly; map = lc & 0x40 ? 0x1C00 : 0x1800; }
        else { px = (x + s.io[0x43]) & 255; py = (y + s.io[0x42]) & 255; map = lc & 8 ? 0x1C00 : 0x1800; }
        u8 t = s.vram[map + (py >> 3) * 32 + (px >> 3)];
        int ta = lc & 0x10 ? t * 16 : 0x1000 + (int8_t)t * 16;
        ta += (py & 7) * 2;
        int bit = 7 - (px & 7);
        idx[x] = ((s.vram[ta] >> bit) & 1) | (((s.vram[ta + 1] >> bit) & 1) << 1);
        fb[y][x] = (s.io[0x47] >> (idx[x] * 2)) & 3;
    }
    if ((lc & 0x20) && y >= s.io[0x4A] && s.io[0x4B] < 167) s.wly++;
    if (lc & 2) for (int i = 39; i >= 0; i--) {
        u8 *o = s.oam + i * 4; int h = lc & 4 ? 16 : 8, r = y - (o[0] - 16);
        if (r < 0 || r >= h) continue;
        if (o[3] & 0x40) r = h - 1 - r;
        int t = h == 16 ? o[2] & 0xFE : o[2]; u8 *p = s.vram + t * 16 + r * 2;
        for (int k = 0; k < 8; k++) {
            int x = o[1] - 8 + k, bit = o[3] & 0x20 ? k : 7 - k;
            int c = ((p[0] >> bit) & 1) | (((p[1] >> bit) & 1) << 1);
            if (!c || x < 0 || x >= 160 || ((o[3] & 0x80) && idx[x])) continue;
            fb[y][x] = (s.io[o[3] & 0x10 ? 0x49 : 0x48] >> (c * 2)) & 3;
        }
    }
}
static int newframe;
static void tick(int cyc) {
    static const int per[4] = {1024, 16, 64, 256};
    s.div += cyc;
    if (s.io[7] & 4) {
        s.tacc += cyc;
        while (s.tacc >= (u32)per[s.io[7] & 3]) {
            s.tacc -= per[s.io[7] & 3];
            if (++s.io[5] == 0) { s.io[5] = s.io[6]; s.io[0x0F] |= 4; }
        }
    }
    int od = s.dot; s.dot += cyc;
    if (!(s.io[0x40] & 0x80)) { if (s.dot >= 70224) { s.dot -= 70224; newframe = 1; } return; }
    if (od < 252 && s.dot >= 252 && s.io[0x44] < 144) { if (draw) line(s.io[0x44]); if (s.io[0x41] & 8) s.io[0x0F] |= 2; }
    if (s.dot >= 456) {
        s.dot -= 456;
        if (++s.io[0x44] == 154) { s.io[0x44] = 0; s.wly = 0; }
        u8 ly = s.io[0x44];
        if (ly == 144) { s.io[0x0F] |= 1; newframe = 1; if (s.io[0x41] & 0x10) s.io[0x0F] |= 2; }
        if (ly == s.io[0x45] && (s.io[0x41] & 0x40)) s.io[0x0F] |= 2;
        if (ly < 144 && (s.io[0x41] & 0x20)) s.io[0x0F] |= 2;
    }
}
#define HL ((s.h << 8) | s.l)
#define BC ((s.b << 8) | s.c)
#define DE ((s.d << 8) | s.e)
#define FZ 0x80
#define FN 0x40
#define FH 0x20
#define FC 0x10
static u8 imm(void) { if (s.pc < 0x8000) log_[roff(s.pc)].flags |= F_ARG; return raw(s.pc++); }
static u16 imm16(void) { u8 l = imm(); return l | imm() << 8; }
static u8 *r8p(int i) { u8 *t[] = {&s.b, &s.c, &s.d, &s.e, &s.h, &s.l, 0, &s.a}; return t[i]; }
static u8 g8(int i) { return i == 6 ? rd(HL) : *r8p(i); }
static void p8(int i, u8 v) { if (i == 6) wr(HL, v); else *r8p(i) = v; }
static u16 g16(int i) { return i == 0 ? BC : i == 1 ? DE : i == 2 ? HL : s.sp; }
static void p16(int i, u16 v) {
    if (i == 0) { s.b = v >> 8; s.c = v; } else if (i == 1) { s.d = v >> 8; s.e = v; }
    else if (i == 2) { s.h = v >> 8; s.l = v; } else s.sp = v;
}
static void push(u16 v) { wr(--s.sp, v >> 8); wr(--s.sp, v); }
static u16 pop(void) { u8 l = rd(s.sp++); return l | rd(s.sp++) << 8; }
static void alu(int op, u8 v) {
    int c = s.f & FC ? 1 : 0, r;
    switch (op) {
    case 0: case 1: if (!op) c = 0; r = s.a + v + c;
        s.f = ((r & 255) ? 0 : FZ) | (((s.a & 15) + (v & 15) + c) > 15 ? FH : 0) | (r > 255 ? FC : 0); s.a = r; break;
    case 2: case 3: case 7: if (op != 3) c = 0; r = s.a - v - c;
        s.f = FN | ((r & 255) ? 0 : FZ) | (((s.a & 15) - (v & 15) - c) < 0 ? FH : 0) | (r < 0 ? FC : 0);
        if (op != 7) s.a = r; break;
    case 4: s.a &= v; s.f = (s.a ? 0 : FZ) | FH; break;
    case 5: s.a ^= v; s.f = s.a ? 0 : FZ; break;
    case 6: s.a |= v; s.f = s.a ? 0 : FZ; break;
    }
}
static int cond(int i) { int z = !!(s.f & FZ), c = !!(s.f & FC); return i == 0 ? !z : i == 1 ? z : i == 2 ? !c : c; }
static void edge(u16 from, u8 fb_, u16 to) {
    if (to >= 0x8000) return;
    u32 f = from < 0x4000 ? from : (fb_ << 16) | from, t = to < 0x4000 ? to : (s.bank << 16) | to;
    static u32 hf[65536], ht[65536]; u32 h = (f * 31 + t * 0x9E3779B1u) >> 16 & 65535; /* recent-edge cache */
    if (hf[h] == f && ht[h] == t) return;
    hf[h] = f; ht[h] = t;
    for (int i = nedges - 1; i >= 0; i--) if (edges[i].from == f && edges[i].to == t) return;
    if (nedges < 20000) { edges[nedges].from = f; edges[nedges++].to = t; }
}
static void step(void) {
    u8 pend = s.ie & s.io[0x0F] & 31;
    if (s.eidelay && !--s.eidelay) s.ime = 1;
    if (pend) {
        s.halt = 0;
        if (s.ime) {
            int i = 0; while (!(pend >> i & 1)) i++;
            s.ime = 0; s.io[0x0F] &= ~(1 << i); push(s.pc); s.pc = 0x40 + i * 8; tick(20); return;
        }
    }
    if (s.halt) { tick(4); return; }
    ipc = s.pc; ibank = s.bank;
    for (int i = 0; i < nhooks; i++)
        if (hooks[i].pc == s.pc && (s.pc < 0x4000 || hooks[i].bank == s.bank)) wr(hooks[i].addr, hooks[i].val);
    if (s.pc < 0x8000) log_[roff(s.pc)].flags |= F_OP;
    u8 o = raw(s.pc++); int x = o >> 6, y = (o >> 3) & 7, z = o & 7, cyc = 4;
    if (o == 0xCB) {
        u8 b = imm(), v = g8(b & 7); int n = (b >> 3) & 7, c = 0; cyc = (b & 7) == 6 ? 16 : 8;
        if (b >> 6 == 0) {
            int oc = s.f & FC ? 1 : 0;
            switch (n) {
            case 0: c = v >> 7; v = v << 1 | c; break; case 1: c = v & 1; v = v >> 1 | c << 7; break;
            case 2: c = v >> 7; v = v << 1 | oc; break; case 3: c = v & 1; v = v >> 1 | oc << 7; break;
            case 4: c = v >> 7; v <<= 1; break; case 5: c = v & 1; v = (v >> 1) | (v & 0x80); break;
            case 6: v = v >> 4 | v << 4; break; case 7: c = v & 1; v >>= 1; break;
            }
            s.f = (v ? 0 : FZ) | (c ? FC : 0); p8(b & 7, v);
        } else if (b >> 6 == 1) s.f = (s.f & FC) | FH | (v >> n & 1 ? 0 : FZ);
        else p8(b & 7, b >> 6 == 2 ? v & ~(1 << n) : v | 1 << n);
        tick(cyc); return;
    }
    if (x == 1) { if (o == 0x76) s.halt = 1; else { p8(y, g8(z)); if (y == 6 || z == 6) cyc = 8; } tick(cyc); return; }
    if (x == 2) { alu(y, g8(z)); tick(z == 6 ? 8 : 4); return; }
    if (x == 0) {
        int p = y >> 1, q = y & 1; u16 w;
        switch (z) {
        case 0:
            if (y == 0) break;
            if (y == 1) { w = imm16(); wr(w, s.sp); wr(w + 1, s.sp >> 8); cyc = 20; break; }
            if (y == 2) { imm(); break; }
            { int8_t d = imm(); cyc = 8; if (y == 3 || cond(y - 4)) { s.pc += d; cyc = 12; } } break;
        case 1:
            if (!q) { p16(p, imm16()); cyc = 12; }
            else { u32 r = HL + g16(p); s.f = (s.f & FZ) | (((HL & 0xFFF) + (g16(p) & 0xFFF)) > 0xFFF ? FH : 0) | (r > 0xFFFF ? FC : 0); p16(2, r); cyc = 8; }
            break;
        case 2: w = p == 0 ? BC : p == 1 ? DE : HL; if (q) s.a = rd(w); else wr(w, s.a);
            if (p == 2) p16(2, HL + 1); if (p == 3) p16(2, HL - 1); cyc = 8; break;
        case 3: p16(p, g16(p) + (q ? -1 : 1)); cyc = 8; break;
        case 4: { u8 v = g8(y) + 1; s.f = (s.f & FC) | (v ? 0 : FZ) | ((v & 15) ? 0 : FH); p8(y, v); if (y == 6) cyc = 12; } break;
        case 5: { u8 v = g8(y) - 1; s.f = (s.f & FC) | FN | (v ? 0 : FZ) | ((v & 15) == 15 ? FH : 0); p8(y, v); if (y == 6) cyc = 12; } break;
        case 6: p8(y, imm()); cyc = y == 6 ? 12 : 8; break;
        case 7: { int c = !!(s.f & FC), n;
            switch (y) {
            case 0: n = s.a >> 7; s.a = s.a << 1 | n; s.f = n ? FC : 0; break;
            case 1: n = s.a & 1; s.a = s.a >> 1 | n << 7; s.f = n ? FC : 0; break;
            case 2: n = s.a >> 7; s.a = s.a << 1 | c; s.f = n ? FC : 0; break;
            case 3: n = s.a & 1; s.a = s.a >> 1 | c << 7; s.f = n ? FC : 0; break;
            case 4: { int a = s.a, cc = c; if (s.f & FN) { if (s.f & FH) a -= 6; if (c) a -= 0x60; }
                else { if ((s.f & FH) || (a & 15) > 9) { if (c || s.a > 0x99) cc = 1, a += 0x60; a += 6; } else if (c || s.a > 0x99) { a += 0x60; cc = 1; } }
                s.a = a; s.f = (s.f & FN) | (s.a ? 0 : FZ) | (cc ? FC : 0); } break;
            case 5: s.a = ~s.a; s.f |= FN | FH; break;
            case 6: s.f = (s.f & FZ) | FC; break;
            case 7: s.f = (s.f & FZ) | (c ? 0 : FC); break;
            } } break;
        }
        tick(cyc); return;
    }
    switch (o) {
    case 0xC3: s.pc = imm16(); cyc = 16; break;
    case 0xCD: { u16 w = imm16(); push(s.pc); s.pc = w; if (ipc < 0x4000) edge(ipc, 0, w); cyc = 24; } break;
    case 0xC9: { s.pc = pop(); cyc = 16;
        /* ret used as a computed jump: target not preceded by a call/rst */
        if (s.pc < 0x8000 && s.pc > 3 && raw(s.pc - 3) != 0xCD && (raw(s.pc - 3) & 0xE7) != 0xC4 && (raw(s.pc - 1) & 0xC7) != 0xC7) edge(ipc, ibank, s.pc); } break;
    case 0xD9: s.pc = pop(); s.ime = 1; cyc = 16; break;
    case 0xE9: s.pc = HL; edge(ipc, ibank, HL); break;
    case 0xE0: wr(0xFF00 | imm(), s.a); cyc = 12; break;
    case 0xF0: s.a = rd(0xFF00 | imm()); cyc = 12; break;
    case 0xE2: wr(0xFF00 | s.c, s.a); cyc = 8; break;
    case 0xF2: s.a = rd(0xFF00 | s.c); cyc = 8; break;
    case 0xEA: wr(imm16(), s.a); cyc = 16; break;
    case 0xFA: s.a = rd(imm16()); cyc = 16; break;
    case 0xE8: case 0xF8: { int8_t d = imm(); u16 r = s.sp + d;
        s.f = (((s.sp & 15) + (d & 15)) > 15 ? FH : 0) | (((s.sp & 255) + (d & 255)) > 255 ? FC : 0);
        if (o == 0xE8) s.sp = r; else p16(2, r); cyc = 12; } break;
    case 0xF9: s.sp = HL; cyc = 8; break;
    case 0xF3: s.ime = 0; s.eidelay = 0; break;
    case 0xFB: s.eidelay = 2; break;
    default:
        if (z == 0) { cyc = 8; if (cond(y)) { s.pc = pop(); cyc = 20; } }
        else if (z == 2) { u16 w = imm16(); cyc = 12; if (cond(y)) { s.pc = w; cyc = 16; } }
        else if (z == 4 && y < 4) { u16 w = imm16(); cyc = 12; if (cond(y)) { push(s.pc); s.pc = w; cyc = 24; } }
        else if (z == 1) { u16 w = pop(); if (y == 6) { s.a = w >> 8; s.f = w & 0xF0; } else p16(y >> 1, w); cyc = 12; }
        else if (z == 5 && !(y & 1)) { push(y == 6 ? (s.a << 8 | s.f) : g16(y >> 1)); cyc = 16; }
        else if (z == 6) { alu(y, imm()); cyc = 8; }
        else if (z == 7) { push(s.pc); s.pc = o & 0x38; cyc = 16; }
        else { if (!locked) printf("LOCKUP op %02x at %02x:%04x frame %ld\n", o, ibank, ipc, frame); locked = 1; s.pc--; }
    }
    tick(cyc);
}
static void frames(long n) { while (n-- > 0 && !locked) { draw = n < 2; newframe = 0; while (!newframe && !locked) step(); frame++; } }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: cdl rom out.cdl < script\n"); return 2; }
    FILE *f = fopen(argv[1], "rb"); if (!f || fread(rom, 1, ROMSZ, f) != ROMSZ) { perror(argv[1]); return 1; } fclose(f);
    if ((f = fopen(argv[2], "rb"))) { /* accumulate onto an existing log */
        if (fread(log_, 1, sizeof log_, f) == sizeof log_ && fread(&nedges, 4, 1, f) == 1) { if (fread(edges, sizeof *edges, nedges, f) != (size_t)nedges) nedges = 0; }
        fclose(f);
    }
    s.a = 1; s.f = 0xB0; s.c = 0x13; s.e = 0xD8; s.h = 1; s.l = 0x4D; s.sp = 0xFFFE; s.pc = 0x100; s.bank = 1;
    s.io[0x40] = 0x91; s.io[0x47] = 0xFC; s.io[0] = 0x30; s.div = 0xABCC;
    char ln[512], t1[256]; long n; unsigned a, b, c, d; int k;
    while (fgets(ln, sizeof ln, stdin)) {
        if (sscanf(ln, "run %ld", &n) == 1) frames(n);
        else if (sscanf(ln, "keys %x", &a) == 1) s.keys = a;
        else if (sscanf(ln, "rand %ld %u %x", &n, &a, &b) == 3) {
            srand(a);
            while (n > 0) { u8 q = rand(); if (rand() % 3) { q &= ~0x20; q |= 0x10; } s.keys = q & b & (rand() % 4 ? 0xFF : 0xF3); k = 4 + rand() % 28; frames(k); n -= k; }
            s.keys = 0;
        }
        else if (sscanf(ln, "poke %x %x", &a, &b) == 2) wr(a, b);
        else if (sscanf(ln, "hook %x:%x %x %x", &a, &b, &c, &d) == 4) { hooks[nhooks].bank = a; hooks[nhooks].pc = b; hooks[nhooks].addr = c; hooks[nhooks++].val = d; }
        else if (!strncmp(ln, "unhook", 6)) nhooks = 0;
        else if (sscanf(ln, "save %d", &k) == 1) slots[k & 15] = s;
        else if (sscanf(ln, "load %d", &k) == 1) { s = slots[k & 15]; locked = 0; }
        else if (sscanf(ln, "shot %255s", t1) == 1) { f = fopen(t1, "wb"); fprintf(f, "P5 160 144 3\n"); for (int y = 0; y < 144; y++) for (int x = 0; x < 160; x++) fputc(3 - fb[y][x], f); fclose(f); }
        else if (sscanf(ln, "dump %255s", t1) == 1) { f = fopen(t1, "wb"); for (int i = 0; i < 65536; i++) fputc(raw(i), f); fclose(f); }
        else if (sscanf(ln, "peek %x", &a) == 1) printf("%04x=%02x\n", a, raw(a));
        else if (!strncmp(ln, "print", 5)) printf("[f%ld pc=%02x:%04x] %s", frame, s.bank, s.pc, ln + 6);
    }
    f = fopen(argv[2], "wb"); fwrite(log_, 1, sizeof log_, f); fwrite(&nedges, 4, 1, f); fwrite(edges, sizeof *edges, nedges, f); fclose(f);
    int op = 0, da = 0; for (int i = 0; i < ROMSZ; i++) { if (log_[i].flags & 3) op++; else if (log_[i].flags & 4) da++; }
    printf("code %d data %d (%.2f%%) edges %d\n", op, da, 100.0 * (op + da) / ROMSZ, nedges);
}
