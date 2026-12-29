# Barrel/Technical

<!-- infobox Object type=`$26`; Init=`03:6076`; Update=`03:607f`; Contact class=9 (pick up), d when thrown; Sprite set=`$6a`, 9 frames; Spawn record=`10:5f88` -->

How the plain barrel and the shared code of all carriable objects work in the USA/Europe
version. For a general description see [Barrel](Barrel.md).

## Shared code

`InitTntBarrel` (`03:6090`) is the common start of barrels, crates, chests, cannonballs and
Krow's eggs: terrain collision on, class 9. `UpdateCarriable` (`03:7153`) runs the slot
states.

| State | Meaning |
|--:|---|
| 0 | rests. Both X speeds come from `SlopeSpeedTable`, so it slides on steep slopes |
| 1 | carried |
| 2 | thrown |
| 3 | broken |

`TryPickUp` (`02:5b85`) runs in the ground states of the Kongs. With B held it looks for an
object of class 9 in state 0 that is between 6 pixels behind and 28 pixels in front of the
Kong and within 14 pixels vertically, and enters player state `$19`.

While carried, the object follows the frame of the player through eight offset tables
(`03:732d`-`03:7399`), one each for lifting, holding, walking and throwing, for Diddy and
for Dixie. An X offset of `$64` marks the frame of release.

| Player state | Leaves when |
|---|---|
| `$1a`-`$1d` stand, walk, jump, fall | B is let go: state `$1e` throws, or `$1f` puts down if Down is held on the ground |
| any other state | the object drops: state 2 with gravity |

## Throw

On release the object gets class d, X speed 65 in the facing direction and Y speed -20, with
terrain collision and gravity. In state 2 it breaks when it touches the floor or gets a
contact bit.

`HitObjectWith` (`05:41eb`) tests it against other objects. A hit sets the strong attack bit
in classes 2 to 7 and e, in a breakable doorway wall, in a
[Bonus Cannon](Bonus-Barrel--Technical.md) and in a [Click-Clack](Click-Clack.md) lying on
its back. A carried object uses the same test with its own box, which is mirrored with the
player and differs for Diddy and Dixie.

The break routine (`03:7307`) keeps the class. From reading the code, a thrown barrel
therefore still defeats enemies near it until the nine frames of `BarrelBreakAnim`
(`03:60bb`) are over.

## Frames

Frames 0 to 3 are the steps of lifting and frames 5 to 8 are the rolling loop of the
[Rolling Barrel](Rolling-Barrel--Technical.md) and the barrel fired by [Kannon](Kannon.md).
Frame 4 (`1e:43c0`), tipped beyond the end-on view, is not used because the lifting code
stops at frame 3.

## Leftover

`03:7185` is a single `ret` behind an unconditional jump and is never reached.

<!-- category Technical articles -->
<!-- category Barrels -->
