# Screech's Sprint/Technical

<!-- infobox Level id=`$11`; Header address=`10:41c1`; Map address=`1a:5203`; Size=91 x 56 cells; Tileset=5 (bramble); Music=`$16`; Object set=5 -->

How the level Screech's Sprint is stored in the USA/Europe version. For a general
description see [Screech's Sprint](Screechs-Sprint.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$11`, 91 x 56 cells at `1a:5203` |
| 1-2 | tileset, object set | 5 (bramble), 5 |
| 3 | flags | `00` none |
| 4 | song | `$16`, shared with Bramble Blast, Bramble Scramble, Jungle Jinx, Klobber Karnage and Animal Antics |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (6,51) |
| 9-10 | after the Star Barrel | (77,48) |
| 11-16 | return from exits | 0: (31,49) |
| 17-19 | rooms | 0: `1c` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$08` | KONG letter | 1 | `00` K | (84,35) |
| `$08` | KONG letter | 1 | `01` O | (72,5) |
| `$08` | KONG letter | 1 | `02` N | (57,15) |
| `$08` | KONG letter | 1 | `03` G | (36,36) |
| `$09` | Banana Coin | 5 | - | (19,31), (33,20), (36,4), (79,37), (87,48) |
| `$0a` | DK Coin | 1 | `02` | (31,11) |
| `$0b` | Banana bunch | 2 | - | (19,22), (28,22) |
| `$11` | Level target | 1 | - | (12,40) |
| `$14` | Zinger (vertical) | 20 | `01 00` still | - |
| `$14` | Zinger (vertical) | 14 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 14 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (28,53) |
| `$19` | Star barrel | 1 | - | (77,48) |
| `$1c` | DK Barrel | 3 | - | (31,50), (52,4), (85,45) |
| `$1d` | Animal barrel | 1 | `03` Squawks | (80,48) |
| `$1e` | No-animal sign | 1 | `01 ff 00 00` reward none, animal any | (16,40) |
| `$24` | Klobber | 2 | - | - |
| `$2b` | Click-Clack | 3 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$5f` | Screech | 1 | - | (82,47) |
| - | Single bananas | 186 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `1c` | `10:45d7` | Find the Token | 20 | - | `17:4c47` | 26 x 15 | `00` | visible, (28,53) | (31,49) | Kremkoin |

Objects in room `1c`, start (4,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$15` | Zinger (horizontal) | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$2b` | Click-Clack | 3 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (3,11) |

## Notes

- Screech (type `$5f`, `03:4253`) waits until the player is Squawks and in reach, then
  follows `ScreechPath` (`03:4365`): 47 steps of direction bits and frames, 7829 frames
  in all.
- If the path ends first, the player loses a life. The race is over when the sign at
  (16,40) turns Squawks back into a Kong. Songs: `$11` race, `$02` won, `$06` lost.

<!-- category Technical articles -->
<!-- category Levels -->
