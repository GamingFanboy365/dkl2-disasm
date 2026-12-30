# Gusty Glade/Technical

<!-- infobox Level id=`$0d`; Header address=`10:4171`; Map address=`19:452a`; Size=255 x 11 cells; Tileset=4 (forest); Music=`$0b`; Object set=4 -->

How the level Gusty Glade is stored in the USA/Europe version. For a general description
see [Gusty Glade](Gusty-Glade.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$0d`, 255 x 11 cells at `19:452a` |
| 1-2 | tileset, object set | 4 (forest), 4 |
| 3 | flags | `00` none |
| 4 | song | `$0b`, shared with Ghostly Grove, Web Woods, Barrel Bayou, Krockhead Klamber and Mudhole Marsh |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$00`, horizontal wind, list 0 |
| 7-8 | start | (8,6) |
| 9-10 | after the Star Barrel | (108,6) |
| 11-16 | return from exits | 0: (94,3), 1: (160,4) |
| 17-19 | rooms | 0: `15`, 1: `16` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$01` | Neek | 3 | `01 03` turns where the flat floor ends | - |
| `$04` | Spiny | 6 | `01 03` turns where the flat floor ends | - |
| `$08` | KONG letter | 1 | `01` O | (84,4) |
| `$08` | KONG letter | 1 | `03` G | (228,8) |
| `$09` | Banana Coin | 3 | - | (32,3), (127,8), (188,3) |
| `$0a` | DK Coin | 1 | `02` | (206,3) |
| `$0d` | Barrel cannon | 5 | `0c 03 00 00 00 00` still, points up, fires with A | - |
| `$0d` | Barrel cannon | 1 | `00 03 00 22 00 00` still, fires up-right by itself | - |
| `$0f` | Hook | 9 | `00` visible | - |
| `$0f` | Hook | 1 | `80` invisible | - |
| `$11` | Level target | 1 | - | (253,6) |
| `$12` | Klampon | 4 | `01 00` turns at walls | - |
| `$12` | Klampon | 2 | `01 03` turns where the flat floor ends | - |
| `$14` | Zinger (vertical) | 1 | `01 00 fe 02 f8 08` -2 to +2 cells, speed 8 up, 8 down | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (91,8) |
| `$19` | Star barrel | 1 | - | (108,6) |
| `$1c` | DK Barrel | 3 | - | (22,5), (73,2), (115,4) |
| `$1d` | Animal barrel | 1 | `06` Rattly | (2,3) |
| `$1e` | No-animal sign | 1 | `00 09 00 00` reward Banana Coin, animal any | (104,7) |
| `$2b` | Click-Clack | 1 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$2e` | Kannon | 1 | `01 00 3c` cannonballs, delay 60 | (192,7) |
| `$39` | Chest | 1 | `00 08 00` holds the letter K | (40,5) |
| `$39` | Chest | 1 | `00 08 02` holds the letter N | (138,8) |
| `$3a` | Cannonball | 1 | - | (146,7) |
| `$3b` | Bonus cannon | 1 | `01 00` exit 1, visible | (159,7) |
| - | Single bananas | 38 | - | - |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `15` | `10:4583` | Collect the Stars | 20 | 12 | `17:5066` | 21 x 7 | `00` | invisible, (91,8) | (94,3) | Kremkoin |
| `16` | `10:458f` | Destroy Them All | 20 | 5 | `17:50cb` | 24 x 7 | `00` | cannon, (159,7) | (160,4) | Kremkoin |

Objects in room `15`, start (2,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (18,3) |
| - | Stars | 12 | - | - |

Objects in room `16`, start (2,5):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$04` | Spiny | 2 | `01 02 ff 01` on the floor, -1 to +1 cells | - |
| `$12` | Klampon | 1 | `01 03` turns where the flat floor ends | - |
| `$17` | Kaboing | 2 | `01 00 d8 00` jump speed -40, X speed 0 | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (21,3) |

## Notes

- Wind zone list 0 (`05:4ae7`), read by `UpdateWindZone` (`05:4a97`). A zone column is 32
  pixels wide, the same as a map cell. Modes: 1 pushes right (+30 in the air), 2 left
  (-20), 3 changes direction every 128 frames. On the ground a Kong takes an eighth of
  the push.
- Columns: 21-25 left, 29-34 right, 46-51 right, 122-131 right, 146-150 right, 164-174
  alternating, 179-182 right, 198-214, 221-233 and 237-250 alternating.
- The chests hold object `$08` (KONG letter) with parameters 0 and 2, so the K and the N
  have no map marker of their own.
- The five late barrel cannons use swing mode with step 0 and both directions 0. They stay
  pointed up and fire with A.

<!-- category Technical articles -->
<!-- category Levels -->
