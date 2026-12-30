# Squawks's Shaft/Technical

<!-- infobox Level id=`$0a`; Header address=`10:4135`; Map address=`16:6fa3`; Size=19 x 156 cells; Tileset=3 (mine); Music=`$10`; Object set=3 -->

How the level Squawks's Shaft is stored in the USA/Europe version. For a general
description see [Squawks's Shaft](Squawkss-Shaft.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$0a`, 19 x 156 cells at `16:6fa3` |
| 1-2 | tileset, object set | 3 (mine), 3 |
| 3 | flags | `08` bit 3 start facing left |
| 4 | song | `$10`, shared with Kannon's Klaim, Windy Well, Hothead Hop, Redhot Ride and Fiery Furnace |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (17,151) |
| 9-10 | after the Star Barrel | (18,77) |
| 11-16 | return from exits | 0: (18,135), 1: (9,12) |
| 17-19 | rooms | 0: `10`, 1: `11` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 1 | `01 03` turns where the flat floor ends | - |
| `$05` | Klomp | 4 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (3,139) |
| `$08` | KONG letter | 1 | `01` O | (18,96) |
| `$08` | KONG letter | 1 | `02` N | (2,48) |
| `$08` | KONG letter | 1 | `03` G | (18,7) |
| `$09` | Banana Coin | 3 | - | (2,62), (13,119), (18,38) |
| `$0a` | DK Coin | 1 | `02` | (2,132) |
| `$0b` | Banana bunch | 4 | - | (2,44), (8,133), (17,105), (18,97) |
| `$0c` | Red Balloon | 1 | - | (4,34) |
| `$0d` | Barrel cannon | 10 | `08 02 22 88 10 00` still, spins, fires with A | - |
| `$0d` | Barrel cannon | 6 | `00 03 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 6 | `08 03 22 88 10 00` still, spins, fires with A | - |
| `$0d` | Barrel cannon | 3 | `00 00 00 cc 00 00` still, fires left by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 ee 00 00` still, fires up-left by itself | - |
| `$0d` | Barrel cannon | 1 | `08 00 22 88 10 00` still, spins, fires with A | - |
| `$0d` | Barrel cannon | 1 | `08 01 22 88 10 00` still, spins, fires with A | - |
| `$0d` | Barrel cannon | 1 | `0c 00 00 44 00 00` still, points right, fires with A | - |
| `$0d` | Barrel cannon | 1 | `0c 02 00 00 00 00` still, points up, fires with A | - |
| `$0d` | Barrel cannon | 1 | `0c 03 00 00 00 00` still, points up, fires with A | - |
| `$0f` | Hook | 1 | `00` visible | - |
| `$11` | Level target | 1 | - | (17,5) |
| `$13` | Flitter (horizontal) | 5 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$13` | Flitter (horizontal) | 3 | `00 00` turns at walls | - |
| `$14` | Zinger (vertical) | 5 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 4 | `01 00` still | - |
| `$14` | Zinger (vertical) | 2 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$15` | Zinger (horizontal) | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (2,140) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (16,15) |
| `$19` | Star barrel | 1 | `00` next start facing right | (18,77) |
| `$1c` | DK Barrel | 4 | - | (7,150), (12,39), (17,21), (18,105) |
| `$1d` | Animal barrel | 1 | `03` Squawks | (17,66) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (7,5) |
| `$25` | Krook (walking) | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$29` | Krook (standing) | 1 | `00` facing 0 | - |
| `$29` | Krook (standing) | 1 | `01` facing 1 | - |
| `$2e` | Kannon | 1 | `01 00 3c` cannonballs, delay 60 | (12,5) |
| `$38` | Zinger (circling) | 1 | `01 40 c0 03 01` half circle, radius 32, step 1 | - |
| `$38` | Zinger (circling) | 1 | `01 40 c0 03 ff` half circle, radius 32, step -1 | - |
| - | Single bananas | 66 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `10` | `10:4547` | Destroy Them All | 20 | 6 | `17:46a9` | 12 x 20 | `00` | visible, (2,140) | (18,135) | Kremkoin |
| `11` | `10:4553` | Destroy Them All | 20 | 5 | `17:473f` | 9 x 21 | `00` | visible, (16,15) | (9,12) | Kremkoin |

Objects in room `10`, start (10,18):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 6 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$0d` | Barrel cannon | 4 | `00 03 00 00 00 00` still, fires up by itself | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (11,2) |

Objects in room `11`, start (4,16):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 4 | `01 00` still | - |
| `$15` | Zinger (horizontal) | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (8,3) |

## Notes

- Flag bit 3 (`$08`) makes the Kongs face left at the start.
- Room `11` holds five Zingers and neither a barrel nor an Animal Barrel. Zingers have
  contact class 5, so only a strong attack such as an egg defeats them.

<!-- category Technical articles -->
<!-- category Levels -->
