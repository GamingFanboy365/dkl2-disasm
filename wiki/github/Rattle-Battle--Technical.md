# Rattle Battle/Technical

<!-- infobox Level id=`$05`; Header address=`10:40d1`; Map address=`18:466c`; Size=228 x 14 cells; Tileset=1 (ship deck); Music=`$07`; Object set=1 -->

How the level Rattle Battle is stored in the USA/Europe version. For a general description
see [Rattle Battle](Rattle-Battle.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$05`, 228 x 14 cells at `18:466c` |
| 1-2 | tileset, object set | 1 (ship deck), 1 |
| 3 | flags | `00` none |
| 4 | song | `$07`, shared with Mainbrace Mayhem, Topsail Trouble, Slime Climb, Gangplank Galley, Lockjaw's Locker, Lava Lagoon and Glimmer's Galleon |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (4,8) |
| 9-10 | after the Star Barrel | (118,3) |
| 11-16 | return from exits | 0: (75,2) |
| 17-19 | rooms | 0: `08` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (13,1) |
| `$08` | KONG letter | 1 | `01` O | (81,2) |
| `$08` | KONG letter | 1 | `02` N | (131,4) |
| `$08` | KONG letter | 1 | `03` G | (200,4) |
| `$09` | Banana Coin | 2 | - | (57,2), (227,3) |
| `$0a` | DK Coin | 1 | `02` | (97,1) |
| `$0b` | Banana bunch | 4 | - | (33,1), (63,4), (141,6), (227,2) |
| `$11` | Level target | 1 | - | (220,7) |
| `$13` | Flitter (horizontal) | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$14` | Zinger (vertical) | 5 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 4 | `01 00` still | - |
| `$15` | Zinger (horizontal) | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$17` | Kaboing | 7 | `01 00 d8 00` jump speed -40, X speed 0 | - |
| `$17` | Kaboing | 4 | `01 00 ba 19` jump speed -70, X speed 25 | - |
| `$17` | Kaboing | 3 | `01 00 a6 19` jump speed -90, X speed 25 | - |
| `$17` | Kaboing | 1 | `01 00 a6 00` jump speed -90, X speed 0 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (67,2) |
| `$19` | Star barrel | 1 | `00` next start facing right | (118,3) |
| `$1c` | DK Barrel | 4 | - | (19,2), (75,4), (124,6), (187,2) |
| `$1d` | Animal barrel | 2 | `06` Rattly | (4,6), (122,6) |
| `$2e` | Kannon | 1 | `01 00 3c` cannonballs, delay 60 | (131,7) |
| `$2e` | Kannon | 1 | `01 01 1e` barrels, delay 30 | (151,6) |
| `$38` | Zinger (circling) | 1 | `01 40 c0 03 ff` half circle, radius 32, step -1 | - |
| - | Single bananas | 73 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `08` | `10:44e7` | Find the Token | 20 | - | `17:42c0` | 16 x 17 | `00` | visible, (67,2) | (75,2) | Kremkoin |

Objects in room `08`, start (2,14):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 6 | `01 00` still | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (15,2) |
| - | Single bananas | 22 | - | - |

## Notes

- The two Kannons differ in parameters 1 and 2: one fires cannonballs with delay `$3c`,
  the other barrels with delay `$1e`.

<!-- category Technical articles -->
<!-- category Levels -->
