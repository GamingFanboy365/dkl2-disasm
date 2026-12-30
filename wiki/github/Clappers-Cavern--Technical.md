# Clapper's Cavern/Technical

<!-- infobox Level id=`$07`; Header address=`10:40f9`; Map address=`19:60a7`; Size=252 x 12 cells; Tileset=2 (ice); Music=`$1e`; Object set=2 -->

How the level Clapper's Cavern is stored in the USA/Europe version. For a general
description see [Clapper's Cavern](Clappers-Cavern.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$07`, 252 x 12 cells at `19:60a7` |
| 1-2 | tileset, object set | 2 (ice), 2 |
| 3 | flags | `45` bit 0 ice physics, bit 2 water freezes while the countdown `$df6f` runs, bit 6 liquid hurts, byte 6 is a liquid list |
| 4 | song | `$1e`, shared with Arctic Abyss and Black Ice Battle |
| 5 | liquid row | 8 |
| 6 | liquid motion | `$ff`, liquid list, surface stays still |
| 7-8 | start | (6,7) |
| 9-10 | after the Star Barrel | (129,5) |
| 11-16 | return from exits | 0: (175,3) |
| 17-19 | rooms | 0: `0c` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$03` | Kruncha | 4 | `01 03` turns where the flat floor ends | - |
| `$03` | Kruncha | 2 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$04` | Spiny | 2 | `01 00` turns at walls | - |
| `$04` | Spiny | 2 | `01 03` turns where the flat floor ends | - |
| `$08` | KONG letter | 1 | `00` K | (12,2) |
| `$08` | KONG letter | 1 | `01` O | (117,7) |
| `$08` | KONG letter | 1 | `02` N | (187,4) |
| `$08` | KONG letter | 1 | `03` G | (246,2) |
| `$09` | Banana Coin | 2 | - | (6,2), (148,7) |
| `$0a` | DK Coin | 1 | `02` | (18,2) |
| `$0b` | Banana bunch | 1 | - | (24,2) |
| `$0c` | Red Balloon | 1 | - | (30,2) |
| `$0d` | Barrel cannon | 5 | `00 01 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 02 00 88 00 00` still, fires down by itself | - |
| `$0f` | Hook | 8 | `80` invisible | - |
| `$11` | Level target | 1 | - | (245,7) |
| `$12` | Klampon | 2 | `01 03` turns where the flat floor ends | - |
| `$12` | Klampon | 1 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$13` | Flitter (horizontal) | 3 | `01 00` turns at walls | - |
| `$14` | Zinger (vertical) | 26 | `01 00` still | - |
| `$14` | Zinger (vertical) | 2 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (153,3) |
| `$19` | Star barrel | 1 | - | (129,5) |
| `$1c` | DK Barrel | 2 | - | (50,5), (145,5) |
| `$52` | Clapper | 3 | `0a` 640 frames | (8,7), (38,7), (210,7) |
| `$52` | Clapper | 1 | `0f` 960 frames | (87,7) |
| `$52` | Clapper | 1 | `14` 1280 frames | (130,7) |
| - | Single bananas | 56 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `0c` | `10:4517` | Find the Token | 15 | - | `17:448b` | 29 x 7 | `01` | visible, (153,3) | (175,3) | Kremkoin |

Objects in room `0c`, start (2,4):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$12` | Klampon | 3 | `01 03` turns where the flat floor ends | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (26,3) |
| - | Single bananas | 9 | - | - |

## Notes

- Flag bit 6 makes the water hurt on contact (`HandlePlayerContact`, `05:4e7c`), except
  while the countdown `$df6f` or an invincibility timer runs. Header byte 6 is `$ff`, so
  the surface stays still.
- Flag bit 2 freezes the water while the countdown runs. Water cells `$3a` and up act as
  cell `$3d` (`00:295a`), the animation slows down (`05:44a8`) and the bubbles are
  hidden (`05:4d9f`).
- A Clapper starts the countdown when stomped. One unit of its parameter lasts 64 frames,
  so `$0a`, `$0f` and `$14` give 640, 960 and 1280 frames.
- Six barrel cannons in row 2, columns 3 to 31, form a chain above the first stretch of
  water. The K, the DK Coin, a bunch and a Red Balloon lie in their path.

<!-- category Technical articles -->
<!-- category Levels -->
