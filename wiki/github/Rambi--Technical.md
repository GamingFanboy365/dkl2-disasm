# Rambi/Technical

<!-- infobox Character=2; State table=`02:4467`; Animation table=`02:44bf`; Acceleration=ground `$13`, air `$03`, ice `$35`; Sprite sets=`$53`, `$54`, `$55`, `$87` -->

How Rambi works in the USA/Europe version. For a general description see [Rambi](Rambi.md).

## States

| State | Handler | Notes |
|--:|---|---|
| `00` | `02:454e` | stand. Any contact reported by the engine starts `04` |
| `02`, `03` | `02:45be` | run, speed `$19`, with B `$23`. Contact starts `04` here too |
| `04` | `02:466f` | horn attack, also entered with B |
| `05`, `06`, `07` | `02:4691`, `02:46ab`, `02:46ba` | jump, fall, land. They wrap the handlers of Diddy |
| `0a` | `02:4517` | charge up |
| `15` | `02:45a3` | bounce |

Turning, sliding, dying, knockback and barrels use the handlers of the Kongs. States `23`
and `24` (swimming) are filled in as well, but `CheckPlayerInLiquid` (`05:608a`) starts
swimming only for the Kongs.

## Charge

`Anim_Rambi_ChargeUp` (`02:4532`) runs for 51 steps with sprite set `$87` and then sets the
loop counter to 1. If Select is released before that he returns to state `00`. Afterwards
`RambiChargeUp` sets bit 4 of `wPlayerFlags3` (`$df29`) and starts state `03`.

While the bit is set, `RambiChargeSpeed` (`02:45a8`) writes `$3f` (63) to the X speed and
its target on every frame, also in the air and during an attack. The bit is cleared by

- a wall, seen in state `00`
- turning, or holding back in the air
- entering a barrel

At this speed the run animation leaves out frames 2 and 5.

## Attack

The attack script (`02:4687`) shows frames 8 to 12 of set `$53`, 24 steps in all. On frame 9
he hops with Y speed `$dd` (-35), unless he stands on an object.

`UpdatePlayerAttackFlags` (`05:5204`) sets bit 6 of `wPlayerFlags` for Rambi on every frame,
whatever he is doing. With this bit contact classes 1 to 7 and e do no harm, and the enemy
gets the "strong attack" bit, which defeats every class in `CheckDefeated` (`03:7480`). An
emulator test with a Zinger, a Kruncha and a Spiny confirmed it: all three were defeated by
plain contact and the partner was not lost.

## Placement

Five animal barrels (type `$1d`, parameter 2, record `10:5f58`): Gangplank Galley, Redhot
Ride, Barrel Bayou, Rambi Rumble and Animal Antics. The sign in Animal Antics only accepts
Rambi (parameter 3 = 2).

## Unused content

- **Frame 13 of set `$53`** (`0e:5740`) shows him turned halfway towards the viewer. The
  turning script uses only frame 14.
- **Swimming** in states `23` and `24` would show Dixie's sprites.

<!-- category Technical articles -->
<!-- category Characters -->
