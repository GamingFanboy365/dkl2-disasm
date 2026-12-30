# Rolling Barrel/Technical

<!-- infobox Object type=`$28`; Init=`03:5ffc`; Update=`03:6007`; Contact class=9, d when thrown; Sprite set=`$6a`, shared with the barrel; Spawn record=`10:5f98` -->

How the rolling barrel works in the USA/Europe version. For a general description see
[Rolling Barrel](Rolling-Barrel.md).

## States

| State | Behaviour |
|--:|---|
| 0, 1 | rests, carried: `UpdateCarriable` with the values of the plain [Barrel](Barrel--Technical.md) |
| 2 | thrown: flies until terrain bit 0 reports the ground. A hit in the air has no effect on it |
| 3 | rolls |
| 4 | broken |

On landing the facing is taken from the sign of the X speed, and `BarrelRollAnim`
(`03:6068`) sets the target X speed to 40, mirrored with the facing. The speed of the throw
is 65, so the barrel slows down to 40. A Kong runs at 35.

In state 3 a contact only plays a sound and is cleared. Terrain bit 1, a wall, ends the
state with `BarrelBreakAnim`. The object keeps class d from the throw, so `HitObjectWith`
(`05:41eb`) defeats everything in its way. Gravity stays on.

If it breaks while it is carried, `UpdateCarriable` sets state 3 as for all carriable
objects. In this handler state 3 means rolling.

## Script

`BarrelRollAnim` contains the byte `$88`, for which the object interpreter has no command.
It is skipped, and its argument 0 is shown as frame 0. The same byte is in the script of the
barrel fired by Kannon (`03:5ff1`) and in one of the rival coaster rider (`03:4ac4`). For
the player `$88` sets the target Y speed.

<!-- category Technical articles -->
<!-- category Barrels -->
