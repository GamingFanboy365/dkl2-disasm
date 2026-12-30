# Dungeon Danger/Technical

<!-- infobox Level id=`$1e`; Header address=`10:42c5`; Map address=`19:65f2`; Size=32 x 87 cells; Tileset=10 (dungeon); Music=`$1b`; Object set=10 -->

How the level Dungeon Danger is stored in the USA/Europe version. For a general
description see [Dungeon Danger](Dungeon-Danger.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$1e`, 32 x 87 cells at `19:65f2` |
| 1-2 | tileset, object set | 10 (dungeon), 10 |
| 3 | flags | `08` bit 3 start facing left |
| 4 | song | `$1b`, shared with Chain Link Chamber and Toxic Tower |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (29,85) |
| 9-10 | after the Star Barrel | (27,38) |
| 11-16 | return from exits | 0: (6,32), 1: (22,9) |
| 17-19 | rooms | 0: `32`, 1: `33` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 7 | `01 03` turns where the flat floor ends | - |
| `$01` | Neek | 2 | `00 00` turns at walls | - |
| `$02` | Klinger | 5 | `00 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 3 | `01 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 2 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$04` | Spiny | 6 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$08` | KONG letter | 1 | `00` K | (29,73) |
| `$08` | KONG letter | 1 | `01` O | (6,38) |
| `$08` | KONG letter | 1 | `02` N | (3,17) |
| `$08` | KONG letter | 1 | `03` G | (29,10) |
| `$09` | Banana Coin | 3 | - | (8,20), (12,35), (22,58) |
| `$0a` | DK Coin | 1 | `02` | (19,53) |
| `$0b` | Banana bunch | 1 | - | (11,17) |
| `$0c` | Red Balloon | 1 | - | (29,76) |
| `$0d` | Barrel cannon | 1 | `00 02 00 00 00 00` still, fires up by itself | - |
| `$11` | Level target | 1 | - | (29,4) |
| `$12` | Klampon | 4 | `01 03` turns where the flat floor ends | - |
| `$14` | Zinger (vertical) | 3 | `01 00` still | - |
| `$18` | Bonus barrel | 1 | `01 80` exit 1, invisible | (25,16) |
| `$19` | Star barrel | 1 | - | (27,38) |
| `$1b` | Invincibility barrel | 1 | - | (14,51) |
| `$1c` | DK Barrel | 1 | - | (16,84) |
| `$3a` | Cannonball | 1 | - | (22,33) |
| `$3b` | Bonus cannon | 1 | `00 00` exit 0, visible | (6,43) |
| - | Single bananas | 36 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `32` | `10:46df` | Find the Token | 20 | - | `17:5cdb` | 18 x 8 | `00` | cannon, (6,43) | (6,32) | Kremkoin |
| `33` | `10:46eb` | Collect the Stars | 20 | 18 | `17:5d49` | 18 x 8 | `00` | invisible, (25,16) | (22,9) | Kremkoin |

Objects in room `32`, start (2,6):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$02` | Klinger | 3 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (15,5) |

Objects in room `33`, start (2,6):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (15,5) |
| - | Stars | 18 | - | - |

## Notes

- Bonus exit 0 is a cannon. Its cannonball lies at (22,33), 16 columns to the right and
  ten rows higher.
- This is the only level of worlds 4 to 7 with an Invincibility Barrel.

<!-- category Technical articles -->
<!-- category Levels -->
