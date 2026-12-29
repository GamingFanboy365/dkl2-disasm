# Windy Well/Technical

<!-- infobox Level id=`$0b`; Header address=`10:4149`; Map address=`1a:5fd4`; Size=11 x 162 cells; Tileset=3 (mine); Music=`$10`; Object set=3 -->

How the level Windy Well is stored in the USA/Europe version. For a general description
see [Windy Well](Windy-Well.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$0b`, 11 x 162 cells at `1a:5fd4` |
| 1-2 | tileset, object set | 3 (mine), 3 |
| 3 | flags | `00` none |
| 4 | song | `$10`, shared with Kannon's Klaim, Squawks's Shaft, Hothead Hop, Redhot Ride and Fiery Furnace |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$80`, vertical wind, list 0 |
| 7-8 | start | (2,160) |
| 9-10 | after the Star Barrel | (6,84) |
| 11-16 | return from exits | 0: (2,128) |
| 17-19 | rooms | 0: `12` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 5 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 7 | `01 03` turns where the flat floor ends | - |
| `$08` | KONG letter | 1 | `00` K | (6,150) |
| `$08` | KONG letter | 1 | `01` O | (9,119) |
| `$08` | KONG letter | 1 | `02` N | (5,23) |
| `$08` | KONG letter | 1 | `03` G | (10,2) |
| `$09` | Banana Coin | 3 | - | (7,69), (7,91), (9,116) |
| `$0a` | DK Coin | 1 | `02` | (2,73) |
| `$0f` | Hook | 11 | `00` visible | - |
| `$11` | Level target | 1 | - | (5,3) |
| `$12` | Klampon | 2 | `01 03` turns where the flat floor ends | - |
| `$14` | Zinger (vertical) | 27 | `01 00` still | - |
| `$14` | Zinger (vertical) | 2 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 5 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (9,131) |
| `$19` | Star barrel | 1 | - | (6,84) |
| `$1c` | DK Barrel | 4 | - | (4,65), (5,27), (9,154), (10,107) |
| `$2e` | Kannon | 1 | `01 00 3c` cannonballs, delay 60 | (9,70) |
| - | Single bananas | 48 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `12` | `10:455f` | Collect the Stars | 30 | 27 | `17:47c5` | 20 x 8 | `00` | invisible, (9,131) | (2,128) | Kremkoin |

Objects in room `12`, start (10,6):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0d` | Barrel cannon | 3 | `09 03 11 00 f0 00` moves -1 to +1 columns, spins, fires with A | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (11,5) |
| - | Stars | 27 | - | - |

## Notes

- Bit 7 of header byte 6 selects vertical wind, list 0 (`05:4b1b`). `CheckWind`
  (`00:09ec`) puts a Kong into state `$2d`: rise speed -78, with Up -82, with Down -74,
  Left and Right steer.
- Rows with an updraft: 4-17, 25-36, 47-48, 52-53, 57-62, 79-83, 86-98, 100-101, 103-104,
  108-109, 114-123, 132-141, 145-148, 154-156.

<!-- category Technical articles -->
<!-- category Levels -->
