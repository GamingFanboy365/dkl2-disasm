# Jungle Jinx/Technical

<!-- infobox Level id=`$12`; Header address=`10:41d5`; Map address=`1a:449f`; Size=255 x 13 cells; Tileset=6 (jungle); Music=`$16`; Object set=6 -->

How the level Jungle Jinx is stored in the USA/Europe version. For a general description
see [Jungle Jinx](Jungle-Jinx.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$12`, 255 x 13 cells at `1a:449f` |
| 1-2 | tileset, object set | 6 (jungle), 6 |
| 3 | flags | `00` none |
| 4 | song | `$16`, shared with Bramble Blast, Bramble Scramble, Screech's Sprint, Klobber Karnage and Animal Antics |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (3,7) |
| 9-10 | after the Star Barrel | (125,2) |
| 11-16 | return from exits | 0: (74,3) |
| 17-19 | rooms | 0: `1e` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 2 | `01 00` turns at walls | - |
| `$03` | Kruncha | 6 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$04` | Spiny | 3 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (68,9) |
| `$08` | KONG letter | 1 | `01` O | (126,6) |
| `$08` | KONG letter | 1 | `02` N | (163,5) |
| `$08` | KONG letter | 1 | `03` G | (183,3) |
| `$09` | Banana Coin | 4 | - | (126,9), (183,1), (183,2), (253,5) |
| `$0f` | Hook | 5 | `00` visible | - |
| `$0f` | Hook | 2 | `80` invisible | - |
| `$11` | Level target | 1 | - | (252,7) |
| `$12` | Klampon | 5 | `01 03` turns where the flat floor ends | - |
| `$12` | Klampon | 2 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$13` | Flitter (horizontal) | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$14` | Zinger (vertical) | 8 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 2 | `01 00` still | - |
| `$15` | Zinger (horizontal) | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$17` | Kaboing | 1 | `01 00 ba 19` jump speed -70, X speed 25 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (81,9) |
| `$19` | Star barrel | 1 | - | (125,2) |
| `$1c` | DK Barrel | 3 | - | (31,6), (130,3), (253,4) |
| `$24` | Klobber | 8 | - | - |
| - | Single bananas | 66 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `1e` | `10:45ef` | Find the Token | 10 | - | `17:5bb0` | 25 x 6 | `00` | visible, (81,9) | (74,3) | DK Coin |

Objects in room `1e`, start (2,4):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$13` | Flitter (horizontal) | 5 | `01 00` turns at walls | - |
| `$14` | Zinger (vertical) | 2 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$54` | Bonus DK Coin | 1 | `02` DK Coin | (23,3) |

## Notes

- The bonus prize is object `$54` with parameter 2, a DK Coin. The level itself has no DK
  Coin.

<!-- category Technical articles -->
<!-- category Levels -->
