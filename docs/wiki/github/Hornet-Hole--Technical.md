# Hornet Hole/Technical

<!-- infobox Level id=`$21`; Header address=`10:4301`; Map address=`18:4adb`; Size=76 x 47 cells; Tileset=11 (beehive); Music=`$0e`; Object set=11 -->

How the level Hornet Hole is stored in the USA/Europe version. For a general description
see [Hornet Hole](Hornet-Hole.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$21`, 76 x 47 cells at `18:4adb` |
| 1-2 | tileset, object set | 11 (beehive), 11 |
| 3 | flags | `00` none |
| 4 | song | `$0e`, shared with Rambi Rumble and Parrot Chute Panic |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (7,44) |
| 9-10 | after the Star Barrel | (52,20) |
| 11-16 | return from exits | 0: (39,37) |
| 17-19 | rooms | 0: `37` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$04` | Spiny | 7 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$04` | Spiny | 5 | `01 00` turns at walls | - |
| `$04` | Spiny | 2 | `01 03` turns where the flat floor ends | - |
| `$07` | Flitter (vertical) | 2 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (39,36) |
| `$08` | KONG letter | 1 | `01` O | (71,20) |
| `$08` | KONG letter | 1 | `02` N | (16,11) |
| `$08` | KONG letter | 1 | `03` G | (57,9) |
| `$09` | Banana Coin | 4 | - | (4,23), (20,23), (70,11), (71,11) |
| `$0a` | DK Coin | 1 | `02` | (9,29) |
| `$0b` | Banana bunch | 2 | - | (2,42), (75,3) |
| `$0d` | Barrel cannon | 1 | `00 03 00 ee 00 00` still, fires up-left by itself | - |
| `$0e` | TNT Barrel | 2 | - | (18,45), (19,6) |
| `$0f` | Hook | 16 | `00` visible | - |
| `$11` | Level target | 1 | - | (74,4) |
| `$12` | Klampon | 7 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$12` | Klampon | 2 | `01 03` turns where the flat floor ends | - |
| `$14` | Zinger (vertical) | 6 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$14` | Zinger (vertical) | 2 | `01 00` still | - |
| `$15` | Zinger (horizontal) | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (14,24) |
| `$19` | Star barrel | 1 | `01` next start facing left | (52,20) |
| `$1b` | Invincibility barrel | 1 | - | (39,35) |
| `$1c` | DK Barrel | 3 | - | (17,40), (25,4), (35,15) |
| `$1d` | Animal barrel | 1 | `05` Squitter | (71,19) |
| `$1e` | No-animal sign | 3 | `01 ff 00 00` reward none, animal any | (17,25), (18,12), (18,17) |
| `$26` | Barrel | 1 | - | (39,40) |
| - | Single bananas | 102 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `37` | `10:471b` | Find the Token | 20 | - | `17:5191` | 17 x 16 | `00` | visible, (14,24) | (39,37) | Kremkoin |

Objects in room `37`, start (3,12):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$04` | Spiny | 1 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$12` | Klampon | 1 | `01 03` turns where the flat floor ends | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (14,13) |

## Notes

- Honey is attribute bit 5 of a map tile. A wall with it starts player state `$2c`.
- The Star Barrel has parameter 1, so after losing a life the player starts facing left.

<!-- category Technical articles -->
<!-- category Levels -->
