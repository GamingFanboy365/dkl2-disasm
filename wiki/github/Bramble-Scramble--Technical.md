# Bramble Scramble/Technical

<!-- infobox Level id=`$10`; Header address=`10:41ad`; Map address=`18:745e`; Size=70 x 64 cells; Tileset=5 (bramble); Music=`$16`; Object set=5 -->

How the level Bramble Scramble is stored in the USA/Europe version. For a general
description see [Bramble Scramble](Bramble-Scramble.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$10`, 70 x 64 cells at `18:745e` |
| 1-2 | tileset, object set | 5 (bramble), 5 |
| 3 | flags | `00` none |
| 4 | song | `$16`, shared with Bramble Blast, Screech's Sprint, Jungle Jinx, Klobber Karnage and Animal Antics |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (4,54) |
| 9-10 | after the Star Barrel | (42,28) |
| 11-16 | return from exits | 0: (47,27) |
| 17-19 | rooms | 0: `1b` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$07` | Flitter (vertical) | 1 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (13,59) |
| `$08` | KONG letter | 1 | `01` O | (63,56) |
| `$08` | KONG letter | 1 | `02` N | (32,27) |
| `$08` | KONG letter | 1 | `03` G | (39,17) |
| `$09` | Banana Coin | 4 | - | (15,37), (35,10), (47,21), (65,56) |
| `$0a` | DK Coin | 1 | `02` | (24,18) |
| `$0b` | Banana bunch | 8 | - | several |
| `$11` | Level target | 1 | - | (57,16) |
| `$13` | Flitter (horizontal) | 4 | `01 00` turns at walls | - |
| `$13` | Flitter (horizontal) | 4 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$13` | Flitter (horizontal) | 3 | `00 00` turns at walls | - |
| `$14` | Zinger (vertical) | 18 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 9 | `01 00` still | - |
| `$15` | Zinger (horizontal) | 19 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (51,24) |
| `$19` | Star barrel | 1 | `01` next start facing left | (42,28) |
| `$1c` | DK Barrel | 5 | - | (10,51), (16,10), (20,2), (40,28), (67,45) |
| `$1d` | Animal barrel | 2 | `03` Squawks | (5,31), (48,58) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (28,10) |
| `$1e` | No-animal sign | 1 | `01 ff 00 00` reward none, animal any | (61,30) |
| `$25` | Krook (walking) | 1 | `01 03` turns where the flat floor ends | - |
| `$29` | Krook (standing) | 1 | `00` facing 0 | - |
| `$29` | Krook (standing) | 1 | `01` facing 1 | - |
| `$2b` | Click-Clack | 11 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| - | Single bananas | 123 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `1b` | `10:45cb` | Collect the Stars | 25 | 31 | `17:4b8e` | 21 x 15 | `00` | visible, (51,24) | (47,27) | Kremkoin |

Objects in room `1b`, start (5,12):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (17,11) |
| - | Stars | 31 | - | - |

## Notes

- The Star Barrel has parameter 1, so after losing a life the player starts facing left.
- The brambles have attribute bit 6, the ropes bits 3 (horizontal) and 4 (vertical).

<!-- category Technical articles -->
<!-- category Levels -->
