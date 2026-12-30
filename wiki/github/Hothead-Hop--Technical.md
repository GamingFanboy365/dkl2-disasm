# Hothead Hop/Technical

<!-- infobox Level id=`$18`; Header address=`10:424d`; Map address=`16:7411`; Size=251 x 10 cells; Tileset=8 (volcano); Music=`$10`; Object set=8 -->

How the level Hothead Hop is stored in the USA/Europe version. For a general description
see [Hothead Hop](Hothead-Hop.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$18`, 251 x 10 cells at `16:7411` |
| 1-2 | tileset, object set | 8 (volcano), 8 |
| 3 | flags | `20` bit 5 camera holds its height in some states |
| 4 | song | `$10`, shared with Kannon's Klaim, Squawks's Shaft, Windy Well, Redhot Ride and Fiery Furnace |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (9,7) |
| 9-10 | after the Star Barrel | (118,6) |
| 11-16 | return from exits | 0: (54,2), 1: (224,1) |
| 17-19 | rooms | 0: `28`, 1: `29` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 4 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$03` | Kruncha | 1 | `01 02 fe 02` on the floor, -2 to +2 cells | - |
| `$08` | KONG letter | 1 | `01` O | (158,2) |
| `$08` | KONG letter | 1 | `02` N | (185,7) |
| `$08` | KONG letter | 1 | `03` G | (214,3) |
| `$09` | Banana Coin | 1 | - | (93,4) |
| `$0a` | DK Coin | 1 | `02` | (120,2) |
| `$0b` | Banana bunch | 1 | - | (2,4) |
| `$0d` | Barrel cannon | 1 | `00 00 00 00 00 00` still, fires up by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 00 00 88 00 00` still, fires down by itself | - |
| `$11` | Level target | 1 | - | (246,7) |
| `$12` | Klampon | 5 | `01 00` turns at walls | - |
| `$12` | Klampon | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$12` | Klampon | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$14` | Zinger (vertical) | 2 | `01 00` still | - |
| `$14` | Zinger (vertical) | 2 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 1 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (53,2) |
| `$19` | Star barrel | 1 | `00` next start facing right | (118,6) |
| `$1c` | DK Barrel | 3 | - | (8,4), (69,5), (180,2) |
| `$1d` | Animal barrel | 1 | `05` Squitter | (111,4) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (175,3) |
| `$1f` | Krockhead | 16 | `00` always up | - |
| `$20` | Krockhead (springy) | 4 | - | (93,8), (123,8), (135,8), (233,8) |
| `$24` | Klobber | 3 | - | - |
| `$26` | Barrel | 1 | - | (24,8) |
| `$28` | Rolling barrel | 1 | - | - |
| `$39` | Chest | 1 | `00 08 00` holds the letter K | (77,7) |
| `$39` | Chest | 1 | `00 09 00` holds a Banana Coin | (2,6) |
| `$3a` | Cannonball | 1 | - | (197,8) |
| `$3b` | Bonus cannon | 1 | `01 00` exit 1, visible | (223,4) |
| - | Single bananas | 50 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `28` | `10:4667` | Find the Token | 20 | - | `17:482d` | 18 x 9 | `00` | visible, (53,2) | (54,2) | Kremkoin |
| `29` | `10:4673` | Destroy Them All | 20 | 4 | `17:4894` | 26 x 9 | `00` | cannon, (223,4) | (224,1) | Kremkoin |

Objects in room `28`, start (2,7):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (17,4) |
| - | Single bananas | 9 | - | - |

Objects in room `29`, start (2,7):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$12` | Klampon | 4 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (25,4) |

## Notes

- The letter K is not placed on the map. The chest at (77, 7) has the record `00 08 00`:
  no extra hits, object `$08`, letter 0.
- All 16 normal Krockheads use parameter 0 (always up), so the countdown at `$df6f` plays
  no part here.

<!-- category Technical articles -->
<!-- category Levels -->
