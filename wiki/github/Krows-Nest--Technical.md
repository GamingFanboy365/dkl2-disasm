# Krow's Nest/Technical

<!-- infobox Level id=`$27`; Header address=`10:4379`; Map address=`16:529a`; Size=6 x 5 cells; Tileset=0 (rigging); Music=`$23`; Object set=0 -->

How the level Krow's Nest is stored in the USA/Europe version. For a general description
see [Krow's Nest](Krows-Nest.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$27`, 6 x 5 cells at `16:529a` |
| 1-2 | tileset, object set | 0 (rigging), 0 |
| 3 | flags | `00` none |
| 4 | song | `$23`, used by all seven boss levels |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (3,3) |
| 9-10 | after the Star Barrel | (3,3), unused: no Star Barrel is placed |
| 11-16 | return from exits | none |
| 17-19 | rooms | none |

## Objects

Only these objects are placed. Everything else is spawned by the script of the boss.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$44` | Krow | 1 | - | (5,2) |

## Notes

- `InitKrow` (`05:6a4f`) checks `hWorld`, not the level number: in world 1 it runs
  `KrowScript` (`05:6c8b`), anywhere else Kreepy Krow.
- The script has four swoops that wait for a hit (states 3, 3, 3 and 9), so Krow takes
  four hits.
- The halfway cell is the same as the start cell, because the level has no Star Barrel.

<!-- category Technical articles -->
<!-- category Levels -->
