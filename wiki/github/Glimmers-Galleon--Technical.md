# Glimmer's Galleon/Technical

<!-- infobox Level id=`$26`; Header address=`10:4365`; Map address=`18:6156`; Size=85 x 51 cells; Tileset=12 (ship hold); Music=`$07`; Object set=12 -->

How the level Glimmer's Galleon is stored in the USA/Europe version. For a general
description see [Glimmer's Galleon](Glimmers-Galleon.md). Cells are 32 x 32 pixels,
written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$26`, 85 x 51 cells at `18:6156` |
| 1-2 | tileset, object set | 12 (ship hold), 12 |
| 3 | flags | `88` bit 3 start facing left, bit 7 darkness |
| 4 | song | `$07`, shared with Mainbrace Mayhem, Topsail Trouble, Slime Climb, Gangplank Galley, Rattle Battle, Lockjaw's Locker and Lava Lagoon |
| 5 | liquid row | 3 |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (46,43) |
| 9-10 | after the Star Barrel | (76,11) |
| 11-16 | return from exits | 0: (40,39), 1: (46,2) |
| 17-19 | rooms | 0: `3f`, 1: `40` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$08` | KONG letter | 1 | `00` K | (57,40) |
| `$08` | KONG letter | 1 | `01` O | (31,24) |
| `$08` | KONG letter | 1 | `02` N | (70,14) |
| `$08` | KONG letter | 1 | `03` G | (16,20) |
| `$09` | Banana Coin | 3 | - | (16,4), (28,7), (34,35) |
| `$0a` | DK Coin | 1 | `02` | (70,27) |
| `$0b` | Banana bunch | 8 | - | several |
| `$11` | Level target | 1 | - | (47,3) |
| `$16` | Flotsam | 9 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$16` | Flotsam | 7 | `01 00` turns at walls | - |
| `$16` | Flotsam | 6 | `00 00` turns at walls | - |
| `$16` | Flotsam | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$16` | Flotsam | 1 | `00 01 fe 02` fixed line, -2 to +2 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (73,43) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (59,2) |
| `$19` | Star barrel | 1 | `00` next start facing right | (76,11) |
| `$1c` | DK Barrel | 5 | - | (4,13), (34,29), (36,42), (46,12), (75,34) |
| `$1d` | Animal barrel | 2 | `04` Enguarde | (25,47), (64,15) |
| `$1e` | No-animal sign | 2 | `00 ff 00 00` reward none, animal any | (24,5), (43,5) |
| `$32` | Lockjaw | 4 | `00 01 fe 02` fixed line, -2 to +2 cells | - |
| `$32` | Lockjaw | 4 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$32` | Lockjaw | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$33` | Shuri | 4 | - | - |
| `$35` | Puftup (horizontal) | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$36` | Puftup (vertical) | 6 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$36` | Puftup (vertical) | 3 | `00 00 fc 01 f8 00` rises 4 cells and stays, speed 8 | - |
| `$36` | Puftup (vertical) | 3 | `01 00 fe 01 f8 00` rises 2 cells and stays, speed 8 | - |
| `$36` | Puftup (vertical) | 1 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$37` | Puftup (still) | 2 | `01 00` inflates and deflates on the spot | - |
| `$55` | Light barrel | 6 | `05` 320 frames | (32,4), (39,29), (47,23), (48,33), (53,45), (65,44) |
| `$55` | Light barrel | 6 | `0f` 960 frames | (9,8), (39,8), (50,15), (52,8), (67,35), (79,32) |
| `$55` | Light barrel | 6 | `14` 1280 frames | (7,17), (17,45), (31,15), (39,39), (54,28), (78,11) |
| `$55` | Light barrel | 1 | `19` 1600 frames | (25,31) |
| - | Single bananas | 210 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `3f` | `10:477b` | Collect the Stars | 25 | 40 | `17:59ca` | 12 x 15 | `00` | visible, (73,43) | (40,39) | Kremkoin |
| `40` | `10:4787` | Find the Token | 20 | - | `17:5a87` | 21 x 15 | `00` | visible, (59,2) | (46,2) | Kremkoin |

Objects in room `3f`, start (3,12):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (4,12) |
| - | Stars | 40 | - | - |

Objects in room `40`, start (17,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (3,12) |
| `$55` | Light barrel | 5 | `05` 320 frames | (3,6), (7,12), (8,5), (12,10), (16,4) |
| - | Single bananas | 18 | - | - |

## Notes

- Flag bit 7 selects the dark mode of `UpdateLiquidSplit` (`05:469a`): with the countdown
  `$df6f` at 0 it sets the background palette to `$ff`, all black. Below `$0c` it
  alternates with the normal palette. Sprites are not affected.
- A Light Barrel writes parameter x 4 to `$df6f`: `$05` lasts 320 frames, `$0f` 960, `$14`
  1280 and `$19` 1600.
- Flag bit 3 makes the Kongs face left at the start.
- Pausing also keeps the screen black while the countdown is 0 (`05:49e1`).

<!-- category Technical articles -->
<!-- category Levels -->
