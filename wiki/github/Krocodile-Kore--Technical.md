# Krocodile Kore/Technical

<!-- infobox Level id=`$2c`; Header address=`10:43dd`; Map address=`1a:5fa9`; Size=8 x 7 cells; Tileset=8 (volcano); Music=`$23`; Object set=8 -->

How the level Krocodile Kore is stored in the USA/Europe version. For a general
description see [Krocodile Kore](Krocodile-Kore.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$2c`, 8 x 7 cells at `1a:5fa9` |
| 1-2 | tileset, object set | 8 (volcano), 8 |
| 3 | flags | `00` none |
| 4 | song | `$23`, used by all seven boss levels |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$02`, horizontal wind, list 2 (no zones) |
| 7-8 | start | (4,5) |
| 9-10 | after the Star Barrel | (4,5), unused: no Star Barrel is placed |
| 11-16 | return from exits | none |
| 17-19 | rooms | none |

## Objects

Boss levels have a single placed object. Everything else is spawned by its script.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$43` | King K. Rool | 1 | - | (6,5) |

## Notes

- Level number `$2c` selects `KRoolScriptKore` (`05:691d`, chosen in `InitKRool`,
  `05:658a`). Three times he inhales while no cannonball exists. A DK Barrel drops after
  the second time.
- The last round supplies one barrel. A single hit wins, and a miss repeats the round. The
  runs reach speed 55.
- Defeat drops a DK Coin (`05:681f`). `SaveLevelCleared` requests an ending for `$2c` and
  `$2d` (`05:4186`), and `ShowEnding` (`05:406e`) picks the sinking isle for `$2c`.
- Header byte 6 selects wind list 2, which holds no zones (`05:4b11`). It is there so that
  the inhaling can write the wind speeds (`05:664e`, 25 towards him).

<!-- category Technical articles -->
<!-- category Levels -->
