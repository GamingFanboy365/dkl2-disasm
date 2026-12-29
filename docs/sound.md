# Sound

The sound driver and most of its data are in bank $01. A second block of songs
is stored in bank $1f and copied to WRAM. Names below are the labels in
`config/symbols/sound.txt` and `config/ram/sound.txt`.

`python3 tools/extract.py music` exports every song and effect as a MIDI file and
as a command listing with addresses, plus the waveforms as WAV files.

## Entry points

| Address | Label | Purpose |
|---|---|---|
| 00:39b5 | `PlayMusic` | start song A, then set rNR50, rNR51 and rNR52 to $ff |
| 00:39a4 | `UpdateSound` | run the driver for one frame |
| 00:051b | | start the sound effects requested in $df56-$df59, then clear the requests |
| 00:39d8, 39f3, 39f7, 39fb | | start effect L on pulse 1, pulse 2, wave or noise |
| 00:39ff | | sound off: rNR52 = 0, channel pages cleared |
| 00:3747 | `LoadMusicData` | copy $a80 bytes from 1f:754e to $d000 |

The main loops call `UpdateSound` once per frame; it does not run in an interrupt,
so music slows down when the game drops frames.

Bank $01 starts with a jump table: 01:4001 `InitSong`, 01:4004 `UpdateSoundDriver`
and 01:4007 `InitSoundHardware`. Nothing calls the third one.

## Timing

`wSndTempo` is added to an 8-bit clock every frame. A carry is one tick, so a song
runs at 59.73 * tempo / 256 ticks per second. Note lengths are in ticks (1-255, 0 = 256).
On a tick the driver advances the notes; on every other frame it runs slides and vibrato.
A channel's effect has its own clock of the same kind (`wSndEffectClock`, `wSndEffectSpeed`).

## Channel state

Each channel owns one page: $db00 pulse 1, $dc00 pulse 2, $dd00 wave, $de00 noise.

| Offset | Contents |
|---|---|
| $05-$1d | call stack, five entries of 5 bytes: count, return address, target |
| $1e, $1f, $20 | stack offset, track active, ticks left |
| $21 | track pointer |
| $23-$26 | duty (NRx1), envelope (NRx2), frequency (NRx3, NRx4) |
| $27, $28, $5a | fixed note length, transposition, second transposition |
| $2a, $2b, $57 | current volume nibble, track volume nibble, alternating volume pair |
| $2c-$31 | slide: period, change, reversed steps, delay, counter, steps left |
| $32-$38 | vibrato: steps per direction, counter, period, change, steps left, two unread copies |
| $39 | sound effect active |
| $3a-$50 | the effect's own speed, clock, note, pointer, slide, vibrato and registers |
| $51-$56 | registers to write (bits 0-3), shadows of NRx1-NRx4, trigger bit |
| $58, $59 | repeated note and count |
| $5b-$60 | two loop counters with their start addresses |
| $61 | return address of the call that does not nest |

While an effect plays, the song's track on that channel keeps running but does not
touch the shadows. The song is heard again from its next note or pitch change.
After all channels were updated, `WriteChannelRegisters` copies only the marked registers.
When the volume nibble is 0 the driver also clears envelope bit 3, which switches the
channel's DAC off.

## Song format

`SongTempos` (01:4d71) holds one tempo per song and `Songs` (01:4d97) four little-endian
track pointers per song, for pulse 1, pulse 2, wave and noise. Both have 38 entries.
Tracks at $d000 and above are in the block that is copied from 1f:754e. The ten empty ids
$00, $01, $03, $0a, $0f, $17, $1d and $20-$22 point all tracks at a single end command (01:47e2);
song $00 is used to stop the music.

A track is a byte stream:

- $80 is a rest, $81-$ff is a note. The low seven bits, plus both transpositions, index
  `NoteFrequencies` (01:4601). Index 1 is C2 on the pulse channels and C1 on the wave channel;
  index $3c is B6. Indexes $41-$4f are the noise settings: the low byte goes to rNR43.
- A length byte follows, unless a fixed length is set.
- $00-$51 are commands, dispatched through `SongCommands` (01:480a).

Every note triggers the channel. Slides last for one note; everything else stays in effect.
Slides and vibrato add a signed value to the 11-bit frequency register, so their size in
semitones depends on the pitch.

### Commands

Commands in *italics* occur in no song.

