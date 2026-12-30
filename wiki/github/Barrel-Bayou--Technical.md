# Barrel Bayou/Technical

<!-- infobox Level id=`$1b`; Header address=`10:4289`; Map address=`17:5fc6`; Size=245 x 9 cells; Tileset=9 (marsh); Music=`$0b`; Object set=9 -->

How the level Barrel Bayou is stored in the USA/Europe version. For a general description
see [Barrel Bayou](Barrel-Bayou.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$1b`, 245 x 9 cells at `17:5fc6` |
| 1-2 | tileset, object set | 9 (marsh), 9 |
| 3 | flags | `20` bit 5 camera holds its height in some states |
| 4 | song | `$0b`, shared with Ghostly Grove, Gusty Glade, Web Woods, Krockhead Klamber and Mudhole Marsh |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (7,6) |
| 9-10 | after the Star Barrel | (115,4) |
| 11-16 | return from exits | 0: (5,2), 1: (191,1) |
| 17-19 | rooms | 0: `2d`, 1: `2e` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 4 | `01 00` turns at walls | - |
| `$01` | Neek | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$05` | Klomp | 4 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$08` | KONG letter | 1 | `00` K | (24,6) |
| `$08` | KONG letter | 1 | `01` O | (76,7) |
| `$08` | KONG letter | 1 | `02` N | (191,2) |
| `$08` | KONG letter | 1 | `03` G | (212,2) |
| `$09` | Banana Coin | 2 | - | (41,1), (227,4) |
| `$0a` | DK Coin | 1 | `02` | (131,7) |
| `$0d` | Barrel cannon | 8 | `04 03 00 88 00 00` still, rests pointing down, turned with Left and Right, fires with A | - |
| `$0d` | Barrel cannon | 5 | `04 02 00 88 00 00` still, rests pointing down, turned with Left and Right, fires with A | - |
| `$0d` | Barrel cannon | 3 | `00 00 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 3 | `04 00 00 88 00 00` still, rests pointing down, turned with Left and Right, fires with A | - |
| `$0d` | Barrel cannon | 3 | `04 01 00 88 00 00` still, rests pointing down, turned with Left and Right, fires with A | - |
| `$0d` | Barrel cannon | 3 | `12 02 12 44 14 00` moves -1 to +2 rows, turns right, fires with A | - |
| `$0d` | Barrel cannon | 2 | `00 03 00 88 00 00` still, fires down by itself | - |
| `$0d` | Barrel cannon | 2 | `11 02 22 00 f0 00` moves -2 to +2 columns, turns up, fires with A | - |
| `$0d` | Barrel cannon | 1 | `00 03 00 66 00 00` still, fires down-right by itself | - |
| `$0d` | Barrel cannon | 1 | `0c 03 00 88 00 00` still, points down, fires with A | - |
| `$11` | Level target | 1 | - | (243,6) |
| `$13` | Flitter (horizontal) | 3 | `01 00` turns at walls | - |
| `$13` | Flitter (horizontal) | 3 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$14` | Zinger (vertical) | 6 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 3 | `01 00` still | - |
| `$17` | Kaboing | 1 | `01 00 a6 00` jump speed -90, X speed 0 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (2,2) |
| `$19` | Star barrel | 1 | `00` next start facing right | (115,4) |
| `$1c` | DK Barrel | 3 | - | (27,4), (91,4), (177,4) |
| `$1d` | Animal barrel | 1 | `02` Rambi | (109,4) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (162,6) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (191,6) |
| `$1f` | Krockhead | 6 | `00` always up | - |
| `$24` | Klobber | 2 | - | - |
| `$39` | Chest | 1 | `02 0c 00` holds a Red Balloon, 2 extra hits | (60,6) |
| `$3a` | Cannonball | 1 | - | (176,6) |
| `$3b` | Bonus cannon | 1 | `01 00` exit 1, visible | (190,6) |
| - | Single bananas | 38 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `2d` | `10:46a3` | Destroy Them All | 20 | 3 | `17:4d02` | 10 x 8 | `00` | visible, (2,2) | (5,2) | Kremkoin |
| `2e` | `10:46af` | Find the Token | 20 | - | `17:4d41` | 16 x 8 | `00` | cannon, (190,6) | (191,1) | Kremkoin |

Objects in room `2d`, start (5,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 3 | `01 00` still | - |
| `$3a` | Cannonball | 1 | - | (4,5) |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (5,4) |

Objects in room `2e`, start (2,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 2 | `01 00` still | - |
| `$14` | Zinger (vertical) | 1 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$1d` | Animal barrel | 1 | `05` Squitter | (3,4) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (13,5) |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (15,4) |
| - | Single bananas | 9 | - | - |

## Notes

- The camera code treats levels `$1b`-`$1d` separately: it uses the offset `$d8` instead
  of `$b0` (`05:5d92`).
- The only barrels that move by themselves are two horizontal (mode `$11`) and three
  vertical ones (mode `$12`).

<!-- category Technical articles -->
<!-- category Levels -->
