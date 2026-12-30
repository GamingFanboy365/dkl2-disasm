# Topsail Trouble/Technical

<!-- infobox Level id=`$01`; Header address=`10:4081`; Map address=`16:4d71`; Size=30 x 84 cells; Tileset=0 (rigging); Music=`$07`; Object set=0 -->

How the level Topsail Trouble is stored in the USA/Europe version. For a general
description see [Topsail Trouble](Topsail-Trouble.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$01`, 30 x 84 cells at `16:4d71` |
| 1-2 | tileset, object set | 0 (rigging), 0 |
| 3 | flags | `00` none |
| 4 | song | `$07`, shared with Mainbrace Mayhem, Slime Climb, Gangplank Galley, Rattle Battle, Lockjaw's Locker, Lava Lagoon and Glimmer's Galleon |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (13,82) |
| 9-10 | after the Star Barrel | (2,43) |
| 11-16 | return from exits | 0: (12,3), 1: (2,71) |
| 17-19 | rooms | 0: `80` (bit 7 = warp to room `00`), 1: `02` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 4 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$01` | Neek | 3 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$02` | Klinger | 7 | `00 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 5 | `01 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 3 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$05` | Klomp | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (15,68) |
| `$08` | KONG letter | 1 | `01` O | (11,52) |
| `$08` | KONG letter | 1 | `02` N | (13,23) |
| `$08` | KONG letter | 1 | `03` G | (14,7) |
| `$09` | Banana Coin | 2 | - | (26,40), (28,4) |
| `$0a` | DK Coin | 1 | `02` | (7,16) |
| `$0b` | Banana bunch | 5 | - | (4,75), (7,79), (8,16), (9,48), (19,1) |
| `$0c` | Red Balloon | 1 | - | (4,10) |
| `$0d` | Barrel cannon | 1 | `00 00 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 88 00 00` still, fires down by itself | - |
| `$0f` | Hook | 3 | `00` visible | - |
| `$11` | Level target | 1 | - | (16,3) |
| `$13` | Flitter (horizontal) | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$13` | Flitter (horizontal) | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$14` | Zinger (vertical) | 7 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 4 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$17` | Kaboing | 3 | `01 00 ba 00` jump speed -70, X speed 0 | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (10,75) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (2,62) |
| `$19` | Star barrel | 1 | `00` next start facing right | (2,43) |
| `$1b` | Invincibility barrel | 1 | - | (12,36) |
| `$1c` | DK Barrel | 4 | - | (7,43), (12,64), (23,69), (28,21) |
| `$1d` | Animal barrel | 1 | `06` Rattly | (16,81) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (19,63) |
| `$28` | Rolling barrel | 1 | - | - |
| `$2b` | Click-Clack | 4 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$39` | Chest | 1 | `02 0c 00` holds a Red Balloon, 2 extra hits | (23,20) |
| - | Single bananas | 80 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `00` | `10:4487` | Warp | - | - | `17:4000` | 8 x 6 | `00` | invisible, (10,75) | (12,3) | - |
| `02` | `10:449f` | Destroy Them All | 30 | 4 | `17:40b3` | 15 x 14 | `00` | visible, (2,62) | (2,71) | Kremkoin |

Objects in room `00`, start (2,4):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$1a` | Doorway | 1 | `00 03` leaves the room | (7,3) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (3,4) |
| - | Single bananas | 9 | - | - |

Objects in room `02`, start (5,12):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$02` | Klinger | 1 | `00 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 1 | `00 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 1 | `01 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 1 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (5,12) |
| `$3a` | Cannonball | 4 | - | (3,4), (6,12), (10,12), (12,4) |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (8,10) |

## Notes

- Warp room `00` is shared with [Mainbrace Mayhem](Mainbrace-Mayhem--Technical.md). The
  warp goes from row 75 to row 3.
- The chest record `02 0c 00` means two extra hits, then object `$0c`, the Red Balloon.

<!-- category Technical articles -->
<!-- category Levels -->
