# Bramble Blast/Technical

<!-- infobox Level id=`$0f`; Header address=`10:4199`; Map address=`18:6d33`; Size=79 x 63 cells; Tileset=5 (bramble); Music=`$16`; Object set=5 -->

How the level Bramble Blast is stored in the USA/Europe version. For a general description
see [Bramble Blast](Bramble-Blast.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$0f`, 79 x 63 cells at `18:6d33` |
| 1-2 | tileset, object set | 5 (bramble), 5 |
| 3 | flags | `00` none |
| 4 | song | `$16`, shared with Bramble Scramble, Screech's Sprint, Jungle Jinx, Klobber Karnage and Animal Antics |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (5,29) |
| 9-10 | after the Star Barrel | (73,58) |
| 11-16 | return from exits | 0: (44,35), 1: (35,7) |
| 17-19 | rooms | 0: `19`, 1: `1a` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$07` | Flitter (vertical) | 1 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (3,52) |
| `$08` | KONG letter | 1 | `01` O | (49,52) |
| `$08` | KONG letter | 1 | `02` N | (69,22) |
| `$08` | KONG letter | 1 | `03` G | (36,7) |
| `$09` | Banana Coin | 2 | - | (16,59), (19,38) |
| `$0a` | DK Coin | 1 | `02` | (58,31) |
| `$0b` | Banana bunch | 2 | - | (6,8), (9,32) |
| `$0d` | Barrel cannon | 27 | `08 01 22 88 10 02` still, spins, fires with A in a pause at straight directions | - |
| `$0d` | Barrel cannon | 15 | `08 01 22 88 10 01` still, spins, fires with A in a pause at diagonal directions | - |
| `$0d` | Barrel cannon | 10 | `08 01 22 88 10 00` still, spins, fires with A | - |
| `$0d` | Barrel cannon | 10 | `0c 01 ff c4 00 02` still, swings from left through down to right, fires with A in a pause at straight directions | - |
| `$0d` | Barrel cannon | 8 | `00 03 00 22 00 00` still, fires up-right by itself | - |
| `$0d` | Barrel cannon | 6 | `00 01 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 6 | `00 01 00 cc 00 00` still, fires left by itself | - |
| `$0d` | Barrel cannon | 5 | `00 01 00 88 00 00` still, fires down by itself | - |
| `$0d` | Barrel cannon | 5 | `00 03 00 ee 00 00` still, fires up-left by itself | - |
| `$0d` | Barrel cannon | 3 | `00 01 00 aa 00 00` still, fires down-left by itself | - |
| `$0d` | Barrel cannon | 3 | `0c 01 00 44 00 00` still, points right, fires with A | - |
| `$0d` | Barrel cannon | 2 | `0c 01 00 66 00 00` still, points down-right, fires with A | - |
| `$0d` | Barrel cannon | 2 | `0c 01 01 c4 00 02` still, swings from left through up to right, fires with A in a pause at straight directions | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 22 00 00` still, fires up-right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 01 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `08 03 22 88 10 00` still, spins, fires with A | - |
| `$11` | Level target | 1 | - | (5,10) |
| `$13` | Flitter (horizontal) | 3 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$14` | Zinger (vertical) | 7 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 6 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (37,25) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (44,6) |
| `$19` | Star barrel | 1 | `00` next start facing right | (73,58) |
| `$1c` | DK Barrel | 3 | - | (4,27), (38,32), (67,26) |
| `$1e` | No-animal sign | 1 | `01 ff 00 00` reward none, animal any | (35,8) |
| - | Single bananas | 96 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `19` | `10:45b3` | Find the Token | 20 | - | `17:4a1e` | 17 x 20 | `00` | visible, (37,25) | (44,35) | Kremkoin |
| `1a` | `10:45bf` | Destroy Them All | 30 | 6 | `17:4af3` | 21 x 15 | `00` | visible, (44,6) | (35,7) | Kremkoin |

Objects in room `19`, start (2,18):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0d` | Barrel cannon | 4 | `08 01 22 88 10 02` still, spins, fires with A in a pause at straight directions | - |
| `$0d` | Barrel cannon | 2 | `08 01 22 88 10 01` still, spins, fires with A in a pause at diagonal directions | - |
| `$14` | Zinger (vertical) | 1 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (12,2) |
| - | Single bananas | 4 | - | - |

Objects in room `1a`, start (3,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$14` | Zinger (vertical) | 2 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 4 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$1d` | Animal barrel | 1 | `03` Squawks | (3,3) |
| `$1e` | No-animal sign | 1 | `01 ff 00 00` reward none, animal any | (5,12) |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (3,11) |

## Notes

- 27 barrels spin with a pause at the four straight directions and 15 with a pause at the
  diagonals (last parameter 2 and 1).
- The brambles have attribute bit 6.

<!-- category Technical articles -->
<!-- category Levels -->
