# Flitter/Technical

<!-- infobox Object types=`$07` vertical, `$13` horizontal; Init=`03:6ad9`, `03:6ae6`; Update=`03:6afb`, `03:6b06`; Contact class=2; Sprite set=`$02`, 10 frames; Spawn records=`10:5c70`, 8 -->

How the Flitter works in the USA/Europe version. For a general description see
[Flitter](Flitter.md).

## Two types

| | Vertical, `$07` | Horizontal, `$13` |
|---|---|---|
| Setup | `InitVerticalPatrol` (`03:74e4`) | `InitWalker` (`03:7513`) |
| Movement | `UpdateVerticalPatrol` (`03:7556`) | `CheckTurnAround` (`03:75c5`) |
| Script | `FlitterVerticalAnim` (`03:6b19`) | `FlitterHorizontalAnim` (`03:6b14`) |
| Speed | from the record, 8 up and down | X 10 |

`InitFlitterHorizontal` clears bit 1 of slot byte `$16` after `InitWalker`, so the type has
no gravity. The wing loop shows frames 0-7 for 3 frames each. The turning script reuses
frame 0. Both types have contact class 2 and share `FlitterDefeatAnim` (`03:6b26`): up with
a target speed of -80, then down with 20, frames 8 and 9.

## Placement

| Type | Setting | Placed |
|--:|---|--:|
| `$07` | no range, speed 0: hovers | 58 |
| `$07` | one cell up and down | 3 |
| `$13` | movement 1, one cell to each side | 9 |
| `$13` | movement 1, two cells to each side | 19 |
| `$13` | movement 0, facing left | 56 |
| `$13` | movement 0, facing right | 8 |

153 in total: 132 in 23 levels, 21 in rooms `03`, `1e`, `2b`, `31` and `36`. The unused
rooms `21`, `22` and `24` have six more.

## Leftover parameters

The two records for movement 0 (`10:5ca0`, `10:5ca8`) end in `fd 02 f8 08`. As parameters of
type `$07` that would be a range of three cells up and two down with speeds of 8. Type `$13`
reads none of these bytes in movement 0, so the Flitters fly sideways until a wall stops
them. The Zinger list has the same pair of records, not placed.

## Unused settings

`10:5c80` (vertical, two cells) and `10:5c98` (horizontal, no cell to the left and one to
the right) are not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
