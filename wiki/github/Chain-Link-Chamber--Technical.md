# Chain Link Chamber/Technical

<!-- infobox Level id=`$1f`; Header address=`10:42d9`; Map address=`19:6c68`; Size=16 x 171 cells; Tileset=10 (dungeon); Music=`$1b`; Object set=10 -->

How the level Chain Link Chamber is stored in the USA/Europe version. For a general
description see [Chain Link Chamber](Chain-Link-Chamber.md). Cells are 32 x 32 pixels,
written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$1f`, 16 x 171 cells at `19:6c68` |
| 1-2 | tileset, object set | 10 (dungeon), 10 |
| 3 | flags | `00` none |
| 4 | song | `$1b`, shared with Dungeon Danger and Toxic Tower |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,169) |
| 9-10 | after the Star Barrel | (4,89) |
| 11-16 | return from exits | 0: (4,114), 1: (6,50) |
| 17-19 | rooms | 0: `34`, 1: `35` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 4 | `01 03` turns where the flat floor ends | - |
| `$02` | Klinger | 6 | `00 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 6 | `01 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 2 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$04` | Spiny | 3 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$08` | KONG letter | 1 | `00` K | (13,161) |
| `$08` | KONG letter | 1 | `01` O | (8,132) |
| `$08` | KONG letter | 1 | `02` N | (3,42) |
| `$08` | KONG letter | 1 | `03` G | (12,17) |
| `$09` | Banana Coin | 2 | - | (5,140), (13,101) |
| `$0a` | DK Coin | 1 | `02` | (3,83) |
| `$0b` | Banana bunch | 3 | - | (11,118), (12,95), (13,95) |
| `$11` | Level target | 1 | - | (3,4) |
| `$12` | Klampon | 4 | `01 03` turns where the flat floor ends | - |
| `$14` | Zinger (vertical) | 4 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 1 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 11 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (4,110) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (10,55) |
| `$19` | Star barrel | 1 | - | (4,89) |
| `$1c` | DK Barrel | 4 | - | (6,50), (8,154), (10,89), (13,23) |
| `$29` | Krook (standing) | 3 | `00` facing 0 | - |
| `$29` | Krook (standing) | 3 | `01` facing 1 | - |
| `$2e` | Kannon | 1 | `00 00 3c` cannonballs, delay 60 | (7,20) |
| `$2e` | Kannon | 1 | `01 00 3c` cannonballs, delay 60 | (10,26) |
| `$38` | Zinger (circling) | 4 | `01 00 00 03 01` full circle, step 3, radius 1 | - |
| - | Single bananas | 100 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `34` | `10:46f7` | Collect the Stars | 20 | 16 | `17:5db8` | 20 x 12 | `00` | visible, (4,110) | (4,114) | Kremkoin |
| `35` | `10:4703` | Destroy Them All | 15 | 4 | `17:5e46` | 25 x 9 | `00` | visible, (10,55) | (6,50) | Kremkoin |

Objects in room `34`, start (2,10):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (10,9) |
| - | Stars | 16 | - | - |

Objects in room `35`, start (2,6):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$04` | Spiny | 1 | `01 03` turns where the flat floor ends | - |
| `$17` | Kaboing | 3 | `01 00 d8 00` jump speed -40, X speed 0 | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (22,6) |

## Notes

- Four of the seven circling Zingers (type `$38`) of the game are here. Equal start and
  end angles make them fly full circles.

<!-- category Technical articles -->
<!-- category Levels -->
