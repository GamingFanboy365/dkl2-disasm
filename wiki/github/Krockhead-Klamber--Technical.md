# Krockhead Klamber/Technical

<!-- infobox Level id=`$1c`; Header address=`10:429d`; Map address=`18:57d9`; Size=222 x 9 cells; Tileset=9 (marsh); Music=`$0b`; Object set=9 -->

How the level Krockhead Klamber is stored in the USA/Europe version. For a general
description see [Krockhead Klamber](Krockhead-Klamber.md). Cells are 32 x 32 pixels,
written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$1c`, 222 x 9 cells at `18:57d9` |
| 1-2 | tileset, object set | 9 (marsh), 9 |
| 3 | flags | `20` bit 5 camera holds its height in some states |
| 4 | song | `$0b`, shared with Ghostly Grove, Gusty Glade, Web Woods, Barrel Bayou and Mudhole Marsh |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,6) |
| 9-10 | after the Star Barrel | (113,4) |
| 11-16 | return from exits | 0: (62,2) |
| 17-19 | rooms | 0: `2f` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 3 | `01 03` turns where the flat floor ends | - |
| `$02` | Klinger | 6 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$05` | Klomp | 1 | `01 03` turns where the flat floor ends | - |
| `$07` | Flitter (vertical) | 10 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (36,2) |
| `$08` | KONG letter | 1 | `01` O | (102,7) |
| `$08` | KONG letter | 1 | `02` N | (139,3) |
| `$08` | KONG letter | 1 | `03` G | (183,4) |
| `$09` | Banana Coin | 2 | - | (86,2), (199,3) |
| `$0a` | DK Coin | 1 | `02` | (164,1) |
| `$0b` | Banana bunch | 1 | - | (36,5) |
| `$0c` | Red Balloon | 1 | - | (207,4) |
| `$11` | Level target | 1 | - | (220,6) |
| `$13` | Flitter (horizontal) | 5 | `01 00` turns at walls | - |
| `$13` | Flitter (horizontal) | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$14` | Zinger (vertical) | 3 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 1 | `01 00` still | - |
| `$14` | Zinger (vertical) | 1 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$17` | Kaboing | 2 | `01 00 a6 00` jump speed -90, X speed 0 | - |
| `$17` | Kaboing | 2 | `01 00 ba 00` jump speed -70, X speed 0 | - |
| `$17` | Kaboing | 1 | `01 00 d8 00` jump speed -40, X speed 0 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (61,1) |
| `$19` | Star barrel | 1 | `00` next start facing right | (113,4) |
| `$1c` | DK Barrel | 2 | - | (5,4), (117,4) |
| `$1f` | Krockhead | 19 | `02` up while the countdown runs | - |
| `$3c` | Krockhead barrel | 2 | `0a` 640 frames | (64,4), (92,4) |
| `$3c` | Krockhead barrel | 1 | `05` 320 frames | (122,5) |
| `$3c` | Krockhead barrel | 1 | `0f` 960 frames | (143,4) |
| `$3c` | Krockhead barrel | 1 | `14` 1280 frames | (187,5) |
| - | Single bananas | 46 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `2f` | `10:46bb` | Find the Token | 20 | - | `17:4da3` | 28 x 8 | `00` | visible, (61,1) | (62,2) | Kremkoin |

Objects in room `2f`, start (2,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0d` | Barrel cannon | 6 | `04 03 00 88 00 00` still, rests pointing down, turned with Left and Right, fires with A | - |
| `$0d` | Barrel cannon | 1 | `04 02 00 88 00 00` still, rests pointing down, turned with Left and Right, fires with A | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (27,4) |
| - | Single bananas | 5 | - | - |

## Notes

- All 19 Krockheads use parameter 2: they are up only while the countdown `$df6f` runs. A
  barrel writes parameter x 4 to it, one unit being 64 frames in total.
- The camera code treats levels `$1b`-`$1d` separately: it uses the offset `$d8` instead
  of `$b0` (`05:5d92`).

<!-- category Technical articles -->
<!-- category Levels -->
