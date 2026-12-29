# Klomp/Technical

<!-- infobox Object type=`$05`; Init=`03:6a94`; Update=`03:6aa1`; Contact class=2; Sprite set=`$03`, 10 frames; Spawn records=`10:5ac8`, 8 -->

How the Klomp works in the USA/Europe version. For a general description see
[Klomp](Klomp.md).

## Setup and update

`InitKlomp` calls `InitWalker` (`03:7513`) with `KlompAnim` (`03:6aaf`) and picks contact
class 2: a stomp, a roll or a strong attack defeats it. `UpdateKlomp` calls `CheckDefeated`
and `CheckTurnAround`, exactly like `UpdateNeek`.

| Script | Address | Speed | Frames |
|---|---|---|---|
| walk | `03:6aaf` | X 7 | 0-7, 6 frames each |
| turn | `03:6ac1` | 0 | 1, turn, 1, 0 |
| defeat | `03:6acd` | X -20 to -10, Y -57 | 8, 9 |

No other enemy walks more slowly than 7. Next come Krook with 8 and a calm Kruncha with 10.
Unlike most walkers Klomp has no frames of its own for the turn. The hit box reaches 8 pixels
to each side and 24 up.

## Placement

| Movement | Range | Placed |
|---|---|--:|
| 0, turns at walls | - | 9 |
| 1, fixed line | one cell to each side | 19 |
| 1, fixed line | two cells to each side | 10 |
| 2, on the floor | two cells to each side | 2 |
| 3, turns where the flat floor ends | - | 4 |

44 in total: 42 in 13 levels and two in room `07` (Gangplank Galley). All of them face left.

## Unused settings

`10:5ae0` (movement 2, one cell) and the two records that face right (`10:5af8`, `10:5b00`)
are not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
