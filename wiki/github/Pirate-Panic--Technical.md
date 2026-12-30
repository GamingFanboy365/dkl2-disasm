# Pirate Panic/Technical

<!-- infobox Level id=`$03`; Header address=`10:40a9`; Map address=`16:534d`; Size=189 x 14 cells; Tileset=1 (ship deck); Music=`$09`; Object set=1 -->

How the level Pirate Panic is stored in the USA/Europe version. For a general description
see [Pirate Panic](Pirate-Panic.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$03`, 189 x 14 cells at `16:534d` |
| 1-2 | tileset, object set | 1 (ship deck), 1 |
| 3 | flags | `00` none |
| 4 | song | `$09`, not used by any other level |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,5) |
| 9-10 | after the Star Barrel | (90,5) |
| 11-16 | return from exits | 0: (66,2), 1: (171,9) |
| 17-19 | rooms | 0: `06`, 1: `85` (bit 7 = warp to room `05`) |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 8 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$05` | Klomp | 5 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$05` | Klomp | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$08` | KONG letter | 1 | `00` K | (40,6) |
| `$08` | KONG letter | 1 | `01` O | (79,1) |
| `$08` | KONG letter | 1 | `02` N | (121,6) |
| `$08` | KONG letter | 1 | `03` G | (162,7) |
| `$09` | Banana Coin | 4 | - | (61,2), (147,2), (187,5), (187,6) |
| `$0a` | DK Coin | 1 | `02` | (132,2) |
| `$0b` | Banana bunch | 3 | - | (1,3), (177,7), (187,7) |
| `$0c` | Red Balloon | 3 | - | (79,6), (100,9), (188,7) |
| `$0d` | Barrel cannon | 1 | `00 00 00 88 00 00` still, fires down by itself | - |
| `$0d` | Barrel cannon | 1 | `00 01 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 03 00 22 00 00` still, fires up-right by itself | - |
| `$11` | Level target | 1 | - | (180,9) |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (65,2) |
| `$18` | Bonus barrel | 1 | `01 80` exit 1, invisible | (34,5) |
| `$19` | Star barrel | 1 | `00` next start facing right | (90,5) |
| `$1c` | DK Barrel | 2 | - | (8,5), (115,5) |
| `$24` | Klobber | 2 | - | - |
| `$26` | Barrel | 3 | - | (94,9), (118,7), (124,9) |
| `$27` | Crate | 2 | - | - |
| - | Single bananas | 47 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `06` | `10:44cf` | Find the Token | 20 | - | `17:41f9` | 20 x 13 | `00` | visible, (65,2) | (66,2) | Kremkoin |
| `05` | `10:44c3` | Warp | - | - | `17:41be` | 9 x 7 | `00` | invisible, (34,5) | (171,9) | - |

Objects in room `06`, start (2,10):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (19,2) |

Objects in room `05`, start (3,4):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0b` | Banana bunch | 1 | - | (4,2) |
| `$1a` | Doorway | 1 | `00 03` leaves the room | (6,3) |
| - | Single bananas | 5 | - | - |

## Notes

- Song `$09` is used by this level only. The other ship deck levels use `$07`.
- The warp entrance is in column 34 and the return position in column 171, so it skips the
  halfway barrel (column 90) and all four letters.
- Warp room `05` is shared with [Gangplank Galley](Gangplank-Galley--Technical.md). Both
  levels use it for exit 1.

<!-- category Technical articles -->
<!-- category Levels -->
