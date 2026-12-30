# Mainbrace Mayhem/Technical

<!-- infobox Level id=`$00`; Header address=`10:406d`; Map address=`16:48d8`; Size=30 x 66 cells; Tileset=0 (rigging); Music=`$07`; Object set=0 -->

How the level Mainbrace Mayhem is stored in the USA/Europe version. For a general
description see [Mainbrace Mayhem](Mainbrace-Mayhem.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$00`, 30 x 66 cells at `16:48d8` |
| 1-2 | tileset, object set | 0 (rigging), 0 |
| 3 | flags | `00` none |
| 4 | song | `$07`, shared with Topsail Trouble, Slime Climb, Gangplank Galley, Rattle Battle, Lockjaw's Locker, Lava Lagoon and Glimmer's Galleon |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,64) |
| 9-10 | after the Star Barrel | (2,31) |
| 11-16 | return from exits | 0: (5,2), 1: (28,24) |
| 17-19 | rooms | 0: `80` (bit 7 = warp to room `00`), 1: `01` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 7 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$02` | Klinger | 7 | `01 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 1 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$03` | Kruncha | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$05` | Klomp | 5 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (15,48) |
| `$08` | KONG letter | 1 | `01` O | (25,38) |
| `$08` | KONG letter | 1 | `02` N | (2,12) |
| `$08` | KONG letter | 1 | `03` G | (16,4) |
| `$09` | Banana Coin | 3 | - | (2,8), (2,55), (24,16) |
| `$0a` | DK Coin | 1 | `02` | (27,44) |
| `$0b` | Banana bunch | 6 | - | (3,2), (3,22), (3,25), (4,41), (17,22), (17,62) |
| `$0d` | Barrel cannon | 1 | `00 00 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 44 00 00` still, fires right by itself | - |
| `$11` | Level target | 1 | - | (2,4) |
| `$14` | Zinger (vertical) | 2 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 1 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (1,56) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (28,33) |
| `$19` | Star barrel | 1 | `00` next start facing right | (2,31) |
| `$1c` | DK Barrel | 3 | - | (8,29), (10,60), (14,39) |
| `$27` | Crate | 1 | - | - |
| `$28` | Rolling barrel | 1 | - | - |
| `$2b` | Click-Clack | 5 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$2b` | Click-Clack | 2 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| - | Single bananas | 107 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `00` | `10:4487` | Warp | - | - | `17:4000` | 8 x 6 | `00` | invisible, (1,56) | (5,2) | - |
| `01` | `10:4493` | Collect the Stars | 20 | 18 | `17:402e` | 16 x 13 | `00` | visible, (28,33) | (28,24) | Kremkoin |

Objects in room `00`, start (2,4):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$1a` | Doorway | 1 | `00 03` leaves the room | (7,3) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (3,4) |
| - | Single bananas | 9 | - | - |

Objects in room `01`, start (4,11):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (14,2) |
| - | Stars | 18 | - | - |

## Notes

- The warp entrance is at row 56 and the return position at row 2, two rows above the
  Level Target (row 4).
- Warp room `00` is shared with [Topsail Trouble](Topsail-Trouble--Technical.md). Both
  levels use it for exit 0.

<!-- category Technical articles -->
<!-- category Levels -->
