# Ghostly Grove/Technical

<!-- infobox Level id=`$0c`; Header address=`10:415d`; Map address=`19:4000`; Size=255 x 11 cells; Tileset=4 (forest); Music=`$0b`; Object set=4 -->

How the level Ghostly Grove is stored in the USA/Europe version. For a general description
see [Ghostly Grove](Ghostly-Grove.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$0c`, 255 x 11 cells at `19:4000` |
| 1-2 | tileset, object set | 4 (forest), 4 |
| 3 | flags | `00` none |
| 4 | song | `$0b`, shared with Gusty Glade, Web Woods, Barrel Bayou, Krockhead Klamber and Mudhole Marsh |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (3,8) |
| 9-10 | after the Star Barrel | (133,6) |
| 11-16 | return from exits | 0: (201,1) |
| 17-19 | rooms | 0: `14` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$03` | Kruncha | 2 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 3 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$05` | Klomp | 5 | `01 00` turns at walls | - |
| `$05` | Klomp | 2 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$08` | KONG letter | 1 | `00` K | (45,1) |
| `$08` | KONG letter | 1 | `01` O | (102,2) |
| `$08` | KONG letter | 1 | `02` N | (156,4) |
| `$08` | KONG letter | 1 | `03` G | (218,4) |
| `$09` | Banana Coin | 1 | - | (90,2) |
| `$0a` | DK Coin | 1 | `02` | (252,2) |
| `$0b` | Banana bunch | 1 | - | (112,2) |
| `$0f` | Hook | 1 | `80` invisible | - |
| `$11` | Level target | 1 | - | (251,5) |
| `$12` | Klampon | 8 | `01 00` turns at walls | - |
| `$12` | Klampon | 3 | `01 03` turns where the flat floor ends | - |
| `$12` | Klampon | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$14` | Zinger (vertical) | 4 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 1 | `01 00` still | - |
| `$14` | Zinger (vertical) | 1 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (194,7) |
| `$19` | Star barrel | 1 | - | (133,6) |
| `$1c` | DK Barrel | 4 | - | (18,7), (99,7), (146,5), (233,2) |
| `$24` | Klobber | 6 | - | - |
| `$31` | Ghost rope | 14 | `00` phase +0 frames | - |
| `$31` | Ghost rope | 9 | `c0` phase +192 frames | - |
| `$31` | Ghost rope | 6 | `80` phase +128 frames | - |
| `$31` | Ghost rope | 2 | `40` phase +64 frames | - |
| `$39` | Chest | 1 | `00 09 00` holds a Banana Coin | (60,6) |
| - | Single bananas | 93 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `14` | `10:4577` | Find the Token | 10 | - | `17:4fb1` | 29 x 8 | `00` | visible, (194,7) | (201,1) | Kremkoin |

Objects in room `14`, start (2,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 2 | `01 00` still | - |
| `$31` | Ghost rope | 2 | `00` phase +0 frames | - |
| `$31` | Ghost rope | 2 | `80` phase +128 frames | - |
| `$31` | Ghost rope | 2 | `c0` phase +192 frames | - |
| `$31` | Ghost rope | 1 | `40` phase +64 frames | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (26,3) |
| - | Single bananas | 14 | - | - |

## Notes

- 31 of the 32 ghost ropes placed in levels are here. They share one 256-frame cycle, and
  the parameter shifts it: a rope flickers from step `$80`, fades out from `$c0` and
  cannot be held for about the last 32 frames (`03:4c25`).
- The chest holds object `$09` with parameter 0, a Banana Coin.

<!-- category Technical articles -->
<!-- category Levels -->
