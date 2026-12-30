# Dixie Kong/Technical

<!-- infobox Character=1; State table=`02:4ee1`; Animation table=`02:4f3f`; States=47; Acceleration=`$03`, on ice `$34` -->

How Dixie works in the USA/Europe version. For a general description see
[Dixie Kong](Dixie-Kong.md). Ground speeds, jump speeds and the choice of the leading Kong
are the same as for [Diddy](Diddy-Kong--Technical.md).

## Helicopter spin

State `09`, `DixieHelicopter` (`02:534c`), with sprite set `$25`. Only `DixieJump`
(`02:5235`, state `05`) enters it, when B is newly pressed. It sets the Y speed to 0 and
writes `$89` to `wPlayerState`.

| Event | Result |
|---|---|
| each frame | target Y speed `$c4`, which gravity turns into sinking at 10 (0.6 pixel per frame) |
| Right (forward) held | target X speed `$23`, the running speed |
| Left (back) held | turns round, X speed 0 |
| B released | state `00`, then `06` because she is in the air |
| ground | state `00`, or `08` on a steep slope |

The jump script (`02:5298`) moves on to state `06` after 45 steps, and earlier if she hits a
ceiling. `DixieFall` (`02:52b1`) does not test B. This is why the spin cannot start late in
a jump, after walking off a ledge (`06`), after a bounce (`15`) or after a barrel launch
(`18`). A jump from a roll or a rope is state `05`, so the spin works there.

## Other differences from Diddy

| | Dixie | Diddy |
|---|---|---|
| Steering while falling (`06`) | `$23` | `$1e` |
| Back held in a jump or fall | real X speed 0 at once | target speed 0 |
| Level flight after a roll off an edge | 5 frames | 20 frames |
| Reach of a held barrel (`05:428e`) | 27 x 28 units | 18 x 27 units |

A unit of the barrel test is two pixels. The roll script (`02:5204`) checks for the ground
after frame 9. In the air it changes to set `$25` until she lands, but the state stays `04`,
so the fall is not slowed.

## Sprite sets

| Set | Use | Set | Use |
|---|---|---|---|
| `$22` | walk | `$2c` | crouch |
| `$23` | run | `$2d` | swim |
| `$24` | idle | `$32` | bounce, launch |
| `$25` | helicopter spin | `$33` | die |
| `$26` | jump, fall, slide | `$3f` | pick up |
| `$27` | turn | `$40` | carry |
| `$28` | climb | `$41` | throw |
| `$29` | turn on a rope | `$42` | stand while carrying |
| `$2a` | roll | `$45` | hook |
| `$2b` | hang | `$56` | swim turn |

Set `$78` is her in the cart. Sets `$14` (wind) and `$74` (honey wall) hold frames for both
Kongs.

## Unused content

- **Frames no script shows:** `$25` frame 1, `$26` frames 0, 1 and 12, `$27` frames 0 and 2,
  `$29` frame 1, `$2a` frames 0 and 3, `$45` frame 0.
- **Faster falling:** 14 unreachable bytes at `02:52c5` would allow speed `$28` in the air
  with Right and B held.
- **World mark:** the map tests bit 7 of the world flags (`02:7732`) to draw Dixie's mark.
  For levels the bit is stored when she clears them first, for worlds nothing sets it.

<!-- category Technical articles -->
<!-- category Characters -->
