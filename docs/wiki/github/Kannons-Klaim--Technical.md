# Kannon's Klaim/Technical

<!-- infobox Level id=`$09`; Header address=`10:4121`; Map address=`16:6c36`; Size=15 x 109 cells; Tileset=3 (mine); Music=`$10`; Object set=3 -->

How the level Kannon's Klaim is stored in the USA/Europe version. For a general
description see [Kannon's Klaim](Kannons-Klaim.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$09`, 15 x 109 cells at `16:6c36` |
| 1-2 | tileset, object set | 3 (mine), 3 |
| 3 | flags | `08` bit 3 start facing left |
| 4 | song | `$10`, shared with Squawks's Shaft, Windy Well, Hothead Hop, Redhot Ride and Fiery Furnace |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (13,104) |
| 9-10 | after the Star Barrel | (2,56) |
| 11-16 | return from exits | 0: (2,52) |
| 17-19 | rooms | 0: `0f` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 7 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (14,95) |
| `$08` | KONG letter | 1 | `01` O | (13,61) |
| `$08` | KONG letter | 1 | `02` N | (3,40) |
| `$08` | KONG letter | 1 | `03` G | (3,18) |
| `$09` | Banana Coin | 2 | - | (2,7), (3,16) |
| `$0a` | DK Coin | 1 | `02` | (14,41) |
| `$0d` | Barrel cannon | 25 | `00 03 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 3 | `00 00 00 cc 00 00` still, fires left by itself | - |
| `$0d` | Barrel cannon | 2 | `00 00 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 2 | `00 00 00 88 00 00` still, fires down by itself | - |
| `$0d` | Barrel cannon | 2 | `00 00 00 ee 00 00` still, fires up-left by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 22 00 00` still, fires up-right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `0c 00 00 00 00 00` still, points up, fires with A | - |
| `$0f` | Hook | 7 | `00` visible | - |
| `$11` | Level target | 1 | - | (2,3) |
| `$13` | Flitter (horizontal) | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$14` | Zinger (vertical) | 3 | `01 00` still | - |
| `$15` | Zinger (horizontal) | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (2,51) |
| `$19` | Star barrel | 1 | `00` next start facing right | (2,56) |
| `$1c` | DK Barrel | 2 | - | (11,57), (14,102) |
| `$2e` | Kannon | 1 | `00 00 3c` cannonballs, delay 60 | (3,8) |
| `$34` | Mini-Necky | 1 | `00 01` dives after a delay | - |
| - | Single bananas | 32 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `0f` | `10:453b` | Find the Token | 20 | - | `17:460f` | 12 x 20 | `00` | invisible, (2,51) | (2,52) | Kremkoin |

Objects in room `0f`, start (10,18):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0d` | Barrel cannon | 8 | `00 03 00 00 00 00` still, fires up by itself | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (11,2) |
| - | Single bananas | 1 | - | - |

## Notes

- Flag bit 3 (`$08`) makes the Kongs face left at the start, because the start is at the
  right side of the shaft.

<!-- category Technical articles -->
<!-- category Levels -->
