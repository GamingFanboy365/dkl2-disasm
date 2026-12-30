# Neek/Technical

<!-- infobox Object type=`$01`; Init=`03:696c`; Update=`03:6979`; Contact class=2; Sprite set=`$18`, 12 frames; Spawn records=`10:5a08`, 8, and `10:5d60` -->

How the Neek works in the USA/Europe version. For a general description see [Neek](Neek.md).

## Setup and update

`InitNeek` passes the spawn parameters to `InitWalker` (`03:7513`) with `NeekAnim`
(`03:6987`) and picks contact class 2: a stomp, a roll or a strong attack defeats it.
`UpdateNeek` does two things per frame:

1. `CheckDefeated` with `NeekDefeatAnim` (`03:69a5`).
2. `CheckTurnAround` with `NeekTurnAnim` (`03:6999`).

It is the plainest walker in bank `03`. Klomp uses the same code with other scripts.

| Script | Speed | Frames |
|---|---|---|
| walk | X 15 | 0-7, 6 frames each |
| turn | 0 | 8, turn, 9, 8, 3 frames each |
| defeat | X -35 to -20, Y -67 | 10, 11 |

The hit box reaches 8 pixels to each side and 8 pixels up.

## Placement

| Movement | Range | Placed |
|---|---|--:|
| 0, turns at walls | - | 32 |
| 1, fixed line | one cell to each side | 33 |
| 1, fixed line | two cells to each side | 2 |
| 2, on the floor | one cell to each side | 9 |
| 2, on the floor | two cells to each side | 14 |
| 3, turns where the flat floor ends | - | 34 |

That is 124 in total: 114 in 20 levels, four in room `07` (Gangplank Galley) and six in room
`10` (Squawks's Shaft).

## Unused settings

- `10:5a40`, facing right with movement 3, is not placed.
- `10:5d60` is a second copy of the first record. It is the only entry of object list 14,
  right after the Zinger records, and nothing uses it.

<!-- category Technical articles -->
<!-- category Enemies -->
