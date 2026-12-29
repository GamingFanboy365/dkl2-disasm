"""Songs and sound effects as MIDI files and command listings, waveforms as WAV.

This is a port of the sound driver at 01:4000, run frame by frame: Song and Effect
reproduce the sound register writes of the original code, and the MIDI files are
derived from those. See docs/sound.md for the data format.

Timing: 16 driver ticks are one MIDI quarter note. Pitch slides and vibrato become
pitch bends (range 24 semitones), the volume nibble becomes the velocity. The
hardware envelope (NRx2) has no MIDI equivalent and appears only in the listings.
"""
import json
import math
import struct
import wave

DESCRIPTION = "songs and sound effects (MIDI + command listings) and wave-channel instruments"

BANK = 1
WAVES, WAVE_COUNT = 0x46F2, 9
NOTES = 0x4601                      # frequency words, index = note & $7f
NOTE_FIRST_NOISE = 0x41
TEMPOS, SONGS, SONG_COUNT = 0x4D71, 0x4D97, 38
SFX, SFX_COUNT = 0x48AE, 41
SILENT = 0x47E2                     # track holding only an end command
RAM_SONGS, RAM_BANK, RAM_SOURCE = 0xD000, 0x1F, 0x754E  # songs copied to WRAM
UNLISTED_SFX = (0x4782, 0x47E2)     # finished effects without a table entry
FPS = 4194304 / 70224
TICKS_PER_QUARTER, SUB = 16, 30     # MIDI resolution is SUB steps per driver tick
BEND_RANGE = 24
CHANNELS = ("pulse 1", "pulse 2", "wave", "noise")

# Ids requested by the game's code; level headers are read from the ROM.
SONGS_BY_CODE = {0x00, 0x02, 0x04, 0x05, 0x06, 0x08, 0x0C, 0x0D, 0x11, 0x12, 0x13,
                 0x14, 0x15, 0x1A, 0x1C, 0x1F, 0x24, 0x25}
SFX_BY_CODE = {0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09, 0x0E, 0x12, 0x1A, 0x21, 0x27}

# Song commands $00-$51: (mnemonic, operand count). None = no handler.
OPS = [
    ("end", 0), ("jump", 2), ("jump_back", 1), ("instrument", 3), ("call", 3), ("return", 0),
    ("pan_left", 0), ("pan_right", 0), ("pan_center", 0), ("sweep", 1), ("length", 1),
    ("length_off", 0), ("vibrato", 3), ("vibrato_off", 0), ("slide", 5), ("slide", 5),
    ("slide_simple", 3), ("tempo", 1), ("tempo_add", 1), ("transpose", 1), ("transpose_add", 1),
    ("transpose_all", 1), ("vibrato_delayed", 4),
    *[(f"volume_{v:x}", 0) for v in range(1, 16)],
    ("call_x1", 2), ("call_x2", 2), ("call_x4", 2), ("call_x6", 2), ("duty_env", 2),
    ("length_2", 0), ("length_1", 0), ("call_x8", 2), ("length_8", 0), ("call_x16", 2), None,
    ("call_x3", 2), ("length_off_return", 0), ("duty_12_env", 1), ("duty_25_env", 1),
    ("duty_50_env", 1), ("alt_volume", 1), ("alt_volume_off", 0), ("length_6", 0),
    ("both_off_return", 0), ("loop_b_end", 0), ("waveform", 1), ("alt_volume_5a", 0),
    ("alt_volume_48", 0), ("pan_center_return", 0), ("envelope", 1), ("duty", 1),
    ("length_4", 0), None, ("both_off", 0), ("repeat_note", 2), ("transpose_2", 1),
    ("loop_a", 1), ("loop_a_end", 0), ("transpose_off_return", 0), ("call_once", 2),
    ("once_return", 0), ("length_off_once_return", 0), ("both_off_once_return", 0),
    ("pan_center_once_return", 0), ("transpose_off_once_return", 0), ("transpose_off", 0),
    ("transpose_octave", 0), ("loop_b", 1)]
CALLS = {0x26: 1, 0x27: 2, 0x28: 4, 0x29: 6, 0x2D: 8, 0x2F: 16, 0x31: 3}
LENGTHS = {0x2B: 2, 0x2C: 1, 0x2E: 8, 0x38: 6, 0x41: 4}
SFX_OPS = {0: ("end", 0), 2: ("instrument", 3), 4: ("vibrato", 4), 6: ("slide", 5), 8: ("sweep", 1)}


