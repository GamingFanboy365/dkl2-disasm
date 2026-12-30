# Target Terror/Technical

<!-- infobox Level id=`$15`; Header address=`10:4211`; Map address=`16:4001`; Size=255 x 9 cells; Tileset=7 (roller coaster); Music=`$18`; Object set=7 -->

How the level Target Terror is stored in the USA/Europe version. For a general description
see [Target Terror](Target-Terror.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$15`, 255 x 9 cells at `16:4001` |
| 1-2 | tileset, object set | 7 (roller coaster), 7 |
| 3 | flags | `00` none |
| 4 | song | `$18`, shared with Rickety Race and Krazy Koaster |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,4) |
| 9-10 | after the Star Barrel | (130,2) |
| 11-16 | return from exits | 0: (125,1), 1: (234,5) |
| 17-19 | rooms | 0: `23`, 1: `25` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$07` | Flitter (vertical) | 4 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (56,3) |
| `$08` | KONG letter | 1 | `01` O | (70,6) |
| `$08` | KONG letter | 1 | `02` N | (147,5) |
| `$08` | KONG letter | 1 | `03` G | (244,1) |
| `$09` | Banana Coin | 1 | - | (222,3) |
| `$0a` | DK Coin | 1 | `02` | (206,2) |
| `$11` | Level target | 1 | - | (253,3) |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (112,6) |
| `$18` | Bonus barrel | 1 | `01 80` exit 1, invisible | (224,6) |
| `$19` | Star barrel | 1 | `00` next start facing right | (130,2) |
| `$1c` | DK Barrel | 2 | - | (3,2), (135,3) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (250,3) |
| `$41` | Coaster car | 2 | - | (6,5), (130,4) |
| `$4c` | Track switch barrel | 7 | `00` check mark | several |
| `$4c` | Track switch barrel | 4 | `01` cross | (27,3), (68,6), (150,5), (199,4) |
| `$4d` | Track gate | 6 | `01` open while the switch is 0 | (40,4), (73,7), (123,3), (154,6), (195,5), (212,5) |
| `$4d` | Track gate | 5 | `00` open while the switch is 1 | (16,4), (32,4), (92,5), (175,2), (232,6) |
| - | Single bananas | 71 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `23` | `10:462b` | Find the Token | 15 | - | `17:53e6` | 54 x 12 | `00` | invisible, (112,6) | (125,1) | Kremkoin |
| `25` | `10:4643` | Find the Token | 15 | - | `17:55e7` | 43 x 12 | `00` | invisible, (224,6) | (234,5) | Kremkoin |

Objects in room `23`, start (2,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0b` | Banana bunch | 2 | - | (41,6), (42,6) |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (49,8) |
| - | Single bananas | 7 | - | - |

Objects in room `25`, start (2,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 3 | `01 00` still | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (38,9) |
| - | Single bananas | 7 | - | - |

## Notes

- Level number `$15` is tested in the cart code: ground speeds come from row 0-2 of
  `CartSpeedTable` (`02:4b5d`) and air speeds from `CartAirSpeedTable` (`02:4bdf`), one
  row slower than in other levels.
- Each switch barrel, whatever its picture, toggles `wTrackSwitch` once. Gates with
  parameter 0 are open while it is 1, gates with parameter 1 while it is 0. It starts at
  0. Hitting a closed gate toggles it as well (`03:46f0`).
- Many track cells have attribute bit 6, which hurts. `HandlePlayerContact` ignores it for
  character 7, the cart.

<!-- category Technical articles -->
<!-- category Levels -->
