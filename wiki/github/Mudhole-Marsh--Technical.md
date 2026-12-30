# Mudhole Marsh/Technical

<!-- infobox Level id=`$1d`; Header address=`10:42b1`; Map address=`18:5c68`; Size=254 x 9 cells; Tileset=9 (marsh); Music=`$0b`; Object set=9 -->

How the level Mudhole Marsh is stored in the USA/Europe version. For a general description
see [Mudhole Marsh](Mudhole-Marsh.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$1d`, 254 x 9 cells at `18:5c68` |
| 1-2 | tileset, object set | 9 (marsh), 9 |
| 3 | flags | `20` bit 5 camera holds its height in some states |
| 4 | song | `$0b`, shared with Ghostly Grove, Gusty Glade, Web Woods, Barrel Bayou and Krockhead Klamber |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,6) |
| 9-10 | after the Star Barrel | (111,5) |
| 11-16 | return from exits | 0: (106,1), 1: (210,1) |
| 17-19 | rooms | 0: `30`, 1: `31` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$02` | Klinger | 4 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$05` | Klomp | 1 | `01 03` turns where the flat floor ends | - |
| `$07` | Flitter (vertical) | 13 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (32,6) |
| `$08` | KONG letter | 1 | `01` O | (108,2) |
| `$08` | KONG letter | 1 | `02` N | (158,5) |
| `$08` | KONG letter | 1 | `03` G | (253,4) |
| `$09` | Banana Coin | 1 | - | (11,1) |
| `$0a` | DK Coin | 1 | `02` | (210,2) |
| `$0b` | Banana bunch | 1 | - | (26,7) |
| `$0f` | Hook | 10 | `00` visible | - |
| `$11` | Level target | 1 | - | (250,6) |
| `$13` | Flitter (horizontal) | 11 | `01 00` turns at walls | - |
| `$14` | Zinger (vertical) | 3 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (93,2) |
| `$19` | Star barrel | 1 | `00` next start facing right | (111,5) |
| `$1c` | DK Barrel | 3 | - | (19,4), (76,3), (144,4) |
| `$1f` | Krockhead | 11 | `02` up while the countdown runs | - |
| `$24` | Klobber | 3 | - | - |
| `$2b` | Click-Clack | 2 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$34` | Mini-Necky | 11 | `01 00` dives when the player is near | - |
| `$34` | Mini-Necky | 5 | `01 01` dives after a delay | - |
| `$39` | Chest | 1 | `00 09 00` holds a Banana Coin | (44,4) |
| `$3a` | Cannonball | 1 | - | (174,6) |
| `$3b` | Bonus cannon | 1 | `01 00` exit 1, visible | (200,5) |
| `$3c` | Krockhead barrel | 1 | `05` 320 frames | (155,5) |
| `$3c` | Krockhead barrel | 1 | `0a` 640 frames | (233,5) |
| `$3c` | Krockhead barrel | 1 | `0f` 960 frames | (177,4) |
| - | Single bananas | 40 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `30` | `10:46c7` | Collect the Stars | 20 | 5 | `17:4e48` | 25 x 8 | `00` | visible, (93,2) | (106,1) | Kremkoin |
| `31` | `10:46d3` | Find the Token | 20 | - | `17:4ecf` | 37 x 8 | `00` | cannon, (200,5) | (210,1) | Kremkoin |

Objects in room `30`, start (2,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (24,4) |
| - | Stars | 5 | - | - |

Objects in room `31`, start (2,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$07` | Flitter (vertical) | 7 | `01 00` still | - |
| `$14` | Zinger (vertical) | 3 | `01 00` still | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (36,4) |
| - | Single bananas | 19 | - | - |

## Notes

- All 11 Krockheads use parameter 2 and rise only while the countdown `$df6f` runs.
- Five of the 16 Mini-Neckies dive after a delay (parameter 1), the rest when the player
  is near.
- The camera code treats levels `$1b`-`$1d` separately: it uses the offset `$d8` instead
  of `$b0` (`05:5d92`).

<!-- category Technical articles -->
<!-- category Levels -->
