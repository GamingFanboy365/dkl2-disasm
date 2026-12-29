# Engine: video, memory, compression and Super Game Boy

Covers bank `00` from `$20D0` and bank `04`. Addresses are `bank:address`.
Two-byte values, in ROM pointers as well as in RAM, are mostly big endian.

## Banks

- The game writes the bank number to `$2000`. The first byte of most banks is the
  bank's own number, so a far call saves `[$4000]`, maps another bank, and later
  writes the saved value back (for example `UpdateSound`, `00:39a4`).
- A *far pointer* is three bytes: bank, address high, address low.
  `GetFarPointer` (`00:32d6`) reads entry A of a far-pointer table and maps its bank.
- SRAM is unlocked only for the moment it is used (`$0A` to `$0000`, then 0).

## Frame structure

The game does not do its work in the VBlank interrupt. That handler (`00:0040`)
only turns sprites back on. The main loops wait for a scanline by polling `LY`
(`WaitForLine`) and use a STAT interrupt for the split.

The picture ends above a blank bar. `SetStatusBarLines` (`00:0470`) derives the
layout from the extra bar height B:

| Variable | Value | Meaning |
|---|---|---|
| `hSplitLine` `$FFE6` | `$80 - B` | STAT interrupt line: palette blanked, sprites off |
| `hHBlankTiles` `$FFE7` | `14 + B` | tiles copied below the split, one per scanline |
| `hMaxQueueTiles` `$FFE8` | `23 + B` | all tiles that fit in a frame (9 more in VBlank) |

Levels use B = 0, most menu rooms 6 or 7. In levels with liquid, a second STAT
interrupt at the surface switches the palette to `$5B` (`hLiquidSplit`).

A level frame (`UpdateLevelVideo`, `00:330d`):

1. `05:5cb6` compares the camera with last frame and prepares a new map edge.
2. `PrepareScrollCopy` patches the row or column routine.
3. `BuildVramCopy` prepares the queued tiles.
4. `WaitAndCopyLevel` waits for the split and runs `RunVramCopies`.
   If the split was already missed, it first runs the player and object logic
   once more (`00:0431`), so a slow frame drops a picture, not game speed.
5. `RunScrollCopy` writes the map edge, then `SCX` and `SCY` are set.

## Tile copy queue

`QueueVramCopy` (`00:3395`) adds E tiles from D:HL to VRAM address BC. It returns
`$FF` when the frame has no room and the caller tries again later. The queue at
`$C301` has one 6-byte entry per tile:

| Offset | Content |
|---|---|
| 0 | 0 = first tile of a request, 1 = continues it, `$FF` = end |
| 1 | source bank |
| 2-3 | destination, little endian |
| 4-5 | source, little endian |

The entries are used in two stages:

- **HBlank stage** (`00:34da`). After OAM DMA, a loop that takes exactly 114 machine
  cycles, one scanline, copies one tile per pass. Both paths, new request and
  continuation, are padded to the same length. Because the timing is fixed, the
  VRAM writes fall outside pixel transfer and no status polling is needed.
- **VBlank stage** (`$C3C0`). `InitVramCopy` generates nine unrolled copies of
  51 bytes each from the templates at `00:349e`: map bank, load HL and SP, then
  eight times `pop de` and two writes. `BuildVramCopy` fills in the operands. A
  continuation tile gets a `jr` over its header, so HL and SP simply run on. After
  the last tile a `jp` to `FinishVramCopy` is written.

Both stages read their source through the stack pointer, so interrupts are off.
`FinishVramCopy` advances `wUpdatePhase` (0, 1, 2), which other code uses to spread
work over three frames.

Sprite tiles for objects go through a second list, `wTileRequests` (`$C0B0`, eight
entries of 6 bytes). `ProcessTileRequests` moves them to the queue when they fit.

## Scrolling

The background map holds 32 x 32 tiles. The level map is made of 32 x 32 pixel cells,
so a cell is 4 x 4 tiles. `wMapRows` (`$C600`) starts with one pointer per map row, plus
four spare entries that repeat the last row; the map cells follow directly.

`BuildRow` and `BuildColumn` expand cells to tile numbers. For cell value *n*
(bit 7 masked) tile *(x, y)* comes from `block table + n + 256 * (4 * y + x)`: the
block definitions are 16 pages, one per position in the block.

The result goes to `wScrollBuffer`. Two generated routines write it to VRAM:
`wRowCopy` (`$DC80`, 23 tiles) and `wColumnCopy` (`$DD80`, 19 tiles). Where the
strip crosses the edge of the 32 x 32 map, one tile's code is patched with a new
`ld hl` or `ld l`, and restored after use. Rows and columns take turns on odd and
even frames.

