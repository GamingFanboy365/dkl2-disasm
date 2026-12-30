# Skull Cart/Technical

<!-- infobox Object types=`$41` car, `$40` rider; Character=7; State table=`02:4a35`; Animation table=`02:4a8d`; Acceleration=ground `$35`, air `$03`; Sprite sets=`$62`, `$77`, `$78` -->

How the coaster car works in the USA/Europe version. For a general description see
[Skull Cart](Skull-Cart.md).

## Getting in

The parked car is object `$41` (init `03:4b31`, update `03:4b48`) with contact class a, like
a barrel. When the player is inside, it sets the player to its position and changes the
character to 7. The player now is the car, drawn with set `$62`. The object slot turns into
type `$40`, which draws the lead Kong on top with set `$77` or `$78`. It copies position and
frame number from the player.

If a level or room is loaded with character 7, `InitLevelState` (`05:42d8`) creates the
rider directly, and a parked car removes itself.

A no-animal sign without a fixed animal accepts character 7 as well. It moves the Kong 20
pixels left and 30 up (`03:5698`).

## Speed

`CartRide` (`02:4ae5`) limits the slope to -5 to 5 and uses it as frame number and as column
of `CartSpeedTable` (`02:4b5d`). The values are target speeds.

| | Steepest downhill | Flat | Steepest uphill | In the air |
|---|--:|--:|--:|--:|
| Left held | 38 | 35 | 21 | 35 |
| no button | 47 | 43 | 26 | 43 |
| Right held | 55 | 50 | 30 | 50 |
| Target Terror, Left | 30 | 28 | 16 | 28 |
| Target Terror, no button | 38 | 35 | 21 | 35 |
| Target Terror, Right | 47 | 43 | 26 | 43 |

Target Terror (level `15`) simply starts one row earlier in the same table. The facing bit
is cleared on every frame, so the cart never turns.

## Jump and contact

- The jump script (`02:4b8e`) sets Y speed -65 instead of -81 and a hold time of 7. With A
  held the cart rose 50 pixels in an emulator, a Kong 75.
- `05:4ed0` skips the test for hazard tiles when the character is 7.
- Classes 6 and e add 10 to the X speed, away from the object, instead of a knockback.
- After a hit with a partner present the character stays 7, `hLeadKong` changes to the other
  Kong and object `$51` shows the lost one.

## Placement

| Level | Cars | Column |
|---|--:|---|
| `15` Target Terror | 2 | 6, 130 |
| `16` Rickety Race | 1 | 6 |
| `17` Krazy Koaster | 2 | 6, 132 |

## Unused content

- **Script `02:4beb`** only waits for the ground in state `00`. No table points to it.
- **States `23` and `24`** (swimming) cannot be reached.
- **Room `24`** is a finished star stage for the cart that no level refers to, see
  [Bonus Barrel](Bonus-Barrel--Technical.md).

<!-- category Technical articles -->
<!-- category Objects -->