class Data:
    """Sound data by CPU address; $d000 and up is the copy of the bank $1f block."""

    def __init__(self, rom):
        self.rom = rom

    def __getitem__(self, a):
        if a >= RAM_SONGS:
            return self.rom.u8(RAM_BANK, RAM_SOURCE + a - RAM_SONGS)
        return self.rom.u8(BANK, a)

    def word(self, a):
        return self[a] | self[a + 1] << 8


def signed(v):
    return v - 256 if v > 127 else v


def note_name(v, noise=False):
    n = v & 0x7F
    if not n:
        return "rest"
    if n >= NOTE_FIRST_NOISE:
        return f"noise{n - NOTE_FIRST_NOISE:x}"
    return "C C#D D#E F F#G G#A A#B "[(n - 1) % 12 * 2:][:2].strip() + str((n - 1) // 12 + 2)


class Reader:
    """Common part of Track and Effect: fetches bytes and records the listing."""

    def __init__(self, data, start):
        self.data, self.pc, self.lines = data, start, {}
        self.note = 0                   # note index now playing, 0 = rest
        self.regs, self.mask, self.trigger = [0, 0, 0, 0], 0, 0
        self.playing = True

    def fetch(self):
        v = self.data[self.pc]
        self.pc += 1
        return v

    def log(self, at, text):
        self.lines[at] = (self.pc - at, text)

    def output(self, duty, env, volume, freq):
        """01:4341: fill the register shadows."""
        low = env & (0x0F if volume else 0x07)
        self.regs = [duty, low | volume, freq & 255, freq >> 8]

    def silence(self):
        """01:43cc"""
        self.regs[1], self.mask, self.trigger = 0, 0x0F, 0x80

    def flush(self):
        """01:41e6: register writes of this frame as (index, value)."""
        out = [(i, self.regs[i] | (self.trigger if i == 3 else 0)) for i in range(4) if self.mask >> i & 1]
        if self.mask & 8:
            self.trigger = 0
        self.mask = 0
        return out


class Track(Reader):
    """One channel of a song."""

    def __init__(self, song, data, start):
        super().__init__(data, start)
        self.song = song
        self.wait = 1
        self.stack, self.saved, self.loops = [], 0, {}
        self.duty = self.env = 0
        self.freq = 0                   # NRx3 and NRx4; bit 14 is the hardware length enable
        self.length = self.transpose = self.transpose2 = 0
        self.volume = self.base_volume = self.alt = 0
        self.slide = self.vibrato = None
        self.repeat = (0, 0)
        self.vib_half = 0
        self.sweep = 0
        self.extra = []                 # wave RAM and panning writes, as (register, value)

    def key(self):
        """State that decides which notes follow; used to find the loop point."""
        return (self.pc, tuple(self.stack), self.saved, tuple(sorted(self.loops.items())),
                self.length, self.transpose, self.transpose2, self.repeat)

    def tick(self):
        """01:4220 when the tempo accumulator overflowed."""
        self.wait = (self.wait - 1) & 255
        if self.wait:
            return False
        self.slide = None
        if self.repeat[1]:
            self.repeat = (self.repeat[0], self.repeat[1] - 1)
            at = self.pc
            self.play(self.repeat[0])
            if self.pc != at:
                self.log(at, f"  length {self.wait}")
            return True
        while True:
            at = self.pc
            op = self.fetch()
            if op >= 0x80:
                if op == 0x80:
                    self.alt = self.swap(self.alt)
                    self.volume = self.note = 0
                    self.start_note()
                else:
                    self.play(op)
                self.log(at, f"{note_name(op):7} {self.wait}")
                return True
            if self.command(op, at):
                return True

    @staticmethod
    def swap(v):
        return (v << 4 | v >> 4) & 255

    def play(self, op):
        """01:425c"""
        n = (op + self.transpose + self.transpose2) & 0x7F
        self.note = n
        self.freq = self.data.word(NOTES + 2 * n) | self.freq & 0x4000
        if self.alt:
            self.alt = self.swap(self.alt)
            self.volume = self.base_volume = self.alt & 0xF0
        else:
            self.volume = self.base_volume
        self.start_note()

    def start_note(self):
        """01:4289"""
        self.trigger, self.mask = 0x80, 0x0F
        self.output(self.duty, self.env, self.volume, self.freq)
        if self.vibrato:
            self.vib_half = (self.vibrato[0] + 1) >> 1
        self.wait = self.length or self.fetch()

    def set_env(self, v):
        self.env, self.base_volume = v, v & 0xF0

    def set_vibrato(self, half, period, delta):
        self.vibrato = [half, period, signed(delta), period] if half else None
        self.vib_half = (half + 1) >> 1

    def command(self, op, at):
        """Run one command; True when it ends the track or starts a note."""
        if op >= len(OPS) or OPS[op] is None:
            raise ValueError(f"bad command ${op:02x} at ${at:04x}")
        name, count = OPS[op]
        a = [self.fetch() for _ in range(count)]
        text = name + "".join(f" ${v:02x}" for v in a)
        done = False
        if op == 0x00:
            self.playing, self.note, done = False, 0, True
            self.silence()
        elif op == 0x01:
            self.pc = a[0] << 8 | a[1]
            text = f"{name} ${self.pc:04x}"
        elif op == 0x02:
            self.pc = at + 1 + a[0] - 256
            text = f"{name} ${self.pc:04x}"
        elif op == 0x03:
            self.duty = a[0]
            self.freq = self.freq & 255 | (a[2] & 0x40) << 8
            self.set_env(a[1])
        elif op == 0x04 or op in CALLS:
            times, dest = (a[0], a[1] | a[2] << 8) if op == 4 else (CALLS[op], a[0] | a[1] << 8)
            text = f"call ${dest:04x} x{times}"
            self.lines[at] = (count + 1, text)
            self.stack.append((times, dest, self.pc))
            self.pc = dest
            return False
        elif op in (0x05, 0x32, 0x39, 0x3E, 0x48):
            times, dest, back = self.stack.pop()
            self.lines[at] = (count + 1, text)
            self.pc = back
            if times != 1:
                self.stack.append(((times - 1) & 255, dest, back))
                self.pc = dest
        elif op == 0x49:
            self.saved, self.pc = self.pc, a[0] | a[1] << 8
            text = f"{name} ${self.pc:04x}"
        elif op in (0x4A, 0x4B, 0x4C, 0x4D, 0x4E):
            self.pc = self.saved
        elif op == 0x09:
            self.sweep = a[0]
        elif op == 0x0A:
            self.length = a[0]
        elif op in LENGTHS:
            self.length = LENGTHS[op]
        elif op == 0x0C:
            self.set_vibrato(*a)
        elif op == 0x16:
            self.set_vibrato(*a[:3])
            if self.vibrato:
                self.vibrato[3] = a[3]
        elif op == 0x0D:
            self.vibrato = None
        elif op in (0x0E, 0x0F):        # frames per step, steps, delta, reversed steps, delay
            self.slide = [a[0], a[0], a[1], signed(a[2]), a[3], a[4]] if a[0] else None
        elif op == 0x10:                # steps, delay, delta
            self.slide = [1, 1, a[0], signed(a[2]), 0, a[1]]
        elif op == 0x11:
            self.song.tempo = a[0]
        elif op == 0x12:
            self.song.tempo = (self.song.tempo + a[0]) & 255
        elif op == 0x13:
            self.transpose = a[0]
        elif op == 0x14:
            self.transpose = (self.transpose + a[0]) & 255
        elif op == 0x15:
            for t in self.song.tracks:
                t.transpose = a[0]
        elif op == 0x50:
            self.transpose = 12
        elif op == 0x45:
            self.transpose2 = a[0]
        elif 0x17 <= op <= 0x25:
            self.base_volume, self.alt = (op - 0x16) << 4, 0
        elif op == 0x2A:
            self.duty = a[0]
            self.set_env(a[1])
        elif op in (0x33, 0x34, 0x35):
            self.duty = (op - 0x33) * 0x40
            self.set_env(a[0])
        elif op in (0x36, 0x3C, 0x3D):
            self.alt = a[0] if a else {0x3C: 0x5A, 0x3D: 0x48}[op]
            self.base_volume = self.swap(self.alt) & 0xF0
        elif op == 0x3B:
            self.extra += [(0x1A, 0)] + [(0x30 + i, self.data[WAVES + a[0] + i]) for i in range(16)]
            self.extra.append((0x1A, 0x80))
            text += f" ; wave {a[0] >> 4}"
        elif op == 0x3F:
            self.set_env(a[0])
        elif op == 0x40:
            self.duty = a[0]
        elif op == 0x44:
            self.lines[at] = (count + 1, f"repeat {note_name(a[0])} x{a[1]}")
            self.repeat = (a[0], (a[1] - 1) & 255)
            at = self.pc
            self.play(a[0])
            if self.pc != at:
                self.log(at, f"  length {self.wait}")
            return True
        elif op in (0x46, 0x51):
            self.loops[op] = (a[0], self.pc)
        elif op in (0x47, 0x3A):
            start = {0x47: 0x46, 0x3A: 0x51}[op]
            times, dest = self.loops[start]
            self.loops[start] = ((times - 1) & 255, dest)
            if times != 1:
                self.pc = dest
        # Side effects shared by the combined commands
        if op in (0x0B, 0x32, 0x39, 0x43, 0x4B, 0x4C):
            self.length = 0
        if op in (0x37, 0x39, 0x43, 0x4C):
            self.alt = 0
        if op in (0x48, 0x4E, 0x4F):
            self.transpose = 0
        self.lines[at] = (count + 1, text)
        return done

    def effects(self):
        """01:4327, every frame without a tick."""
        if self.slide:
            self.run_slide()
        if self.vibrato:
            v = self.vibrato
            v[3] = (v[3] - 1) & 255
            if not v[3]:
                v[3] = v[1]
                self.freq = (self.freq + v[2]) & 0xFFFF
                self.mask |= 0x0C
                self.vib_half -= 1
                if not self.vib_half:
                    self.vib_half = v[0]
                    v[2] = -v[2]
        self.output(self.duty, self.env, self.volume, self.freq)

    def run_slide(self):
        """01:42bf"""
        s = self.slide
        if s[5]:
            s[5] -= 1
            if s[5]:
                return
        s[1] -= 1
        if s[1]:
            return
        s[1] = s[0]
        s[2] = (s[2] - 1) & 255
        delta = s[3]
        if s[4]:
            s[4] -= 1
            delta = -delta
        self.freq = (self.freq + delta) & 0x7FF
        self.mask |= 0x0C
        if not s[2]:
            self.slide = None


class Song:
    """A song: four tracks and the tempo accumulator."""

    def __init__(self, data, number):
        self.tempo = data[TEMPOS + number]
        self.acc = 0
        self.tracks = [Track(self, data, data.word(SONGS + number * 8 + i * 2)) for i in range(4)]

    def frame(self):
        """01:41c2. Returns True when a tick happened."""
        self.acc += self.tempo
        tick, self.acc = self.acc > 255, self.acc & 255
        for t in self.tracks:
            if t.playing:
                t.tick() if tick else t.effects()
        return tick

    def structure(self):
        """Consume the song by ticks alone. Returns (loop start or None, end, the same per track)."""
        now = 0
        seen = [{} for _ in self.tracks]
        found = [None] * 4
        while None in found:
            for i, t in enumerate(self.tracks):
                if found[i]:
                    continue
                if t.wait == 1:
                    k = t.key()
                    if k in seen[i]:
                        found[i] = (seen[i][k], now)
                        continue
                    seen[i][k] = now
                t.tick()
                if not t.playing:
                    found[i] = (None, now)
            now += 1
            if now > 100000:
                raise ValueError("song does not loop")
        spans = [f for f in found if f[0] is not None]
        if not spans:
            return None, max(e for _, e in found), found
        start = max(s for s, _ in spans)
        lengths = [e - s for s, e in spans]
        period = math.lcm(*lengths)
        if period > 4 * max(lengths):   # tracks drift apart: keep the longest pass
            period = max(lengths)
        return start, start + period, found


class Effect(Reader):
    """A sound effect, played on one channel."""

    def __init__(self, data, start):
        super().__init__(data, start)
        self.start = start
        self.speed = self.fetch()
        self.acc = 256 - self.speed if self.speed else 0
        self.slide = self.vibrato = None
        self.vib_half = self.volume = self.freq = 0
        self.header()
        self.lines[start] = (4, f"speed ${self.speed:02x}, instrument ${self.duty:02x} "
                                f"${self.env:02x} ${data[start + 3]:02x}")
        self.wait = 1

    def header(self):
        self.duty, self.env, flags = self.fetch(), self.fetch(), self.fetch()
        self.freq = self.freq & 255 | (flags & 0x40) << 8
        self.length = flags & 0x3F

    def frame(self):
        """01:4031"""
        self.acc += self.speed
        tick, self.acc = self.acc > 255, self.acc & 255
        if not tick:
            self.effects()
            return
        self.wait -= 1
        if self.wait:
            return
        at = self.pc
        op = self.fetch()
        if op < 0x80:
            if op not in SFX_OPS:
                raise ValueError(f"bad effect command ${op:02x} at ${at:04x}")
            name, count = SFX_OPS[op]
            if op == 2:
                self.header()
            else:
                a = [self.fetch() for _ in range(count)]
            self.lines[at] = (count + 1, name + "".join(f" ${self.data[at + 1 + i]:02x}" for i in range(count)))
            if op == 0:
                self.playing, self.note = False, 0
                self.silence()
                return
            if op == 4:
                self.vibrato = [a[0], a[3], -signed(a[1]), a[2]] if a[0] else None
                self.vib_half = a[0] >> 1
            elif op == 6:               # delay, frames per step - 1, steps, delta, reversed steps
                self.slide = [a[1] + 1, a[1] + 1, a[2], signed(a[3]), a[4], a[0]]
            # A command takes one frame but does not advance the effect's clock
            self.wait, self.acc = 1, (self.acc - self.speed) & 255
            return
        self.note = op & 0x7F
        self.volume = 0
        if self.note:
            self.freq = self.data.word(NOTES + 2 * self.note) | self.freq & 0x4000
            self.volume = self.env & 0xF0
        if self.vibrato:
            self.vib_half = (self.vibrato[0] + 1) >> 1
        self.wait = self.length or self.fetch()
        self.log(at, f"{note_name(op):7} {self.wait}")
        self.trigger, self.mask = 0x80, 0x0F
        self.output(self.duty, self.env, self.volume, self.freq)

    def effects(self):
        """01:40a2"""
        s = self.slide
        if s and (not s[5] or self.count_delay(s)):
            s[1] -= 1
            if not s[1]:
                s[1] = s[0]
                s[2] = (s[2] - 1) & 255
                delta = s[3]
                if s[4]:
                    s[4] -= 1
                    delta = -delta
                self.freq = (self.freq + delta) & 0x7FF
                self.mask |= 0x0C
                if not s[2]:
                    self.slide = None
        v = self.vibrato
        if v:
            v[3] = (v[3] - 1) & 255
            if not v[3]:
                v[3] = v[1]
                self.freq = (self.freq + v[2]) & 0xFFFF
                self.mask |= 0x0C
                self.vib_half -= 1
                if not self.vib_half:
                    self.vib_half = v[0]
                    v[2] = -v[2]
        self.output(self.duty, self.env, self.volume, self.freq)

    @staticmethod
    def count_delay(s):
        s[5] -= 1
        return not s[5]


# ---- MIDI ----------------------------------------------------------------
def varlen(n):
    out = [n & 127]
    while n > 127:
        n >>= 7
        out.insert(0, n & 127 | 128)
    return bytes(out)


def meta(kind, body):
    return bytes([0xFF, kind]) + varlen(len(body)) + body


class Midi:
    def __init__(self, title, tempo):
        """tempo is the driver's tempo byte: ticks per 256 frames."""
        us = round(TICKS_PER_QUARTER * 256 / (FPS * tempo) * 1e6)
        self.tracks = [[(0, 0, meta(3, title.encode())), (0, 0, meta(0x51, us.to_bytes(3, "big")))]]

    def track(self, name):
        self.tracks.append([(0, 0, meta(3, name.encode()))])
        return self.tracks[-1]

    def save(self, path, end):
        out = b"MThd" + struct.pack(">IHHH", 6, 1, len(self.tracks), TICKS_PER_QUARTER * SUB)
        for ev in self.tracks:
            body, now = b"", 0
            for t, _, d in sorted(ev, key=lambda e: e[:2]):
                body += varlen(t - now) + d
                now = t
            body += varlen(max(end - now, 0)) + meta(0x2F, b"")
            out += b"MTrk" + struct.pack(">I", len(body)) + body
        path.write_bytes(out)


def hertz(freq, kind):
    clock = 65536 if kind == 2 else 131072
    return clock / (2048 - (freq & 0x7FF))


def drum(nr43):
    """General MIDI key for a noise setting, chosen by its clock rate."""
    rate = 524288 / ((nr43 & 7) or 0.5) / (2 << (nr43 >> 4))
    return 42 if rate >= 60000 else 39 if rate >= 20000 else 38 if rate >= 6000 else 45 if rate >= 2500 else 36


class Voice:
    """Turns the driver state of one channel into MIDI events."""

    def __init__(self, track, kind):
        self.ev, self.kind, self.key, self.bend, self.ref = track, kind, None, 0, 0
        self.ch = 9 if kind == 3 else kind
        self.duty = None
        if kind != 3:
            rpn = [(101, 0), (100, 0), (6, BEND_RANGE), (38, 0)]
            for n, (c, v) in enumerate(rpn):
                self.ev.append((0, 1 + n, bytes([0xB0 | self.ch, c, v])))
            self.ev.append((0, 5, bytes([0xC0 | self.ch, 38 if kind == 2 else 80])))

    def off(self, t):
        if self.key is not None:
            self.ev.append((t, 6, bytes([0x80 | self.ch, self.key, 0])))
            self.key = None

    def update(self, t, src, freq):
        """Look at the driver state after a frame; t is the MIDI time."""
        if src.trigger and src.mask & 8:
            self.off(t)
            level = src.regs[1] >> 4
            if self.kind == 2:
                level = {0: 0, 1: 15, 2: 8, 3: 4}[src.regs[1] >> 5 & 3]
            if not src.note or not level:
                return
            if self.kind == 3:
                self.key = drum(freq & 255)
            else:
                if self.kind < 2 and src.regs[0] >> 6 != self.duty:
                    self.duty = src.regs[0] >> 6
                    self.ev.append((t, 7, meta(1, b"duty " + (b"12.5%", b"25%", b"50%", b"75%")[self.duty])))
                self.ref = hertz(freq, self.kind)
                exact = 69 + 12 * math.log2(self.ref / 440)
                self.key = min(127, max(0, round(exact)))
                self.ref = 440 * 2 ** ((self.key - 69) / 12) if abs(exact - self.key) > 0.3 else self.ref
                self.set_bend(t, freq)
            self.ev.append((t, 9, bytes([0x90 | self.ch, self.key, level * 8 + 7])))
        elif self.key is not None and src.mask & 4 and self.kind != 3:
            self.set_bend(t, freq)

    def set_bend(self, t, freq):
        semis = 12 * math.log2(hertz(freq, self.kind) / self.ref)
        b = max(-8192, min(8191, round(semis / BEND_RANGE * 8192)))
        if b != self.bend:
            self.bend = b
            v = b + 8192
            self.ev.append((t, 8, bytes([0xE0 | self.ch, v & 127, v >> 7])))


def song_midi(data, number, title, path):
    start, end, _ = Song(data, number).structure()
    song = Song(data, number)
    midi = Midi(title, song.tempo)
    voices = [Voice(midi.track(c), i) for i, c in enumerate(CHANNELS)]
    if start is not None:
        midi.tracks[0] += [(start * SUB, 1, meta(6, b"loopStart")), (end * SUB, 1, meta(6, b"loopEnd"))]
    ticks, position = -1, -256
    while True:
        position += song.tempo
        ticks += song.frame()
        if ticks >= end:
            break
        now = max(position * SUB // 256, 0)
        for v, t in zip(voices, song.tracks):
            if t.mask:              # notes sit exactly on the tick, bends where the frame falls
                v.update(ticks * SUB if t.trigger else now, t, t.freq)
            t.flush()
    for v in voices:
        v.off(end * SUB)
    midi.save(path, end * SUB)
    return start, end


def effect_midi(data, start, title, path):
    fx = Effect(data, start)
    # One MIDI step grid as for songs, with one driver tick per frame
    midi = Midi(title, 256)
    kind, frames = 0, 0
    probe = Effect(data, start)
    while probe.playing:
        probe.frame()
        frames += 1
        if probe.note >= NOTE_FIRST_NOISE:
            kind = 3
    voice = Voice(midi.track("noise" if kind else "pulse"), kind)
    for n in range(frames):
        fx.frame()
        if fx.mask:
            voice.update(n * SUB, fx, fx.freq)
        fx.flush()
    midi.save(path, frames * SUB)
    return frames, kind, probe


def listing(lines, data, labels):
    """Text lines for decoded commands in address order."""
    out, last = [], None
    for a in sorted(lines):
        size, text = lines[a]
        if last is not None and a > last:
            out.append(f"        ({a - last} bytes not reached)")
        if a in labels:
            out.append(f"${a:04x}: ; {', '.join(labels[a])}")
        out.append(f"  {a:04x}  {' '.join(f'{data[a + i]:02x}' for i in range(size)):18}  {text}")
        last = a + size
    return out


def level_songs(rom):
    """Song ids in the level and bonus headers (bank $10): {song: [level or bonus]}."""
    used = {}
    for name, table in (("level", 0x4011), ("bonus", rom.be16(0x10, 0x400D))):
        first = rom.be16(0x10, table)
        for i in range((first - table) // 2):
            song = rom.u8(0x10, rom.be16(0x10, table + 2 * i) + 4)
            used.setdefault(song, []).append(f"{name} ${i:02x}")
    return used


def extract(rom, out):
    out.mkdir(parents=True, exist_ok=True)
    data, files, index = Data(rom), 0, {"songs": [], "effects": [], "waves": []}
    levels = level_songs(rom)
    for n in range(SONG_COUNT):
        starts = [data.word(SONGS + n * 8 + i * 2) for i in range(4)]
        used = n in SONGS_BY_CODE or n in levels
        silent = starts == [SILENT] * 4
        info = {"id": f"{n:02x}", "used": used, "silent": silent, "tempo": data[TEMPOS + n],
                "tracks": [f"{a:04x}" for a in starts], "requested_by_code": n in SONGS_BY_CODE,
                "requested_by_headers": levels.get(n, [])}
        index["songs"].append(info)
        if silent:
            continue
        name = f"song_{n:02x}" + ("" if used else "_unused")
        start, end = song_midi(data, n, name, out / f"{name}.mid")
        info.update(file=name + ".mid", loop_start_tick=start, end_tick=end,
                    seconds=round(end * 256 / FPS / data[TEMPOS + n], 2))
        song = Song(data, n)
        spans = song.structure()[2]
        text = [f"Song ${n:02x}, tempo ${song.tempo:02x} ({FPS * song.tempo / 256:.2f} ticks per second), "
                f"{end} ticks" + ("" if used else ", never requested by the game")]
        for i, t in enumerate(song.tracks):
            s, e = spans[i]
            labels = {starts[i]: ["track start"]}
            for size, line in t.lines.values():
                if "$" in line and line.split()[0] in ("call", "jump", "jump_back", "call_once"):
                    labels.setdefault(int(line.split("$")[1][:4], 16), []).append(line.split()[0] + " target")
            labels = {a: sorted(set(v)) for a, v in labels.items()}
            text += ["", f"== {CHANNELS[i]}: {e} ticks, " + ("ends" if s is None else f"loops to tick {s}")]
            text += listing(t.lines, data, labels)
        (out / f"{name}.txt").write_text("\n".join(text) + "\n", encoding="utf-8")
        files += 2

    effects = [(f"sfx_{n:02x}" + ("" if n in SFX_BY_CODE else "_unused"), n, data.word(SFX + 2 * (n - 1)))
               for n in range(1, SFX_COUNT + 1)]
    a = UNLISTED_SFX[0]
    while a < UNLISTED_SFX[1]:
        effects.append((f"sfx_unlisted_{a:04x}_unused", None, a))
        fx = Effect(data, a)
        while fx.playing:
            fx.frame()
        a = fx.pc
    for name, n, start in effects:
        frames, kind, fx = effect_midi(data, start, name, out / f"{name}.mid")
        index["effects"].append({"id": None if n is None else f"{n:02x}", "address": f"01:{start:04x}",
                                 "used": n in SFX_BY_CODE, "frames": frames, "noise": kind == 3,
                                 "file": name + ".mid"})
        text = [f"Sound effect {name}, {frames} frames"] + listing(fx.lines, data, {})
        (out / f"{name}.txt").write_text("\n".join(text) + "\n", encoding="utf-8")
        files += 2

    for w in range(WAVE_COUNT):
        raw = rom.bytes(BANK, WAVES + 16 * w, 16)
        samples = [v >> s & 15 for v in raw for s in (4, 0)]
        index["waves"].append({"id": w, "operand": f"{w * 16:02x}", "samples": samples})
        with wave.open(str(out / f"wave_{w}.wav"), "wb") as f:
            f.setnchannels(1)
            f.setsampwidth(1)
            f.setframerate(8372)        # 32 samples per cycle: middle C
            f.writeframes(bytes(v * 17 for v in samples) * 262)
        files += 1
    (out / "index.json").write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8")
    return files + 1