## Level loading

`LoadLevel` (`00:2fed`) takes a level number, or a bonus room number with bit 7
set. It follows the tables listed in the header of bank `10`:

| Header | Table | Reader |
|---|---|---|
| `10:4001` | level headers | `00:2ffa` |
| `10:4003` | level maps (LZ) | `00:31f0` |
| `10:4005` | tileset tiles (Huffman), 13 entries | `00:32c3` |
| `10:4007` | tileset block and collision far pointers, 6 bytes each | `00:329c` |
| `10:4009` | dead loader `00:3188`, and `00:21ed` | |
| `10:400b` / `10:400f` | object sets for levels / bonus rooms | `00:31a0` |
| `10:400d` | bonus room headers | `00:3013` |

The header is read in this order: map, tileset (blocks, collision and tiles), object
set, effect flags, song, liquid surface row, then with effect bit 6 a rising-liquid
number, otherwise a wind zone list, then start positions.

Cells with bit 7 set are object markers, not terrain. A list of replacement bytes
follows the packed map, one per marker. `LoadMap` puts them into the map and
records each marker in `sMapMarkers` (`$A400`): address low byte, value, and a
byte of "taken" flags. `LoadObjectSet` later swaps the value with the terrain
byte. `wMarkerPageIndex` (`$DB80`) says how many markers lie before each page.

## Collision

`LocateMapCell` (`00:2b18`) turns a position into a map cell. Each cell value has four
bytes in the collision table: shape and attribute for the left 16 pixels, then for
the right 16.

- Shape: bits 0-4 base height in units of 4 pixels, bits 5-7 profile number. The
  profile (`1f:4200`, 8 x 16 bytes) adds a height per pixel column. 0 means empty.
- Attribute: bit 0 mirrors the profile, bit 1 marks a surface that is found by
  `GetHangHeight` and ignored by `GetFloorHeight`. The other bits end up in
  `wSurfaceFlags`.

## Compression

Three formats. `tools/extractors/compression.py` decodes all of them.

### Huffman tiles (`DecompressTiles`, `00:3a23`)

Used for all large tile sets.

- Byte 0: number of 16-byte tiles, 0 = 256. Then a bit stream, most significant bit
  first. No table is stored with the data: every block uses the same fixed tree.
- The tree is three pages in bank 0. For node *n*, `$3D00 + n` applies to a 0 bit and
  `$3E00 + n` to a 1 bit. Each holds a child node or an output byte. In
  `$3F00 + n`, bit 3 (0 branch) or bit 7 (1 branch) set means "child node".
  Decoding starts at node `$FE` and returns there after each output byte.
- Decoding stops after the last output byte. One zero byte follows every block,
  because the reader fetches with `pop bc`, which touches one byte ahead.
- The destination wraps from `$9800` to `$8800`, so 256 tiles fill the background
  tile area in tile-number order.

### Delta tilemaps (`DrawTilemap`, `00:3a7e`)

Used for title, menu and world map pictures.

- Byte 0: width, byte 1: height. Then a bit stream, *least* significant bit first.
- Each code gives the next tile number relative to the previous one, row by row.
  The starting value is 1.

| Bits | Meaning |
|---|---|
| `0 0` | same tile |
| `0 1` | previous - 1 |
| `1 0` | previous + 1 |
| `1 1` + 8 bits | literal tile number, low bit first |

### Nibble LZ (`DecompressMap`, `00:3b92`)

Used for level maps, after a width and a height byte that are not packed. The
stream is read in nibbles, high nibble first. Bytes are two nibbles. Below, `n` is a
nibble and `bb` a byte.

| Code | Output |
|---|---|
| `00`-`BD` | that byte |
| `BE bb n` | ascending run `bb, bb+1, ...` of n + 3 bytes |
| `BF b1 b2 n` | the pair `b1 b2`, n + 2 times |
| `C bb [h] n` | copy from the output. If bit 0 of `bb` is set, nibble `h` extends it. Distance = `(h:bb >> 1) + 1`. Length = n + 4, or when n is `F`, the next byte + 4 |
| `D h bb ...` | bb + 20 bytes with high nibble `h`, low nibbles follow |
| `E h n ...` | n + 4 bytes with high nibble `h`, low nibbles follow |
| `E E` | end |
| `F bb n` | `bb`, n + 3 times (n below 8) |
| `F bb n m` | `bb`, `((n & 7) << 4) + m + 11` times (n 8 or more) |

If the end code finishes in the middle of a byte, the remaining nibble is 0 and is
skipped (`00:3245`).

### Verification

