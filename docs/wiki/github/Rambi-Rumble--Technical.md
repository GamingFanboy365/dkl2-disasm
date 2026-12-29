# Rambi Rumble/Technical

<!-- infobox Level id=`$22`; Header address=`10:4315`; Map address=`18:50ad`; Size=70 x 61 cells; Tileset=11 (beehive); Music=`$0e`; Object set=11 -->

How the level Rambi Rumble is stored in the USA/Europe version. For a general description
see [Rambi Rumble](Rambi-Rumble.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$22`, 70 x 61 cells at `18:50ad` |
| 1-2 | tileset, object set | 11 (beehive), 11 |
| 3 | flags | `00` none |
| 4 | song | `$0e`, shared with Hornet Hole and Parrot Chute Panic |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,57) |
| 9-10 | after the Star Barrel | (2,40) |
| 11-16 | return from exits | 0: (15,18), 1: (51,24) |
| 17-19 | rooms | 0: `38`, 1: `39` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$03` | Kruncha | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$04` | Spiny | 10 | `01 00` turns at walls | - |
| `$04` | Spiny | 3 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$07` | Flitter (vertical) | 1 | `01 00` still | - |
| `$08` | KONG letter | 1 | `00` K | (34,51) |
| `$08` | KONG letter | 1 | `01` O | (17,33) |
| `$08` | KONG letter | 1 | `02` N | (67,7) |
| `$08` | KONG letter | 1 | `03` G | (51,25) |
| `$09` | Banana Coin | 2 | - | (2,44), (55,37) |
| `$0a` | DK Coin | 1 | `02` | (60,34) |
| `$0b` | Banana bunch | 2 | - | (22,2), (49,37) |
| `$0d` | Barrel cannon | 4 | `00 00 00 44 00 00` still, fires right by itself | - |
| `$0d` | Barrel cannon | 1 | `00 03 00 22 00 00` still, fires up-right by itself | - |
| `$0f` | Hook | 8 | `00` visible | - |
| `$11` | Level target | 1 | - | (45,38) |
| `$12` | Klampon | 4 | `01 00` turns at walls | - |
| `$12` | Klampon | 4 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$12` | Klampon | 3 | `01 03` turns where the flat floor ends | - |
| `$14` | Zinger (vertical) | 8 | `01 00` still | - |
| `$14` | Zinger (vertical) | 2 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 7 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$15` | Zinger (horizontal) | 2 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (25,11) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (48,23) |
| `$19` | Star barrel | 1 | `00` next start facing right | (2,40) |
| `$1c` | DK Barrel | 3 | - | (5,32), (14,20), (21,56) |
| `$1d` | Animal barrel | 1 | `02` Rambi | (55,1) |
| `$1e` | No-animal sign | 1 | `00 0c 00 00` reward Red Balloon, animal any | (58,28) |
| `$26` | Barrel | 1 | - | (13,57) |
| - | Single bananas | 164 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `38` | `10:4727` | Destroy Them All | 25 | 6 | `17:51ff` | 19 x 12 | `00` | visible, (25,11) | (15,18) | Kremkoin |
| `39` | `10:4733` | Collect the Stars | 20 | 10 | `17:526b` | 41 x 12 | `00` | visible, (48,23) | (51,24) | Kremkoin |

Objects in room `38`, start (16,10):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$04` | Spiny | 4 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$12` | Klampon | 2 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$3a` | Cannonball | 2 | - | (8,4), (15,10) |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (16,3) |

Objects in room `39`, start (3,10):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (40,4) |
| - | Stars | 10 | - | - |

## Notes

- Honey is attribute bit 5 of a map tile. A wall with it starts player state `$2c`.
- The No-Animal Sign has reward `$0c`, a Red Balloon. The signs in most other levels give
  a coin (`$09`), a banana bunch (`$0b`) or nothing (`$ff`).

<!-- category Technical articles -->
<!-- category Levels -->
