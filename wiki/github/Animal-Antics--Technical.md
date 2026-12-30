# Animal Antics/Technical

<!-- infobox Level id=`$14`; Header address=`10:41fd`; Map address=`1a:4db9`; Size=233 x 13 cells; Tileset=6 (jungle); Music=`$16`; Object set=6 -->

How the level Animal Antics is stored in the USA/Europe version. For a general description
see [Animal Antics](Animal-Antics.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$14`, 233 x 13 cells at `1a:4db9` |
| 1-2 | tileset, object set | 6 (jungle), 6 |
| 3 | flags | `00` none |
| 4 | song | `$16`, shared with Bramble Blast, Bramble Scramble, Screech's Sprint, Jungle Jinx and Klobber Karnage |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,8) |
| 9-10 | after the Star Barrel | (148,3) |
| 11-16 | return from exits | 0: (155,1) |
| 17-19 | rooms | 0: `20` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 7 | `01 00` turns at walls | - |
| `$01` | Neek | 1 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$04` | Spiny | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$04` | Spiny | 1 | `01 03` turns where the flat floor ends | - |
| `$08` | KONG letter | 1 | `00` K | (41,6) |
| `$08` | KONG letter | 1 | `01` O | (96,3) |
| `$08` | KONG letter | 1 | `02` N | (168,6) |
| `$08` | KONG letter | 1 | `03` G | (194,6) |
| `$09` | Banana Coin | 1 | - | (181,10) |
| `$11` | Level target | 1 | - | (231,7) |
| `$13` | Flitter (horizontal) | 7 | `01 00` turns at walls | - |
| `$14` | Zinger (vertical) | 10 | `01 00` still | - |
| `$14` | Zinger (vertical) | 6 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$17` | Kaboing | 5 | `01 00 ba 19` jump speed -70, X speed 25 | - |
| `$17` | Kaboing | 3 | `01 00 d8 00` jump speed -40, X speed 0 | - |
| `$17` | Kaboing | 1 | `01 00 a6 19` jump speed -90, X speed 25 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (152,10) |
| `$19` | Star barrel | 1 | - | (148,3) |
| `$1c` | DK Barrel | 2 | - | (33,3), (119,6) |
| `$1d` | Animal barrel | 1 | `02` Rambi | (5,7) |
| `$1d` | Animal barrel | 1 | `05` Squitter | (72,8) |
| `$1d` | Animal barrel | 1 | `06` Rattly | (161,8) |
| `$1e` | No-animal sign | 1 | `00 ff 00 02` reward none, animal Rambi | (69,6) |
| `$1e` | No-animal sign | 1 | `00 ff 00 05` reward none, animal Squitter | (156,3) |
| `$1e` | No-animal sign | 1 | `00 ff 00 06` reward none, animal Rattly | (220,5) |
| - | Single bananas | 91 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `20` | `10:4607` | Collect the Stars | 40 | 23 | `17:5c72` | 22 x 8 | `00` | visible, (152,10) | (155,1) | DK Coin |

Objects in room `20`, start (2,6):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$1d` | Animal barrel | 1 | `05` Squitter | (2,4) |
| `$54` | Bonus DK Coin | 1 | `02` DK Coin | (20,5) |
| - | Stars | 23 | - | - |

## Notes

- Each No-Animal Sign accepts one animal only (parameter 3): Rambi `2` at (69,6), Squitter
  `5` at (156,3) and Rattly `6` at (220,5). None has a reward.
- The bonus prize is object `$54` with parameter 2, a DK Coin. The level itself has no DK
  Coin.

<!-- category Technical articles -->
<!-- category Levels -->