The Huffman and LZ decoders reproduce VRAM and the map area in WRAM for all 46
levels in the emulator (animated tiles aside). Tilemaps were compared for the logo,
title, file select and world map screens. Independently, almost all blocks end
exactly where the next one begins.

## Graphics blocks

`tools/extract.py graphics` writes all of these as PNG.

- 13 level tilesets in banks `12`-`14`, by the table at `10:4005`.
- 8 world maps, tiles and tilemap, by the far pointer pairs at `02:77ad`.
- 12 more screens whose addresses are written in the code: game over, file
  select, Kong Kollege, Funky's Flights, Klubba's Kiosk, Video Game Heroes, title,
  logos, three bonus goal screens and the ending.
- Uncompressed tiles in `1f:430d`-`1f:4e05`: font, digits, heart, banana, star,
  status icons, sparkle, leaf and six tile animations.

`1f:4f15` gives each tileset an animation number (0 = none), dispatched at `05:4487`:

| Number | Frames | Tiles per frame | Destination |
|--:|--:|--:|---|
| 1 | 4 | 2 | `$8DE0` |
| 2 | 5 | 2 | `$8DB0` |
| 3 | 2 | 4 | `$8D70` |
| 4 | 5 (same as 2) | 2 | `$8E00` |
| 5 | 4 | 2 | `$8D70` |
| 6 | 5 | 2 | `$8E00` |

## Sprites

`DrawMetasprite` (`00:20d0`) appends 8 x 16 sprites to the buffer at `$C000`. It takes
a list of Y, X offsets that accumulate from sprite to sprite, consecutive tile numbers,
and one attribute byte. With the X flip flag it negates the X offsets.

Object tiles come from 12 slots of 10 tiles (`$C2E0`). Slots 0-9 start at tiles `$14`
to `$6E`, slots 10 and 11 at `$EC` and `$F6`. An object type asks for 1, 2 or 4
slots in a row. `RemoveObject` gives them back.

## Joypad, random numbers, demo

- `ReadJoypad` (`00:3839`): `wJoyHeld` and `wJoyPressed` use bits 7-0 for down, up, left,
  right, start, select, B, A. A + B + Select + Start restarts the game.
- `Random` (`00:37db`) is a 32-bit shift-register generator. `SeedRandom` fills its state from
  `wRandomSeed`, which appears never to be written, so the sequence is the same
  after every reset.
- Attract mode replays `04:7f54`: pairs of held buttons and frame count, in level `$16`.

## Super Game Boy

`DetectSgb` (`04:40a2`) asks for two-player mode and checks whether the joypad ID
changes. `hNoSGB` (`$FFA1`) is 0 on a Super Game Boy and 3 otherwise. Then all packets are
skipped on a normal Game Boy.

- A stored packet is a length byte followed by that many bytes. The sender pads it
  to 16 with zero bits (`04:4118`).
- `SgbLoadBorder` freezes the picture and sends three blocks through VRAM:
  `04:44e0` and `04:5235` (4 bpp SNES tiles) and `04:5d7f` (32 x 32 map and three
  palettes). All three are Huffman coded.
- `SgbSetPalette` (`04:4232`) sends one of 21 palette packets. Tileset *n* uses packet *n* + 6.
- `SgbSetAttributes` (`04:421d`) sends one of six colour area packets.
- `SgbSetAttributeMap` (`04:43fd`) sends the title screen's 20 x 18 colour map.
- On a Super Game Boy all palettes are inverted (`00:38d7`), so the colour packets
  are stored dark to light.

## Unused

| Address | What |
|---|---|
| `00:3188` | loads an entry of the table at `10:4009` and keeps the pointer in `$DF74`, which nothing reads |
| `00:3689` | sends SGB palette 4 and attributes 0; `SetupMenuRoom` does the same itself |
| `00:3935` | 8 x 8 bit multiplication |
| `00:3956` | LCD switch-off by polling, replaced by `DisableLcd` |
| `00:39d7` | a single unreachable `xor a` |
| `00:3aad` | tilemap decoder that writes a packed block instead of a 32-wide map |
| `00:3ad6` | tilemap decoder that draws from right to left with `$80` added to each tile, probably for mirrored pictures |
| `00:3cc8` | tail of another version of the nibble reader |
| `04:409b` | SGB `DATA_SND` packet that writes a zero to `00:1700` |

`04:7f98`-`04:7fa3` holds six pairs of falling numbers (`$27` to `$22`) after the demo
recording. No reader is known.

The gaps between blocks and at the ends of banks hold random bytes with a regular
column bias, typical of memory that was never written.

## Unreferenced ramp

`04:7f98`-`7fa3`, right after the demo recording, holds six descending values, each
stored twice. No instruction or pointer refers to it and its purpose is unknown.
