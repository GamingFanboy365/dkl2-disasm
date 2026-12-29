# Red Balloon/Technical

<!-- infobox Object type=`$0c`; Init=`03:6740`; Update=`03:674e`; Contact class=0; Sprite set=`$3b`, 2 frames; Spawn record=`10:5ef0` -->

How the Red Balloon works in the USA/Europe version. For a general description see
[Red Balloon](Red-Balloon.md).

## Behaviour

`RedBalloonAnim` (`03:6773`) sets the target Y speed to -10 (10/16 pixel per frame upwards)
and alternates two frames. There is no trigger: the balloon rises from the moment it is
spawned.

On contact `UpdateRedBalloon` sets the slot state to 1, plays a sound and starts
`RedBalloonPopAnim` (`03:677d`). Its command `$9a` adds 1 to `hLives`, which stops at 255.
Then the eight frames of the puff (set `$3c`) are shown and the object is removed.

## It does not come back

`InitRedBalloon` replaces the marker address in slot bytes 0 and 1 with `$deab`, the dummy
that objects made by code use. Normally `RemoveObject` clears the "taken" flag of a marker
when an object leaves the area unharmed. For the balloon it clears the dummy, so the real
marker stays taken and the balloon does not appear again until the level is loaded anew.
That also happens after a bonus stage.

## Sources

| Source | Balloons |
|---|--:|
| Record `10:5ef0` in 11 levels | 16 |
| Chests with one hit (`10:63d8`) | 2 |
| Chests with three hits (`10:63d0`) | 2 |
| No-animal signs (`10:6498`) | 2 |

Code never spawns the type directly. The other places that add a life are the banana counter
(`00:20b4`) and `GiveLetterLife` (`05:48e3`).

`UpdateLifeHearts` (`05:4408`) draws at most 18 hearts, while the counter behind them goes
on.

<!-- category Technical articles -->
<!-- category Items and objects -->
