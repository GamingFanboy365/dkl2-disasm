# Barrel Cannon/Technical

<!-- infobox Object type=`$0d`; Init=`03:615b`; Update=`03:61f6`; Contact class=a (enter); Sprite set=`$3d`, 16 frames; Spawn records=`10:6060`-`10:6358`, 96 -->

How barrel cannons work in the USA/Europe version. For a general description see
[Barrel Cannon](Barrel-Cannon.md).

## Parameters

| Parameter | Meaning |
|--:|---|
| 0 | bits 0-1 movement: 0 none, 1 horizontal, 2 vertical. Bits 2-4 aiming mode. Bit 7 invisible until entered |
| 1 | row of `LaunchTable` |
| 2 | for moving barrels the range in cells, high nibble left or up, low nibble right or down. For swinging barrels the low nibble is the turning step |
| 3 | directions, high nibble at rest, low nibble when firing |
| 4 | movement speed |
| 5 | 0 = can fire at any time, else only in a pause: 1 at diagonals, 2 at straight directions |

Directions run from 0 (up) clockwise to 15 and are also the frame number.

## Aiming modes

| Mode | Behaviour | Placed |
|--:|---|--:|
| 0 | turns to the firing direction, waits 7 steps of the slot timer, fires | 150 |
| 1 | Left and Right change the wanted direction by 45 degrees every 8 frames, A fires | 26 |
| 2 | one step every 4 frames, A fires and rounds the direction down to 45 degrees | 108 |
| 3 | steps between the two directions, A fires | 13 |
| 3, step 0 | stays in its direction, A fires | 15 |
| 4 | turns to the firing direction, A fires | 17 |

A pause lasts 10 steps of the slot timer, about 20 frames. The swinging barrels have the
directions 12 and 4 and turn by -1 (11 barrels, through straight down) or +1 (two, through
straight up).

A turning step happens every fourth frame. In mode 3 the step is kept in byte 6 of the extra
data and changes its sign at each end (`03:634f`, `03:635a`).

Six spinning barrels move horizontally at 16 (Fiery Furnace and the bonus room of Windy
Well). The 17 of mode 4 move too, four horizontally at 16 and 13 vertically at 20.

## Launch

`LaunchFromBarrel` (`03:6484`) reads a direction from `LaunchVectors` (`03:6525`, 112 for a
full speed) and a row of `LaunchTable` (`03:6519`).

| Row | Frames without gravity | Frames without steering | Speed | Placed |
|--:|--:|--:|---|--:|
| 0 | 30 | 30 | three quarters | 44 |
| 1 | 100 | 100 | three quarters | 109 |
| 2 | 15 | 0 | three quarters | 38 |
| 3 | 20 | 0 | half | 138 |

The code supports full speed (value 0), but no row has it. After firing, `RearmBarrel`
(`03:6432`) makes the barrel ready again 23 frames later.

## Unused records

55 of the 96 records are not placed. Two groups are missing completely:

- **Hidden barrels** (`10:6160`-`10:6198`): eight with bit 7 set, invisible until the player
  is inside. The code for this is complete.
- **Turning barrels** (`10:61a0`-`10:61b8`): four of mode 0 that point left at rest and turn
  to the right or down before they fire. In all placed barrels of mode 0 the two directions
  are equal, so the turning is never seen.

The other 43 are missing directions, strengths and ranges of the used kinds.

<!-- category Technical articles -->
<!-- category Barrels -->
