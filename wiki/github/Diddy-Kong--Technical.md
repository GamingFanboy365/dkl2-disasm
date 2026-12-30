# Diddy Kong/Technical

<!-- infobox Character=0; State table=`02:4c11`; Animation table=`02:4c6f`; States=47; Acceleration=`$03`, on ice `$34` -->

How Diddy works in the USA/Europe version. For a general description see [Diddy
Kong](Diddy-Kong.md).

## Selection

`wPlayerCharacter` (`$df00`) is 0 for Diddy. `LoadCharacterTables` uses it to pick the state
and animation tables. `hLeadKong` (`$ffac`) keeps the leading Kong while an animal is
active, and `hPartnerPresent` tells whether the other one is along. Select swaps them only
in states `00` (stand) and `23` (swim).

## Speeds

Diddy and Dixie share these values, in 1/16 pixel per frame.

| Value | Use |
|---|---|
| `$19` | walk |
| `$1e` | walk while carrying |
| `$23` | run |
| `$28` | air speed after a jump with B held |
| `$af` | start of a jump (-81) |
| `$9b`, `$91` | bounce off an enemy, the second with A held |

## Differences from Dixie

| | Diddy | Dixie |
|---|---|---|
| Jump, state `05` | `02:4ccd` | `02:5235`, B starts the helicopter spin |
| Fall, state `06` | `02:4d25`, steers at speed `$1e` | `02:52b1`, steers at `$23`, no spin from here |
| Roll, state `04` | stays level for 20 frames after an edge | 5 frames |

Both rolls use `KongRoll` (`02:5150`), which loads `$14` for Diddy and `$05` for Dixie. If
the roll hits an enemy with B held it starts again and gains 10 speed units, as long as the
speed is below 50.

## Sprite sets

| Set | Use | Set | Use |
|---|---|---|---|
| `$47` | walk | `$51` | die |
| `$48` | crouch | `$52` | swim |
| `$49` | climb | `$57` | swim turn |
| `$4a` | turn on a rope | `$58` | turn |
| `$4b` | cartwheel | `$59` | run |
| `$4c` | hook | `$5a` | stand while carrying |
| `$4d` | pick up | `$5b` | idle |
| `$4e` | carry | `$5c` | hang |
| `$4f` | throw | `$60` | jump |
| `$50` | spin | `$77` | cart |

## Unused content

- **Frames no script shows:** `$4a` frame 1, `$4b` frame 0, `$4c` frame 0, `$4d` frames 1
  and 3, `$4f` frames 1, 4 and 7, `$58` frame 1 (a front view) and `$59` frame 8.
- **Helicopter spin:** Diddy's table has an entry for state `09` with Dixie's handler and
  Dixie's sprites. Nothing puts him in that state.
- **Faster falling:** 14 unreachable bytes at `02:4d3d` would allow speed `$2d` in the air
  with Right and B held.

<!-- category Technical articles -->
<!-- category Characters -->
