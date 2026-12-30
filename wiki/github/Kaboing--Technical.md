# Kaboing/Technical

<!-- infobox Object type=`$17`; Init=`03:6f86`; Update=`03:6fb8`; Contact class=2; Sprite set=`$00`, 8 frames; Spawn records=`10:5b50`, 14 -->

How the Kaboing works in the USA/Europe version. For a general description see
[Kaboing](Kaboing.md).

## Setup

`InitKaboing` copies the facing and three parameters from the 8-byte spawn record, sets
terrain collision and gravity (bits 0 and 1 of slot byte `$16`), chooses contact class 2 (a
stomp, a roll or a strong attack defeats it) and starts `KaboingAnim` (`03:701c`).

| Parameter | Meaning | Values in the ROM |
|--:|---|---|
| 0 | facing, 1 = left | 0, 1 |
| 1 | 1 = turn round before each jump | 0, 1 |
| 2 | Y speed of the jump, signed, 1/16 pixel per frame | `$a6` (-90), `$ba` (-70), `$d8` (-40) |
| 3 | X speed of the jump | 0, `$19` (25) |

## Jump cycle

`KaboingAnim` first sets both target speeds to 0, then shows frames 0 to 6 and
holds the last one. `UpdateKaboing` does the rest:

1. When frame 3 appears and the slot state is 0, it sets the state to 1. If parameter 1 is
   set it flips the facing. Then it writes parameter 2 as Y speed and parameter 3 as X speed
   and target, negated when facing left.
2. When the script has reached its state 2 and the terrain result reports ground, the script
   starts again, which stops the movement and repeats the crouch.
3. `CheckDefeated` is called with `KaboingDefeatAnim` (`03:702f`), which uses frame 7.

The forward speed of 25 equals the walking speed of the Kongs.

## Placement

| Setting | Placed |
|---|--:|
| -90, on the spot | 10 |
| -90, forward | 4 |
| -70, on the spot | 9 |
| -70, forward | 15 |
| -40, on the spot | 18 |

That makes 56 in total: 51 in 12 levels, two in room `16` (Gusty Glade) and three in room
`35` (Chain Link Chamber). All of them face left.

## Unused settings

Only five of the 14 records are placed. The unplaced ones are the seven that face right and
the two left-facing ones that turn before each jump (`10:5ba0`, `10:5ba8`). The code for
turning (just before `03:6fe8`) is complete.

<!-- category Technical articles -->
<!-- category Enemies -->
