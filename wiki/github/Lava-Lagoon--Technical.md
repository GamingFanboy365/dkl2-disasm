# Lava Lagoon/Technical

<!-- infobox Level id=`$25`; Header address=`10:4351`; Map address=`16:63f6`; Size=147 x 23 cells; Tileset=12 (ship hold); Music=`$07`; Object set=12 -->

How the level Lava Lagoon is stored in the USA/Europe version. For a general description
see [Lava Lagoon](Lava-Lagoon.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$25`, 147 x 23 cells at `16:63f6` |
| 1-2 | tileset, object set | 12 (ship hold), 12 |
| 3 | flags | `40` bit 6 liquid hurts, byte 6 is a liquid list |
| 4 | song | `$07`, shared with Mainbrace Mayhem, Topsail Trouble, Slime Climb, Gangplank Galley, Rattle Battle, Lockjaw's Locker and Glimmer's Galleon |
| 5 | liquid row | 5 |
| 6 | liquid motion | `$ff`, surface stays still |
| 7-8 | start | (2,4) |
| 9-10 | after the Star Barrel | (76,1) |
| 11-16 | return from exits | 0: (62,2), 1: (88,1) |
| 17-19 | rooms | 0: `3d`, 1: `3e` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$05` | Klomp | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (11,3) |
| `$08` | KONG letter | 1 | `01` O | (23,19) |
| `$08` | KONG letter | 1 | `02` N | (86,11) |
| `$08` | KONG letter | 1 | `03` G | (128,19) |
| `$09` | Banana Coin | 4 | - | (47,2), (50,18), (123,15), (125,8) |
| `$0a` | DK Coin | 1 | `02` | (96,12) |
| `$0b` | Banana bunch | 6 | - | (5,10), (36,9), (59,21), (97,19), (115,15), (141,9) |
| `$11` | Level target | 1 | - | (143,5) |
| `$16` | Flotsam | 9 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$16` | Flotsam | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$16` | Flotsam | 2 | `01 00` turns at walls | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (55,6) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (86,1) |
| `$19` | Star barrel | 1 | `00` next start facing right | (76,1) |
| `$1c` | DK Barrel | 4 | - | (2,2), (42,3), (78,2), (124,1) |
| `$1d` | Animal barrel | 3 | `04` Enguarde | (18,12), (43,15), (129,10) |
| `$1e` | No-animal sign | 2 | `00 ff 00 00` reward none, animal any | (35,7), (140,7) |
| `$1e` | No-animal sign | 1 | `00 0b 00 00` reward banana bunch, animal any | (60,7) |
| `$32` | Lockjaw | 6 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$32` | Lockjaw | 4 | `00 01 fe 02` fixed line, -2 to +2 cells | - |
| `$35` | Puftup (horizontal) | 7 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$36` | Puftup (vertical) | 3 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$37` | Puftup (still) | 2 | `01 00` inflates and deflates on the spot | - |
| `$52` | Clapper | 4 | `19` 1600 frames | (25,5), (41,5), (80,5), (130,5) |
| `$52` | Clapper | 3 | `0f` 960 frames | (4,5), (64,5), (105,5) |
| - | Single bananas | 104 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `3d` | `10:4763` | Find the Token | 20 | - | `17:57f7` | 21 x 15 | `00` | invisible, (55,6) | (62,2) | Kremkoin |
| `3e` | `10:476f` | Find the Token | 20 | - | `17:5915` | 26 x 10 | `00` | visible, (86,1) | (88,1) | Kremkoin |

Objects in room `3d`, start (4,12):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (4,13) |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (18,3) |
| - | Single bananas | 17 | - | - |

Objects in room `3e`, start (2,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$16` | Flotsam | 5 | `01 00` turns at walls | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (24,2) |

## Notes

- Flag bit 6 marks the liquid as harmful and byte 6 = `$ff` means that it does not move.
  `HandlePlayerContact` (`05:4e7c`) hurts the player below the surface while the
  countdown `$df6f` is 0.
- A stomp on Clapper writes parameter x 4 to `$df6f`, which drops every 16 frames: `$0f`
  gives 960 frames, `$19` gives 1600.
- The palette starts to flicker when the countdown is below `$10` (`05:46c2`), which is
  the last 256 frames.
- Enguarde is tested by his character number (4), whatever his position.

<!-- category Technical articles -->
<!-- category Levels -->
