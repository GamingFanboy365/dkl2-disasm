# Lockjaw's Locker/Technical

<!-- infobox Level id=`$24`; Header address=`10:433d`; Map address=`16:5aeb`; Size=76 x 41 cells; Tileset=12 (ship hold); Music=`$07`; Object set=12 -->

How the level Lockjaw's Locker is stored in the USA/Europe version. For a general
description see [Lockjaw's Locker](Lockjaws-Locker.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$24`, 76 x 41 cells at `16:5aeb` |
| 1-2 | tileset, object set | 12 (ship hold), 12 |
| 3 | flags | `00` none |
| 4 | song | `$07`, shared with Mainbrace Mayhem, Topsail Trouble, Slime Climb, Gangplank Galley, Rattle Battle, Lava Lagoon and Glimmer's Galleon |
| 5 | liquid row | 6 |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (9,3) |
| 9-10 | after the Star Barrel | (38,4) |
| 11-16 | return from exits | 0: (70,8) |
| 17-19 | rooms | 0: `bc` (bit 7 = warp to room `3c`) |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$05` | Klomp | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (1,22) |
| `$08` | KONG letter | 1 | `01` O | (22,7) |
| `$08` | KONG letter | 1 | `02` N | (33,38) |
| `$08` | KONG letter | 1 | `03` G | (73,22) |
| `$09` | Banana Coin | 5 | - | (2,7), (12,21), (28,37), (38,38), (61,7) |
| `$0a` | DK Coin | 1 | `02` | (16,27) |
| `$0b` | Banana bunch | 4 | - | (23,33), (43,1), (57,21), (61,27) |
| `$0c` | Red Balloon | 1 | - | (59,4) |
| `$0d` | Barrel cannon | 2 | `00 00 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 01 00 88 00 00` still, fires down by itself | - |
| `$11` | Level target | 1 | - | (66,6) |
| `$16` | Flotsam | 14 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$16` | Flotsam | 14 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (17,17) |
| `$19` | Star barrel | 1 | `00` next start facing right | (38,4) |
| `$1c` | DK Barrel | 7 | - | several |
| `$1d` | Animal barrel | 2 | `04` Enguarde | (5,38), (41,18) |
| `$1e` | No-animal sign | 2 | `00 0b 00 00` reward banana bunch, animal any | (36,8), (72,9) |
| `$32` | Lockjaw | 4 | `00 01 fe 02` fixed line, -2 to +2 cells | - |
| `$32` | Lockjaw | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$32` | Lockjaw | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$33` | Shuri | 7 | - | - |
| - | Single bananas | 190 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `3c` | `10:4757` | Warp | - | - | `17:57c7` | 8 x 6 | `00` | invisible, (17,17) | (70,8) | - |

Objects in room `3c`, start (2,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$1a` | Doorway | 1 | `00 03` leaves the room | (7,3) |
| - | Single bananas | 9 | - | - |

## Notes

- The surface is at row 6. Flag bit 6 is clear, so the water itself is harmless.
- The warp barrel at cell (17, 17) sits in a corridor of cells that look like crates but
  have an empty collision entry: row 17, columns 17-21, open at the top in column 21.
- The return position (70, 8) is four columns from the Level Target (66, 6).

<!-- category Technical articles -->
<!-- category Levels -->
