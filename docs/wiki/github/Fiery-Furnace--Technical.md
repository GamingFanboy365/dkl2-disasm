# Fiery Furnace/Technical

<!-- infobox Level id=`$1a`; Header address=`10:4275`; Map address=`1a:4001`; Size=255 x 10 cells; Tileset=8 (volcano); Music=`$10`; Object set=8 -->

How the level Fiery Furnace is stored in the USA/Europe version. For a general description
see [Fiery Furnace](Fiery-Furnace.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$1a`, 255 x 10 cells at `1a:4001` |
| 1-2 | tileset, object set | 8 (volcano), 8 |
| 3 | flags | `20` bit 5 camera holds its height in some states |
| 4 | song | `$10`, shared with Kannon's Klaim, Squawks's Shaft, Windy Well, Hothead Hop and Redhot Ride |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,8) |
| 9-10 | after the Star Barrel | (107,3) |
| 11-16 | return from exits | 0: (244,3) |
| 17-19 | rooms | 0: `2b` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$03` | Kruncha | 1 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$03` | Kruncha | 1 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 4 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$07` | Flitter (vertical) | 2 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (62,7) |
| `$08` | KONG letter | 1 | `01` O | (100,5) |
| `$08` | KONG letter | 1 | `02` N | (156,3) |
| `$08` | KONG letter | 1 | `03` G | (219,5) |
| `$09` | Banana Coin | 3 | - | (126,3), (193,7), (194,7) |
| `$0b` | Banana bunch | 2 | - | (144,4), (146,4) |
| `$0d` | Barrel cannon | 8 | `08 03 22 88 10 00` still, spins, fires with A | - |
| `$0d` | Barrel cannon | 3 | `09 03 11 00 f0 00` moves -1 to +1 columns, spins, fires with A | - |
| `$0d` | Barrel cannon | 3 | `12 02 01 44 14 00` moves -0 to +1 rows, turns right, fires with A | - |
| `$0d` | Barrel cannon | 2 | `00 03 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 88 00 00` still, fires down by itself | - |
| `$0d` | Barrel cannon | 1 | `00 03 00 88 00 00` still, fires down by itself | - |
| `$0d` | Barrel cannon | 1 | `12 02 12 44 14 00` moves -1 to +2 rows, turns right, fires with A | - |
| `$10` | Hot-air balloon | 8 | - | - |
| `$11` | Level target | 1 | - | (252,6) |
| `$12` | Klampon | 3 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$12` | Klampon | 2 | `01 00` turns at walls | - |
| `$12` | Klampon | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$12` | Klampon | 1 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$13` | Flitter (horizontal) | 2 | `01 00` turns at walls | - |
| `$14` | Zinger (vertical) | 7 | `01 00` still | - |
| `$14` | Zinger (vertical) | 7 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 1 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$17` | Kaboing | 1 | `01 00 ba 19` jump speed -70, X speed 25 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (234,8) |
| `$19` | Star barrel | 1 | - | (107,3) |
| `$1c` | DK Barrel | 2 | - | (34,4), (112,3) |
| `$1d` | Animal barrel | 1 | `05` Squitter | (116,3) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (169,4) |
| `$24` | Klobber | 6 | - | - |
| `$26` | Barrel | 1 | - | (245,6) |
| `$39` | Chest | 1 | `00 0c 00` holds a Red Balloon | (239,8) |
| - | Single bananas | 58 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `2b` | `10:468b` | Find the Token | 20 | - | `17:4987` | 29 x 9 | `00` | visible, (234,8) | (244,3) | DK Coin |

Objects in room `2b`, start (2,7):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$13` | Flitter (horizontal) | 4 | `01 00` turns at walls | - |
| `$1f` | Krockhead | 6 | `02` up while the countdown runs | - |
| `$3c` | Krockhead barrel | 2 | `05` 320 frames | (3,6), (15,6) |
| `$54` | Bonus DK Coin | 1 | `02` DK Coin | (28,4) |

## Notes

- Flag bit 5 keeps the camera at one height in some player states (`05:5f41`).
- The chest holds object `$0c`, a Red Balloon.
- The bonus prize is object `$54` with parameter 2, a DK Coin. The level itself has no DK
  Coin.

<!-- category Technical articles -->
<!-- category Levels -->
