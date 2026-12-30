# Toxic Tower/Technical

<!-- infobox Level id=`$20`; Header address=`10:42ed`; Map address=`19:734d`; Size=19 x 202 cells; Tileset=10 (dungeon); Music=`$1b`; Object set=10 -->

How the level Toxic Tower is stored in the USA/Europe version. For a general description
see [Toxic Tower](Toxic-Tower.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$20`, 19 x 202 cells at `19:734d` |
| 1-2 | tileset, object set | 10 (dungeon), 10 |
| 3 | flags | `48` bit 3 start facing left, bit 6 liquid hurts, byte 6 is a liquid list |
| 4 | song | `$1b`, shared with Dungeon Danger and Chain Link Chamber |
| 5 | liquid row | 201 |
| 6 | liquid motion | `$02`, liquid list, rising surface (see Notes) |
| 7-8 | start | (15,200) |
| 9-10 | after the Star Barrel | (10,110) |
| 11-16 | return from exits | 0: (7,152) |
| 17-19 | rooms | 0: `36` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$02` | Klinger | 5 | `00 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 3 | `01 00 fe 02 f8 19` -2 to +2 cells, speed 8 up, 25 down | - |
| `$02` | Klinger | 3 | `01 00 ff 01 f8 19` -1 to +1 cells, speed 8 up, 25 down | - |
| `$04` | Spiny | 6 | `00 03` turns where the flat floor ends | - |
| `$04` | Spiny | 4 | `01 03` turns where the flat floor ends | - |
| `$08` | KONG letter | 1 | `00` K | (16,179) |
| `$08` | KONG letter | 1 | `01` O | (9,120) |
| `$08` | KONG letter | 1 | `02` N | (4,65) |
| `$08` | KONG letter | 1 | `03` G | (16,22) |
| `$09` | Banana Coin | 3 | - | (10,3), (14,167), (15,82) |
| `$0a` | DK Coin | 1 | `02` | (2,140) |
| `$0b` | Banana bunch | 4 | - | (6,3), (14,82), (14,138), (16,82) |
| `$0c` | Red Balloon | 3 | - | (8,3), (9,3), (10,155) |
| `$0d` | Barrel cannon | 1 | `00 02 00 00 00 00` still, fires up by itself | - |
| `$11` | Level target | 1 | - | (4,4) |
| `$14` | Zinger (vertical) | 15 | `01 00` still | - |
| `$14` | Zinger (vertical) | 5 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$15` | Zinger (horizontal) | 8 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$17` | Kaboing | 3 | `01 00 a6 00` jump speed -90, X speed 0 | - |
| `$17` | Kaboing | 1 | `01 00 ba 00` jump speed -70, X speed 0 | - |
| `$18` | Bonus barrel | 1 | `00 00` exit 0, visible | (7,156) |
| `$19` | Star barrel | 1 | - | (10,110) |
| `$1c` | DK Barrel | 3 | - | (4,196), (5,96), (9,59) |
| `$1d` | Animal barrel | 1 | `03` Squawks | (16,96) |
| `$1d` | Animal barrel | 1 | `05` Squitter | (5,191) |
| `$1d` | Animal barrel | 1 | `06` Rattly | (5,172) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (6,17) |
| `$1e` | No-animal sign | 1 | `00 ff 00 05` reward none, animal Squitter | (10,176) |
| `$1e` | No-animal sign | 1 | `01 ff 00 00` reward none, animal any | (13,116) |
| `$29` | Krook (standing) | 1 | `00` facing 0 | - |
| `$29` | Krook (standing) | 1 | `01` facing 1 | - |
| - | Single bananas | 185 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `36` | `10:470f` | Find the Token | 10 | - | `17:5ebf` | 21 x 9 | `00` | visible, (7,156) | (7,152) | Kremkoin |

Objects in room `36`, start (2,6):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$13` | Flitter (horizontal) | 3 | `01 00` turns at walls | - |
| `$14` | Zinger (vertical) | 5 | `01 00` still | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (18,5) |
| - | Single bananas | 5 | - | - |

## Notes

- Flag bit 6 with header byte 6 = 2 selects `RisingLiquid1` (`05:467b`, code `05:4570`).
  The surface starts at row 201 and hurts on contact.
- Each entry waits until the player stands or climbs at or above a row, then sends the
  surface to a new row:

| Player at row | Surface goes to row | Pixels per frame |
|--:|--:|--:|
| 196 | 194 | 1/2 |
| 192 | 185 | 1/2 |
| 182 | 177 | 1/2 |
| 176 | 174 | 1 |
| 171 | 154 | 1/2 |
| 149 | 135 | 1/4 |
| 130 | 112 | 1/2 |
| 107 | 101 | 1/2 |
| 98 | 18 | 1/2 |
| 16 | 5 | 1/2 |

Row 98 therefore starts a rise without a stop up to row 18. The surface waits while the
player is invincible or dying. After the Star Barrel or a bonus stage it starts near the
player (`05:4ca9`).

<!-- category Technical articles -->
<!-- category Levels -->
