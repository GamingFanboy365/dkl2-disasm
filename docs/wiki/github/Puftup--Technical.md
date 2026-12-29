# Puftup/Technical

<!-- infobox Object types=`$35` horizontal, `$36` vertical, `$37` still; Init=`03:6e2b`, `03:6e40`, `03:6e4d`; Update=`03:6e79`, `03:6e87`; Contact class=2; Sprite sets=`$19`, 10 frames, `$1a`, 5 frames; Spawn records=`10:5df0`, 16 -->

How the Puftup works in the USA/Europe version. For a general description see
[Puftup](Puftup.md).

All types have contact class 2 at all times. Inflating changes only the sprite set, and with
it the hit box:

| Set | To each side | Up | Down |
|--:|--:|--:|--:|
| `$19`, swimming | 8 pixels | 8 | 0 |
| `$1a`, inflating | 12 pixels | 12 | 4 |

## Horizontal, `$35`

A walker without gravity, speed 10. `PuftupTurnAnim` (`03:6f30`) uses frames 6-8.

## Vertical, `$36`

`InitVerticalPatrol` with a speed of 8 up. The slot state remembers the direction, and
`UpdatePuftupVertical` changes the script when the target speed changes its sign:

- **up:** `PuftupInflateAnim` (`03:6edb`) shows frames 0-4 of set `$1a` and holds the last
  one.
- **down:** `PuftupDeflateAnim` (`03:6ee3`) plays them backwards, then swims.

If the speed down is 0, the target speed becomes 0 at the top. The routine returns before
the change of script in that case, so the Puftup stays there and stays inflated.

## Still, `$37`

It shares the update routine. Parameter 1 plus 4 becomes the slot state:

| Parameter 1 | State | Behaviour |
|--:|--:|---|
| 0 | 4 | `PuftupPulseAnim` (`03:6f05`): swims for 72 frames, inflates and deflates for 66 |
| 1 | 5 | inflates once and stays that way |

In state 5 the code at `03:6ed3` writes `$f8` into the terrain result byte in every frame. A
speed of -8 for the byte at `$13` was probably meant.

## Placement

| Type | Setting | Placed |
|--:|---|--:|
| `$35` | one cell to each side, facing left | 14 |
| `$36` | two cells up and down | 9 |
| `$36` | one cell up and down | 6 |
| `$36` | rises four cells and stops | 8 |
| `$36` | rises two cells and stops | 3 |
| `$37` | pulses | 10 |

50 in three levels.

## Unused settings

- Horizontal: two cells (`10:5df0`) and both records facing right (`10:5e00`, `10:5e08`).
- Vertical: the patrols facing right (`10:5e20`, `10:5e28`) and the two-cell rise facing
  right (`10:5e40`).
- Still: both records with parameter 1 = 1 (`10:5e60`, `10:5e68`).

<!-- category Technical articles -->
<!-- category Enemies -->
