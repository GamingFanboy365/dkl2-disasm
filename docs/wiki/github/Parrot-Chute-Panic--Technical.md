# Parrot Chute Panic/Technical

<!-- infobox Level id=`$23`; Header address=`10:4329`; Map address=`19:53d7`; Size=19 x 213 cells; Tileset=11 (beehive); Music=`$0e`; Object set=11 -->

How the level Parrot Chute Panic is stored in the USA/Europe version. For a general
description see [Parrot Chute Panic](Parrot-Chute-Panic.md). Cells are 32 x 32 pixels,
written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$23`, 19 x 213 cells at `19:53d7` |
| 1-2 | tileset, object set | 11 (beehive), 11 |
| 3 | flags | `00` none |
| 4 | song | `$0e`, shared with Hornet Hole and Rambi Rumble |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (9,4) |
| 9-10 | after the Star Barrel | (6,78) |
| 11-16 | return from exits | 0: (2,72), 1: (14,179) |
| 17-19 | rooms | 0: `3a`, 1: `3b` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$03` | Kruncha | 1 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$04` | Spiny | 3 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$07` | Flitter (vertical) | 1 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (6,11) |
| `$08` | KONG letter | 1 | `01` O | (11,28) |
| `$08` | KONG letter | 1 | `02` N | (8,137) |
| `$08` | KONG letter | 1 | `03` G | (16,178) |
| `$09` | Banana Coin | 3 | - | (5,152), (9,125), (11,31) |
| `$0a` | DK Coin | 1 | `02` | (16,72) |
| `$0b` | Banana bunch | 4 | - | (7,11), (8,11), (10,55), (10,160) |
| `$0d` | Barrel cannon | 1 | `00 03 00 00 00 00` still, fires up by itself | - |
| `$0f` | Hook | 4 | `80` invisible | - |
| `$0f` | Hook | 2 | `00` visible | - |
| `$11` | Level target | 1 | - | (4,210) |
| `$12` | Klampon | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$14` | Zinger (vertical) | 51 | `01 00` still | - |
| `$14` | Zinger (vertical) | 3 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 10 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (2,68) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (13,171) |
| `$19` | Star barrel | 1 | - | (6,78) |
| `$1c` | DK Barrel | 2 | - | (8,99), (12,16) |
| `$1d` | Animal barrel | 4 | `03` Squawks | (3,85), (9,11), (12,3), (14,181) |
| `$1e` | No-animal sign | 3 | `01 ff 00 00` reward none, animal any | (4,173), (6,72), (8,210) |
| - | Single bananas | 92 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `3a` | `10:473f` | Find the Token | 20 | - | `17:52f3` | 15 x 14 | `00` | visible, (2,68) | (2,72) | Kremkoin |
| `3b` | `10:474b` | Destroy Them All | 20 | 5 | `17:535f` | 18 x 14 | `00` | visible, (13,171) | (14,179) | Kremkoin |

Objects in room `3a`, start (2,4):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$04` | Spiny | 4 | `01 00` turns at walls | - |
| `$12` | Klampon | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (12,11) |

Objects in room `3b`, start (3,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 5 | `01 00` still | - |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (3,4) |
| `$26` | Barrel | 5 | - | (4,4), (4,12), (7,8), (11,12), (14,10) |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (15,9) |

## Notes

- `02:413b` tests for level `$23` and jumps to `SquawksDescend` (`02:41b0`): no flapping
  and no eggs. Up slows the fall, Down speeds it up.
- The camera offset is `$2d` in this level only (`05:5e7f`), which shows more of the shaft
  below the player.
- The three signs in the level and the one in room `3b` have reward `$ff` (none) and
  accept any animal.

<!-- category Technical articles -->
<!-- category Levels -->
