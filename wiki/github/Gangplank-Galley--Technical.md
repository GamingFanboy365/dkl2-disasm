# Gangplank Galley/Technical

<!-- infobox Level id=`$04`; Header address=`10:40bd`; Map address=`16:56ec`; Size=227 x 14 cells; Tileset=1 (ship deck); Music=`$07`; Object set=1 -->

How the level Gangplank Galley is stored in the USA/Europe version. For a general
description see [Gangplank Galley](Gangplank-Galley.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$04`, 227 x 14 cells at `16:56ec` |
| 1-2 | tileset, object set | 1 (ship deck), 1 |
| 3 | flags | `00` none |
| 4 | song | `$07`, shared with Mainbrace Mayhem, Topsail Trouble, Slime Climb, Rattle Battle, Lockjaw's Locker, Lava Lagoon and Glimmer's Galleon |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (7,8) |
| 9-10 | after the Star Barrel | (99,8) |
| 11-16 | return from exits | 0: (198,7), 1: (225,6) |
| 17-19 | rooms | 0: `07`, 1: `85` (bit 7 = warp to room `05`) |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 11 | `01 00` turns at walls | - |
| `$01` | Neek | 8 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$03` | Kruncha | 5 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$05` | Klomp | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$08` | KONG letter | 1 | `00` K | (38,6) |
| `$08` | KONG letter | 1 | `01` O | (74,3) |
| `$08` | KONG letter | 1 | `02` N | (119,5) |
| `$08` | KONG letter | 1 | `03` G | (179,1) |
| `$09` | Banana Coin | 3 | - | (9,1), (135,2), (189,2) |
| `$0a` | DK Coin | 1 | `02` | (193,9) |
| `$0b` | Banana bunch | 2 | - | (65,1), (225,4) |
| `$0c` | Red Balloon | 2 | - | (56,10), (85,10) |
| `$0d` | Barrel cannon | 1 | `00 01 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 02 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 1 | `00 03 00 22 00 00` still, fires up-right by itself | - |
| `$0e` | TNT Barrel | 1 | - | (148,4) |
| `$0f` | Hook | 15 | `00` visible | - |
| `$11` | Level target | 1 | - | (226,6) |
| `$17` | Kaboing | 1 | `01 00 a6 00` jump speed -90, X speed 0 | - |
| `$17` | Kaboing | 1 | `01 00 ba 19` jump speed -70, X speed 25 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (189,10) |
| `$18` | Bonus barrel | 1 | `01 80` exit 1, invisible | (18,2) |
| `$19` | Star barrel | 1 | `00` next start facing right | (99,8) |
| `$1c` | DK Barrel | 3 | - | (28,6), (107,4), (158,4) |
| `$1d` | Animal barrel | 1 | `02` Rambi | (96,8) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (167,8) |
| `$26` | Barrel | 1 | - | (32,10) |
| `$27` | Crate | 1 | - | - |
| `$39` | Chest | 1 | `00 0b 00` holds a banana bunch | (117,10) |
| - | Single bananas | 60 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `07` | `10:44db` | Destroy Them All | 20 | 6 | `17:4264` | 33 x 11 | `00` | visible, (189,10) | (198,7) | Kremkoin |
| `05` | `10:44c3` | Warp | - | - | `17:41be` | 9 x 7 | `00` | invisible, (18,2) | (225,6) | - |

Objects in room `07`, start (2,7):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 2 | `01 00` turns at walls | - |
| `$01` | Neek | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$05` | Klomp | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (32,4) |

Objects in room `05`, start (3,4):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0b` | Banana bunch | 1 | - | (4,2) |
| `$1a` | Doorway | 1 | `00 03` leaves the room | (6,3) |
| - | Single bananas | 5 | - | - |

## Notes

- The warp entrance is in column 18 and the return position in column 225, next to the
  Level Target (column 226). No other warp skips as many columns.
- Warp room `05` is shared with [Pirate Panic](Pirate-Panic--Technical.md).

<!-- category Technical articles -->
<!-- category Levels -->
