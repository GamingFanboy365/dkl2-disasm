# Stronghold Showdown/Technical

<!-- infobox Level id=`$2b`; Header address=`10:43c9`; Map address=`19:7ba8`; Size=9 x 5 cells; Tileset=10 (dungeon); Music=`$23`; Object set=10 -->

How the level Stronghold Showdown is stored in the USA/Europe version. For a general
description see [Stronghold Showdown](Stronghold-Showdown.md). Cells are 32 x 32 pixels,
written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$2b`, 9 x 5 cells at `19:7ba8` |
| 1-2 | tileset, object set | 10 (dungeon), 10 |
| 3 | flags | `00` none |
| 4 | song | `$23`, used by all seven boss levels |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,4) |
| 9-10 | after the Star Barrel | (2,4), unused: no Star Barrel is placed |
| 11-16 | return from exits | none |
| 17-19 | rooms | none |

## Objects

Boss levels have a single placed object. Everything else is spawned by its script.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$5b` | Donkey Kong (tied up) | 1 | - | (4,2) |

## Notes

- The only object is the captured Donkey Kong (type `$5b`, `05:748e`, script `05:7500`).
  He hangs, drifts slowly to the left and is pulled up, with song `$02` and then `$14`.
  The script completes the level by itself.

<!-- category Technical articles -->
<!-- category Levels -->
