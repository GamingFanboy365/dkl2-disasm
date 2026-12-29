# Slime Climb/Technical

<!-- infobox Level id=`$02`; Header address=`10:4095`; Map address=`18:4000`; Size=30 x 121 cells; Tileset=0 (rigging); Music=`$07`; Object set=0 -->

How the level Slime Climb is stored in the USA/Europe version. For a general description
see [Slime Climb](Slime-Climb.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$02`, 30 x 121 cells at `18:4000` |
| 1-2 | tileset, object set | 0 (rigging), 0 |
| 3 | flags | `40` bit 6 liquid hurts, byte 6 is a liquid list |
| 4 | song | `$07`, shared with Mainbrace Mayhem, Topsail Trouble, Gangplank Galley, Rattle Battle, Lockjaw's Locker, Lava Lagoon and Glimmer's Galleon |
| 5 | liquid row | 119 |
| 6 | liquid motion | `$00`, list 0, rising surface (see Notes) |
| 7-8 | start | (2,118) |
| 9-10 | after the Star Barrel | (4,62) |
| 11-16 | return from exits | 0: (6,25) |
| 17-19 | rooms | 0: `03` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 1 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$01` | Neek | 1 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$02` | Klinger | 3 | `01 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 2 | `00 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 2 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$03` | Kruncha | 2 | `01 03` turns where the flat floor ends | - |
| `$03` | Kruncha | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$05` | Klomp | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$05` | Klomp | 2 | `01 03` turns where the flat floor ends | - |
| `$07` | Flitter (vertical) | 8 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (20,94) |
| `$08` | KONG letter | 1 | `01` O | (10,64) |
| `$08` | KONG letter | 1 | `02` N | (28,31) |
| `$08` | KONG letter | 1 | `03` G | (20,14) |
| `$09` | Banana Coin | 1 | - | (10,56) |
| `$0a` | DK Coin | 1 | `02` | (3,51) |
| `$0b` | Banana bunch | 1 | - | (16,94) |
| `$0c` | Red Balloon | 1 | - | (20,4) |
| `$0d` | Barrel cannon | 2 | `00 00 00 00 00 00` still, fires up by itself | - |
| `$0f` | Hook | 12 | `00` visible | - |
| `$11` | Level target | 1 | - | (28,5) |
| `$13` | Flitter (horizontal) | 2 | `00 00` turns at walls | - |
| `$13` | Flitter (horizontal) | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$14` | Zinger (vertical) | 9 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 4 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$17` | Kaboing | 2 | `01 00 a6 00` jump speed -90, X speed 0 | - |
| `$17` | Kaboing | 1 | `01 00 ba 00` jump speed -70, X speed 0 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (8,31) |
| `$19` | Star barrel | 1 | `00` next start facing right | (4,62) |
| `$1b` | Invincibility barrel | 1 | - | (10,26) |
| `$1c` | DK Barrel | 3 | - | (4,76), (11,115), (16,51) |
| `$2b` | Click-Clack | 5 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$2b` | Click-Clack | 1 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| - | Single bananas | 151 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `03` | `10:44ab` | Find the Token | 25 | - | `17:4141` | 21 x 14 | `00` | visible, (8,31) | (6,25) | Kremkoin |

Objects in room `03`, start (4,7):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$07` | Flitter (vertical) | 2 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (20,11) |
| - | Single bananas | 9 | - | - |

## Notes

- Header byte 6 selects list 0 of `RisingLiquidLists` (`05:4631`). `RisingLiquid0`
  (`05:4635`) has 23 zones of three bytes: the row the player must reach, the new row of
  the surface and a speed mask.
- The surface moves one pixel when `wFrameCounter` AND mask is 0, so mask 0 means every
  frame, 1 every second and 3 every fourth.
- A new zone only starts when the player stands on the ground or is on a rope or a hook
  (states `$0a`-`$0e` and `$20`).
- After a bonus stage or a restart at the Star Barrel the surface is placed three rows
  below the player instead of at the header row (`05:4ca9`).
- While the invincibility timer runs the liquid does not move (`05:4597`).

<!-- category Technical articles -->
<!-- category Levels -->
