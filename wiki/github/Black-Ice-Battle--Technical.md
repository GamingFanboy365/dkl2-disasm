# Black Ice Battle/Technical

<!-- infobox Level id=`$08`; Header address=`10:410d`; Map address=`1a:590d`; Size=17 x 159 cells; Tileset=2 (ice); Music=`$1e`; Object set=2 -->

How the level Black Ice Battle is stored in the USA/Europe version. For a general
description see [Black Ice Battle](Black-Ice-Battle.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$08`, 17 x 159 cells at `1a:590d` |
| 1-2 | tileset, object set | 2 (ice), 2 |
| 3 | flags | `01` bit 0 ice physics |
| 4 | song | `$1e`, shared with Arctic Abyss and Clapper's Cavern |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,4) |
| 9-10 | after the Star Barrel | (6,91) |
| 11-16 | return from exits | 0: (5,35) |
| 17-19 | rooms | 0: `0d` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$04` | Spiny | 6 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 1 | `00 03` turns where the flat floor ends | - |
| `$08` | KONG letter | 1 | `00` K | (9,20) |
| `$08` | KONG letter | 1 | `01` O | (1,60) |
| `$08` | KONG letter | 1 | `02` N | (5,99) |
| `$08` | KONG letter | 1 | `03` G | (4,136) |
| `$09` | Banana Coin | 3 | - | (3,107), (7,77), (14,60) |
| `$0b` | Banana bunch | 4 | - | (1,70), (2,113), (2,114), (14,141) |
| `$0d` | Barrel cannon | 2 | `00 03 00 88 00 00` still, fires down by itself | - |
| `$0f` | Hook | 2 | `80` invisible | - |
| `$11` | Level target | 1 | - | (14,157) |
| `$12` | Klampon | 6 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$12` | Klampon | 3 | `01 03` turns where the flat floor ends | - |
| `$13` | Flitter (horizontal) | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$14` | Zinger (vertical) | 25 | `01 00` still | - |
| `$14` | Zinger (vertical) | 6 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (1,30) |
| `$19` | Star barrel | 1 | - | (6,91) |
| `$1c` | DK Barrel | 2 | - | (2,91), (5,12) |
| `$24` | Klobber | 3 | - | - |
| - | Single bananas | 100 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `0d` | `10:4523` | Find the Token | 15 | - | `17:4531` | 13 x 24 | `09` | visible, (1,30) | (5,35) | DK Coin |

Objects in room `0d`, start (10,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 6 | `01 00` still | - |
| `$15` | Zinger (horizontal) | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$54` | Bonus DK Coin | 1 | `02` DK Coin | (2,21) |
| - | Single bananas | 9 | - | - |

## Notes

- Flag bit 0 selects the ice table (`SlopeSpeedTable.ice`, `00:0926`) and the second
  acceleration pair (`00:1271`). Room `0d` has the same bit set.
- The bonus prize is object `$54` with parameter 2, a DK Coin. The level itself has no DK
  Coin.

<!-- category Technical articles -->
<!-- category Levels -->
