# King Zing Sting/Technical

<!-- infobox Level id=`$29`; Header address=`10:43a1`; Map address=`17:5f80`; Size=12 x 10 cells; Tileset=11 (beehive); Music=`$23`; Object set=11 -->

How the level King Zing Sting is stored in the USA/Europe version. For a general
description see [King Zing Sting](King-Zing-Sting.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$29`, 12 x 10 cells at `17:5f80` |
| 1-2 | tileset, object set | 11 (beehive), 11 |
| 3 | flags | `00` none |
| 4 | song | `$23`, used by all seven boss levels |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (6,5) |
| 9-10 | after the Star Barrel | (5,4), unused: no Star Barrel is placed |
| 11-16 | return from exits | none |
| 17-19 | rooms | none |

## Objects

Only these objects are placed. Everything else is spawned by the script of the boss.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$1d` | Animal barrel | 1 | `03` Squawks | (6,5) |
| `$45` | King Zing | 1 | - | (6,3) |

## Notes

- `KingZingScript` (`05:7428`) has five flight steps that wait for a hit. `KingZingFly`
  (`05:72f5`) accepts one only while he faces away from the player.
- After the second hit state 3 sets a flag, and `UpdateKingZing` (`05:72a9`) then spawns
  object `$59` every 128 frames.
- The chase (state 1) lasts for a slot timer of `$f0`, 480 frames, with speeds 8, 10, 13
  and 13.

<!-- category Technical articles -->
<!-- category Levels -->
