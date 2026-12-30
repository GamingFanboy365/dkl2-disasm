# Track Switch/Technical

<!-- infobox Object types=`$4c` barrel, `$4d` gate; Init=`03:57a0`, `03:46d5`; Update=`03:57b2`, `03:46f0`; Contact class=0 barrel, 5 closed gate; Sprite sets=`$70`, `$84`; Spawn records=`10:5fc8`-`10:5fe0` -->

How the switches and gates of Target Terror work in the USA/Europe version. For a general
description see [Track Switch](Track-Switch.md).

## Parameters

| Type | Parameter 0 | Parameter 1 |
|---|---|---|
| `$4c` barrel | check mark, frame 1 | cross, frame 0 |
| `$4d` gate | open while the switch is 1 | open while the switch is 0 |

The switch is `wTrackSwitch` (`$c5ef`). It is 0 at the start of a level and after a restart
at the Star Barrel. `UpdateTrackBarrel` inverts it once per barrel, whatever the parameter
is.

## Gates

| Slot state | Meaning | Contact class |
|--:|---|--:|
| 0 | closed | 5 |
| 1 | open | 0 |
| 2 | moving | 0 |

Opening and closing moves the gate at 4 pixels per frame for 12 frames. A contact in state 0
inverts the switch too, and the class drops to 0 at once.

## Layout

| X of the barrel | Mark | X of the gate | Gate |
|--:|---|--:|--:|
| 398 | check | 536 | 0 |
| 878 | cross | 1048 | 0 |
| 1166 | check | 1304 | 1 |
| 2190 | cross | 2360 | 1 |
| 2862 | check | 2968 | 0 |
| 3758 | check | 3960 | 1 |
| 4814 | cross | 4952 | 1 |
| 5550 | check | 5624 | 0 |
| 6030 | check | 6264 | 1 |
| 6382 | cross | 6808 | 1 |
| 7342 | check | 7448 | 0 |

With every check mark hit and every cross avoided, the switch has the right value at all 11
gates. The Star Barrel is at X 4174, and the correct value there is 0, the same as after a
restart.

## Dead code

`03:4746` and `03:474f` compare the state with 2, but the tests for zero before them have
already returned in that case.

## Unused

Frame 2 of set `$70`, a barrel with a minus sign, is not shown by any script or handler in
bank 03.

<!-- category Technical articles -->
<!-- category Barrels -->