| Command | Operands | Meaning |
|---|---|---|
| $00 | | end of track |
| $01 | address, **big endian** | jump |
| $02 | offset | jump back, to the operand's own address + offset - 256. Each use is followed by a $00 that is never read |
| $03 | duty, envelope, flags | set the instrument; flag bit 6 is the hardware length enable |
| $04 | count, address | play a section `count` times |
| $26, $27, $31, $28, $29, $2d, $2f | address | play a section 1, 2, 3, 4, 6, 8 or 16 times |
| $05 | | end of section |
| *$06, $07*, $08 | | pan left, right, center |
| *$09* | value | rNR10 (pitch sweep) for pulse 1 |
| $0a | length | fixed length for the following notes |
| *$2c*, $2b, $41, $38, $2e | | fixed length 1, 2, 4, 6 or 8 |
| $0b | | fixed length off |
| *$0c* | steps, period, change | vibrato: `steps` changes in each direction, `period` frames apart |
| $16 | steps, period, change, delay | vibrato that starts after `delay` frames |
| $0d | | vibrato off |
| $0e, $0f | period, steps, change, reversed, delay | slide on the next note; the first `reversed` steps go the other way |
| $10 | steps, delay, change | slide with one step per frame |
| *$11, $12* | value | set the tempo, add to the tempo |
| *$13*, $14 | semitones | set or add to the transposition |
| *$15* | semitones | set the transposition of all four tracks |
| $50, *$4f* | | transposition up one octave, off |
| *$45* | semitones | second transposition |
| $1a, $1c, *$17-$19, $1b, $1d-$25* | | volume nibble 1 ($17) to 15 ($25) |
| $33, $34, $35 | envelope | envelope with 12.5%, 25% or 50% duty |
| $3f, *$40* | value | envelope, duty |
| *$2a* | duty, envelope | both |
| $36 | two nibbles | two volumes that alternate from note to note, for echoes |
| *$3c, $3d* | | the same with $5a or $48 |
| $37 | | alternating volume off |
| $3b | offset | load 16 bytes of `Waveforms` (01:46f2) into wave RAM |
| *$44* | note, count | repeat a note |
| *$46 ... $47* | count | loop without the stack |
| *$51 ... $3a* | count | a second loop, which can surround the first |
| *$49 ... $4a* | address | call without the stack |
| *$32, $39, $3e, $48* | | end of section, and also fixed length off, fixed length and alternation off, pan center, transposition off |
| *$4b, $4c, $4d, $4e* | | the same four after a $49 call |
| *$43* | | fixed length and alternating volume off |
| *$30, $42* | | null pointers |

Of the 82 command slots 36 are used by songs.

There are nine waveforms of 32 samples. Songs load offsets $10, $20, $30, $60 and $80.

### Songs

Length is intro + loop in ticks. Levels without their own song share one by theme. All
65 bonus stage headers name song $13. The song is byte 4 of the level headers (the list
at 10:4011) and of the bonus headers (the list at 10:4405); 00:3096 starts it.

