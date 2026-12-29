# Klampon/Technical

<!-- infobox Object type=`$12`; Init=`03:69af`; Update=`03:69bc`; Contact class=3; Sprite set=`$01`, 11 frames; Spawn records=`10:5b08`, 8 -->

How the Klampon works in the USA/Europe version. For a general description see
[Klampon](Klampon.md).

## Setup

`InitKlampon` calls `InitWalker` (`03:7513`) with `KlamponAnim` (`03:69ee`) and picks
contact class 3. `CheckDefeated` accepts a stomp or a strong attack for it. On the player's
side (`05:4f72`) the same class hurts on a roll and on any touch without a stomp. The
walking speed is 12.

## Biting

`UpdateKlampon` looks at the contact bit after `CheckDefeated`. If it is set and
`wContactCooldown` is 0, the Klampon:

1. clears the bit,
2. takes the sign of `wContactX` and turns towards the player,
3. starts `KlamponBiteAnim` (`03:6a18`).

The script stands still and runs three times through frames 0, 2, 4 and 6, 72 frames in all.
Then it jumps back to the walk. It has no effect of its own: hit box and contact class stay
the same, and so does the sprite set.

| Script | Address | Frames |
|---|---|---|
| walk | `03:69ee` | 0-7, 6 frames each |
| turn | `03:6a00` | 8, turn, 8, 9 |
| defeat | `03:6a0c` | 10 |
| bite | `03:6a18` | 0, 2, 4, 6 |

## Placement

| Movement | Range | Placed |
|---|---|--:|
| 0, turns at walls | - | 23 |
| 1, fixed line | one cell to each side | 22 |
| 1, fixed line | two cells to each side | 7 |
| 2, on the floor | one cell to each side | 12 |
| 2, on the floor | two cells to each side | 2 |
| 3, turns where the flat floor ends | - | 36 |

102 in total: 88 in 15 levels and 14 in rooms `0c`, `16`, `29`, `37`, `38` and `3a`. The
unused room `2c` has two more.

## Unused settings

The two records that face right (`10:5b38`, `10:5b40`) are not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
