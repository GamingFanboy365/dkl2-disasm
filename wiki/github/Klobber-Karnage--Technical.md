# Klobber Karnage/Technical

<!-- infobox Level id=`$13`; Header address=`10:41e9`; Map address=`1a:4915`; Size=255 x 13 cells; Tileset=6 (jungle); Music=`$16`; Object set=6 -->

How the level Klobber Karnage is stored in the USA/Europe version. For a general
description see [Klobber Karnage](Klobber-Karnage.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$13`, 255 x 13 cells at `1a:4915` |
| 1-2 | tileset, object set | 6 (jungle), 6 |
| 3 | flags | `00` none |
| 4 | song | `$16`, shared with Bramble Blast, Bramble Scramble, Screech's Sprint, Jungle Jinx and Animal Antics |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,6) |
| 9-10 | after the Star Barrel | (122,8) |
| 11-16 | return from exits | 0: (207,5) |
| 17-19 | rooms | 0: `1f` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$03` | Kruncha | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$04` | Spiny | 4 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 3 | `00 03` turns where the flat floor ends | - |
| `$08` | KONG letter | 1 | `00` K | (26,6) |
| `$08` | KONG letter | 1 | `01` O | (83,4) |
| `$08` | KONG letter | 1 | `02` N | (178,7) |
| `$08` | KONG letter | 1 | `03` G | (236,3) |
| `$09` | Banana Coin | 3 | - | (142,1), (153,3), (153,4) |
| `$0d` | Barrel cannon | 13 | `08 03 22 88 10 00` still, spins, fires with A | - |
| `$0d` | Barrel cannon | 6 | `12 02 12 44 14 00` moves -1 to +2 rows, turns right, fires with A | - |
| `$0d` | Barrel cannon | 4 | `00 03 00 88 00 00` still, fires down by itself | - |
| `$0d` | Barrel cannon | 3 | `00 03 00 22 00 00` still, fires up-right by itself | - |
| `$0d` | Barrel cannon | 2 | `11 02 22 00 f0 00` moves -2 to +2 columns, turns up, fires with A | - |
| `$0e` | TNT Barrel | 2 | - | (12,7), (106,9) |
| `$0f` | Hook | 1 | `80` invisible | - |
| `$11` | Level target | 1 | - | (253,6) |
| `$13` | Flitter (horizontal) | 1 | `01 00` turns at walls | - |
| `$13` | Flitter (horizontal) | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$14` | Zinger (vertical) | 6 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$17` | Kaboing | 3 | `01 00 ba 19` jump speed -70, X speed 25 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (202,7) |
| `$19` | Star barrel | 1 | - | (122,8) |
| `$1c` | DK Barrel | 2 | - | (17,3), (132,4) |
| `$24` | Klobber | 23 | - | - |
| - | Single bananas | 94 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `1f` | `10:45fb` | Collect the Stars | 20 | 10 | `17:5c08` | 20 x 9 | `00` | visible, (202,7) | (207,5) | DK Coin |

Objects in room `1f`, start (2,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0d` | Barrel cannon | 4 | `08 03 22 88 10 00` still, spins, fires with A | - |
| `$0d` | Barrel cannon | 1 | `00 03 00 22 00 00` still, fires up-right by itself | - |
| `$0d` | Barrel cannon | 1 | `0c 01 ff c4 00 02` still, swings from left through down to right, fires with A at a stop | - |
| `$54` | Bonus DK Coin | 1 | `02` DK Coin | (18,4) |
| - | Stars | 10 | - | - |

## Notes

- 23 of the 52 Klobbers in worlds 4 to 7 are here.
- The bonus prize is object `$54` with parameter 2, a DK Coin. The level itself has no DK
  Coin.

<!-- category Technical articles -->
<!-- category Levels -->
