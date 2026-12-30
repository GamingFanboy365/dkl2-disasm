# Krazy Koaster/Technical

<!-- infobox Level id=`$17`; Header address=`10:4239`; Map address=`19:4ec7`; Size=255 x 13 cells; Tileset=7 (roller coaster); Music=`$18`; Object set=7 -->

How the level Krazy Koaster is stored in the USA/Europe version. For a general description
see [Krazy Koaster](Krazy-Koaster.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$17`, 255 x 13 cells at `19:4ec7` |
| 1-2 | tileset, object set | 7 (roller coaster), 7 |
| 3 | flags | `00` none |
| 4 | song | `$18`, shared with Target Terror and Rickety Race |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (4,4) |
| 9-10 | after the Star Barrel | (132,5) |
| 11-16 | return from exits | 0: (46,6) |
| 17-19 | rooms | 0: `26` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$07` | Flitter (vertical) | 1 | `01 00` still | - |
| `$07` | Flitter (vertical) | 1 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$08` | KONG letter | 1 | `00` K | (45,9) |
| `$08` | KONG letter | 1 | `01` O | (92,6) |
| `$08` | KONG letter | 1 | `02` N | (163,4) |
| `$08` | KONG letter | 1 | `03` G | (215,6) |
| `$09` | Banana Coin | 2 | - | (1,1), (2,1) |
| `$0a` | DK Coin | 1 | `02` | (197,6) |
| `$0b` | Banana bunch | 1 | - | (247,4) |
| `$11` | Level target | 1 | - | (253,5) |
| `$14` | Zinger (vertical) | 12 | `01 00` still | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (44,6) |
| `$19` | Star barrel | 1 | - | (132,5) |
| `$1c` | DK Barrel | 2 | - | (17,6), (136,4) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (250,5) |
| `$41` | Coaster car | 2 | - | (6,5), (132,7) |
| - | Single bananas | 54 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `26` | `10:464f` | Collect the Stars | 20 | 12 | `17:56b1` | 56 x 11 | `00` | invisible, (44,6) | (46,6) | Kremkoin |

Objects in room `26`, start (2,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (49,6) |
| - | Stars | 34 | - | - |

## Notes

- Car speed comes from `CartSpeedTable` (`02:4b5d`), by slope and button. `02:4b21` gives
  Target Terror (`$15`) the row set one step slower than all other levels. Here the
  speeds on flat track and in the air are 35 with Left, 43 with no button and 50 with
  Right. Down a steep slope Right gives up to 55.
- The second car stands at (132,7), in the column where the player starts after the Star
  Barrel.
- The No-Animal Sign at (250,5) ends the ride: it turns the car back into the lead Kong.

<!-- category Technical articles -->
<!-- category Levels -->