| Song | First track | Tempo | Ticks | Used for |
|---|---|--:|---|---|
| $02 | 01:7e64 | $85 | 276, once | Video Game Heroes, race won, Stronghold Showdown's captured DK |
| $04 | 01:7bbc | $86 | 72 + 896 | World map |
| $05 | 01:78f6 | $E0 | 1920, once | Title screen |
| $06 | 01:78a0 | $FF | 176, once | Kong lost, race lost |
| $07 | 01:75fe | $E0 | 136 + 2304 | Levels $00, $01, $02, $04, $05, $24, $25, $26 |
| $08 | 1f:7db2 | $B0 | 28 + 960 | Staff credits |
| $09 | 01:70f7 | $80 | 528 + 1088 | Level $03 |
| $0B | 01:6f32 | $85 | 256 + 1536 | Levels $0c, $0d, $0e, $1b, $1c, $1d |
| $0C | 01:6d6a | $69 | 128 + 1152 | Kong Kollege |
| $0D | 01:6b88 | $85 | 16 + 1280 | Funky's Flights and flying over the map |
| $0E | 01:6928 | $B0 | 128 + 2944 | Levels $21, $22, $23 |
| $10 | 01:6461 | $85 | 128 + 3072 | Levels $09, $0a, $0b, $18, $19, $1a |
| $11 | 01:6320 | $90 | 16 + 768 | Race against a rival bird that follows a recorded path (object update $5d, probably Screech's Sprint) |
| $12 | 01:62d2 | $75 | 64, once | Boss beaten |
| $13 | 1f:754e | $70 | 76 + 576 | Bonus stages and their introduction |
| $14 | 01:6278 | $60 | 52, once | Bonus lost |
| $15 | 01:6220 | $70 | 61, once | Bonus won |
| $16 | 01:5f31 | $77 | 128 + 3072 | Levels $0f, $10, $11, $12, $13, $14 |
| $18 | 01:5c8d | $98 | 128 + 3584 | Levels $15, $16, $17 |
| $19 | 1f:778e | $E0 | 56 + 1632 | **never requested** |
| $1A | 01:5a86 | $87 | 192 + 1152 | File select |
| $1B | 01:5786 | $85 | 132 + 3200 | Levels $1e, $1f, $20 |
| $1C | 1f:79e5 | $E0 | 48 + 1440 | Klubba's Kiosk |
| $1E | 01:54d2 | $90 | 128 + 2432 | Levels $06, $07, $08 |
| $1F | 01:52d7 | $85 | 64 + 1280 | Lost World map |
| $23 | 01:4f97 | $90 | 32 + 1728 | The seven boss levels, $27-$2d |
| $24 | 1f:7b97 | $A5 | 128 + 2048 | Cast |
| $25 | 01:4ec7 | $40 | 208, once | Game over |

Song $15 is requested at 03:47df and 03:482b, song $11 at 03:4295, song $12 at 03:5a34,
05:646f, 05:683d and 05:6c75.

## Sound effects

To play an effect, game code writes its id to one of the four request bytes: $df56 pulse 1,
$df57 pulse 2, $df58 wave, $df59 noise. There are no priorities: a new effect replaces the
one on that channel. Nothing ever writes a request for the wave channel. Animation scripts can
also request effects with command $9f (slot, id), handled at 00:1be0.

`SoundEffects` (01:48ae) has 41 pointers, for ids $01-$29. An effect starts with a speed byte and
an instrument. The rest is a stream of commands and notes like in a song, dispatched through
`EffectCommands` (01:4800). An effect is one track without sections or jumps.

| Command | Operands | Meaning |
|---|---|---|
| $00 | | end |
| $02 | duty, envelope, flags | instrument; flag bit 6 is the hardware length enable, bits 0-5 a fixed note length |
| $04 | steps, negated change, delay, period | vibrato |
| $06 | delay, period - 1, steps, change, reversed | slide |
| *$08* | value | rNR10; no effect contains it |

A command takes one extra frame. In contrast to songs, slides and vibrato are not reset by the next note.

| Id | Requested by |
|---|---|
| $03 | explosions: 05:53bc, 05:66d8, 05:6720, 05:67ee; six sites in bank $03, animation scripts at 03:58fe and 03:59b0 |
| $04 | shop price too high (02:684f), Kong hurt (05:512e, 05:51b1), Kleaver (05:710e), King Zing (05:72d5), animation script at 05:6a29 and others |
| $05 | 03:5405, 03:5482 |
| $06 | player knocked back (05:50b1, 05:50ec) |
| $07 | banana collected (00:1524), Squawks' egg (02:41f0), 03:65c1 |
| $08 | K-O-N-G letter (05:4945 on pulse 1, 03:6550 on pulse 2) |
| $09 | pause (05:49d9, 05:4a0b), 03:6629, 03:66fd |
| $0e | Kong swap (00:04b9), extra lives, cheat input accepted (05:40d3) and others |
| $12 | 03:57ca, 03:5814, 03:5841, 03:6767 |
| $1a | bounces, rolls and animal attacks |
| $21 | eggs of Krow (05:6bf3, 05:6c32) and Kreepy Krow (05:6d67, 05:6e97) |
| $27 | 03:50f4 |

Effects $03 and $04 consist of noise settings, but some code plays them on pulse 1, for example
05:51b1. The settings are then taken as very low pulse frequencies.

## Unused

- **Song $19** (1f:778e-79e5) is never requested. Every call of `PlayMusic` loads a constant, except
  the one at 00:3096 that reads the level or bonus header; neither the constants nor any of the 46 + 65
  headers contain $19. It is a complete song on all four channels, 56 + 1632 ticks (about 31 seconds
  per loop) at one of the fastest tempos, and the only one with a panning command. `LoadMusicData` runs
  when a level starts, so a level header could select it. Its purpose is not recorded in the ROM. All seven
  boss levels use song $23, so it may have been meant for a boss, but that is a guess.
- **29 of the 41 sound effects** are never requested: $01, $02, $0a-$0d, $0f-$11, $13-$19, $1b-$20,
  $22-$26, $28 and $29. All writes to the request bytes store constants, and the animation scripts only
  contain $03 and $04. An emulator log over all levels, bonus stages and menus read exactly the
  twelve ids listed above. Effect $02 plays a rest and then 56 consecutive semitones from C2 up, one tick each,
  which looks like a test of the note table.
- **Nine more effects** at 01:4782-47e2 follow the waveforms. They have the normal format and no table entry:
  01:4782, 478d, 4796, 479d, 47aa, 47b1, 47b8, 47c5 and 47d0. The end command of the last one doubles as the silent track.
- **Sections nothing calls:** 01:70a3 (song $0b, four notes), 01:79bb (song $05, calls three other sections)
  and 1f:7f27 (song $08, 46 bytes of percussion).
- **Unused driver code:** the handlers of the commands in italics, effect command $08, and `InitSoundHardware` at 01:46a1.
  46 of the 82 song command slots are unused, two of them null.
- Waveforms 0, 4, 5 and 7 are not loaded by any song.
- 01:7f2a-7fff and 1f:7fc3-7fff are leftovers behind the last song that no pointer reaches.

## Verification

`tools/extractors/music.py` is a port of the driver. For all 38 songs (one pass, plus 200 ticks of the
loop) and all 50 effects on three channels, its register writes were compared frame by frame with those of the original code
in an emulator: 102,938 writes, no difference (rNR10 and rNR51 excluded). The 19,286 MIDI notes were checked
against the same log for time and pitch. In the MIDI files 16 ticks are a quarter note, and
hardware envelopes are left out.
