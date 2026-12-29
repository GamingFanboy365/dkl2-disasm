# Flotsam/Technical

<!-- infobox Object type=`$16`; Init=`03:6f3c`; Update=`03:6f51`; Contact class=2; Sprite set=`$1c`, 11 frames; Spawn records=`10:5d98`, 6 -->

How the Flotsam works in the USA/Europe version. For a general description see
[Flotsam](Flotsam.md).

## Setup and update

`InitFlotsam` calls `InitWalker` (`03:7513`) with `FlotsamAnim` (`03:6f5f`) and clears bit 1
of slot byte `$16` afterwards, which removes the gravity. `UpdateFlotsam` calls
`CheckDefeated` and `CheckTurnAround`.

The contact class is 2, as for a Neek. It is the player's side that makes the difference:
from state `23` (swim) on, `UpdatePlayerAttackFlags` (`05:5204`) clears the stomp and roll
flags. Enguarde gets the strong attack flag in states `02` (stab) and `04` (dash) only.

| Script | Address | Speed | Frames |
|---|---|---|---|
| swim | `03:6f5f` | X 10 | 0-5, 6 frames each |
| turn | `03:6f7a` | 0 | 8, 9, 10, turn |
| defeat | `03:6f6f` | X -10, Y -80, later 20 | 6, 7 |

The hit box is flat: 4 pixels to each side and 4 up.

## Placement

| Movement | Range | Left | Right |
|---|---|--:|--:|
| 0, turns at walls | - | 14 | 6 |
| 1, fixed line | one cell to each side | 27 | 0 |
| 1, fixed line | two cells to each side | 44 | 1 |

92 in total: 84 in four levels, three in room `0a` (Arctic Abyss) and five in room `3e`
(Lava Lagoon). The unused room `0e` has three more.

## Unused settings

`10:5db0` (one cell, facing right) is not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
