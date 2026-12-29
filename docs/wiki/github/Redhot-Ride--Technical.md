# Redhot Ride/Technical

<!-- infobox Level id=`$19`; Header address=`10:4261`; Map address=`16:7852`; Size=226 x 10 cells; Tileset=8 (volcano); Music=`$10`; Object set=8 -->

How the level Redhot Ride is stored in the USA/Europe version. For a general description
see [Redhot Ride](Redhot-Ride.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$19`, 226 x 10 cells at `16:7852` |
| 1-2 | tileset, object set | 8 (volcano), 8 |
| 3 | flags | `20` bit 5 camera holds its height in some states |
| 4 | song | `$10`, shared with Kannon's Klaim, Squawks's Shaft, Windy Well, Hothead Hop and Fiery Furnace |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (7,7) |
| 9-10 | after the Star Barrel | (120,4) |
| 11-16 | return from exits | 0: (139,1) |
| 17-19 | rooms | 0: `2a` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 1 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$03` | Kruncha | 2 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$07` | Flitter (vertical) | 7 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (38,7) |
| `$08` | KONG letter | 1 | `01` O | (108,2) |
| `$08` | KONG letter | 1 | `02` N | (139,2) |
| `$08` | KONG letter | 1 | `03` G | (183,3) |
| `$09` | Banana Coin | 1 | - | (101,7) |
| `$0a` | DK Coin | 1 | `02` | (164,8) |
| `$0c` | Red Balloon | 1 | - | (214,7) |
| `$10` | Hot-air balloon | 20 | - | - |
| `$11` | Level target | 1 | - | (223,7) |
| `$12` | Klampon | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$13` | Flitter (horizontal) | 4 | `01 00` turns at walls | - |
| `$14` | Zinger (vertical) | 11 | `01 00` still | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (129,2) |
| `$19` | Star barrel | 1 | `00` next start facing right | (120,4) |
| `$1c` | DK Barrel | 3 | - | (16,4), (138,4), (196,4) |
| `$1d` | Animal barrel | 1 | `02` Rambi | (67,2) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (117,4) |
| `$24` | Klobber | 5 | - | - |
| `$39` | Chest | 1 | `00 09 00` holds a Banana Coin | (2,8) |
| - | Single bananas | 35 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `2a` | `10:467f` | Collect the Stars | 25 | 18 | `17:4915` | 19 x 9 | `00` | visible, (129,2) | (139,1) | Kremkoin |

Objects in room `2a`, start (2,2):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$10` | Hot-air balloon | 2 | - | - |
| `$1f` | Krockhead | 1 | `00` always up | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (18,2) |
| - | Stars | 18 | - | - |

## Notes

- Three still Zingers in rows 6-8 of column 3 close off the chest at (2, 8). Its record
  `00 09 00` holds a Banana Coin.

<!-- category Technical articles -->
<!-- category Levels -->
