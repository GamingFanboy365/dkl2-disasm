# Web Woods/Technical

<!-- infobox Level id=`$0e`; Header address=`10:4185`; Map address=`19:49ed`; Size=255 x 11 cells; Tileset=4 (forest); Music=`$0b`; Object set=4 -->

How the level Web Woods is stored in the USA/Europe version. For a general description see
[Web Woods](Web-Woods.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$0e`, 255 x 11 cells at `19:49ed` |
| 1-2 | tileset, object set | 4 (forest), 4 |
| 3 | flags | `00` none |
| 4 | song | `$0b`, shared with Ghostly Grove, Gusty Glade, Barrel Bayou, Krockhead Klamber and Mudhole Marsh |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,8) |
| 9-10 | after the Star Barrel | (127,3) |
| 11-16 | return from exits | 0: (241,1) |
| 17-19 | rooms | 0: `17` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 11 | `01 03` turns where the flat floor ends | - |
| `$01` | Neek | 4 | `01 00` turns at walls | - |
| `$01` | Neek | 1 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$03` | Kruncha | 3 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 1 | `01 03` turns where the flat floor ends | - |
| `$05` | Klomp | 4 | `01 00` turns at walls | - |
| `$08` | KONG letter | 1 | `00` K | (32,2) |
| `$08` | KONG letter | 1 | `01` O | (97,2) |
| `$08` | KONG letter | 1 | `02` N | (166,4) |
| `$08` | KONG letter | 1 | `03` G | (223,6) |
| `$09` | Banana Coin | 2 | - | (19,2), (244,4) |
| `$0a` | DK Coin | 1 | `02` | (189,8) |
| `$0b` | Banana bunch | 2 | - | (241,2), (242,2) |
| `$11` | Level target | 1 | - | (253,6) |
| `$13` | Flitter (horizontal) | 4 | `01 00` turns at walls | - |
| `$14` | Zinger (vertical) | 10 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 4 | `01 00` still | - |
| `$15` | Zinger (horizontal) | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$17` | Kaboing | 2 | `01 00 ba 00` jump speed -70, X speed 0 | - |
| `$17` | Kaboing | 2 | `01 00 d8 00` jump speed -40, X speed 0 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (232,8) |
| `$19` | Star barrel | 1 | - | (127,3) |
| `$1c` | DK Barrel | 3 | - | (14,3), (133,6), (195,4) |
| `$1d` | Animal barrel | 2 | `05` Squitter | (85,7), (128,3) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (250,6) |
| `$24` | Klobber | 4 | - | - |
| `$31` | Ghost rope | 1 | `00` phase +0 frames | - |
| `$39` | Chest | 1 | `00 0c 00` holds a Red Balloon | (70,6) |
| - | Single bananas | 52 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `17` | `10:459b` | Find the Token | 20 | - | `17:5138` | 20 x 7 | `00` | visible, (232,8) | (241,1) | Kremkoin |

Objects in room `17`, start (3,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 1 | `01 00` still | - |
| `$14` | Zinger (vertical) | 1 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (17,3) |

## Notes

- Both Squitter barrels stand in the second half, before the wide gaps. The sign at
  (250,6) pays a Banana Coin (object `$09`).
- The chest holds object `$0c`, a Red Balloon.

<!-- category Technical articles -->
<!-- category Levels -->
