# Rickety Race/Technical

<!-- infobox Level id=`$16`; Header address=`10:4225`; Map address=`16:4484`; Size=255 x 10 cells; Tileset=7 (roller coaster); Music=`$18`; Object set=7 -->

How the level Rickety Race is stored in the USA/Europe version. For a general description
see [Rickety Race](Rickety-Race.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$16`, 255 x 10 cells at `16:4484` |
| 1-2 | tileset, object set | 7 (roller coaster), 7 |
| 3 | flags | `00` none |
| 4 | song | `$18`, shared with Target Terror and Krazy Koaster |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,4) |
| 9-10 | after the Star Barrel | (2,4), unused: no Star Barrel is placed |
| 11-16 | return from exits | none |
| 17-19 | rooms | none |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$06` | Rival cart | 5 | - | (34,3), (85,6), (135,5), (175,4), (200,4) |
| `$08` | KONG letter | 1 | `00` K | (41,1) |
| `$08` | KONG letter | 1 | `01` O | (93,6) |
| `$08` | KONG letter | 1 | `02` N | (157,4) |
| `$08` | KONG letter | 1 | `03` G | (212,6) |
| `$09` | Banana Coin | 2 | - | (77,1), (149,3) |
| `$11` | Level target | 1 | - | (253,3) |
| `$14` | Zinger (vertical) | 1 | `01 00` still | - |
| `$1c` | DK Barrel | 1 | - | (3,2) |
| `$1e` | No-animal sign | 1 | `00 ff 00 00` reward none, animal any | (250,3) |
| `$41` | Coaster car | 1 | - | (6,5) |
| `$4b` | Race DK Coin | 1 | `02` | (251,2) |
| - | Single bananas | 72 | - | - |

## Notes

- `ResetRivalCount` (`05:4dcf`) sets `wRivalCount` to 5. The DK Coin, object `$4b`, stays
  invisible until the count is 0.
- A rival that is created while another one is still on screen removes itself
  (`InitRivalCar`, `03:494c`), so there is never more than one.
- All exits are `$ff`, and the halfway cell repeats the start cell.
- The demo of the title screen (`04:7f54`) is a recording for this level.

<!-- category Technical articles -->
<!-- category Levels -->
