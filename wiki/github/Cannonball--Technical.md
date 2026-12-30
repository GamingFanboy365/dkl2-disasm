# Cannonball/Technical

<!-- infobox Object types=`$3a` carriable, `$49` fired, `$57` in fire, `$58` launched, `$5e` bouncing; Init=`03:5d1b` (`$3a`); Update=`03:5d2e` (`$3a`); Contact class=9, d when thrown; Sprite set=`$75`, 5 frames; Spawn record=`10:6488` -->

How cannonballs work in the USA/Europe version. For a general description see
[Cannonball](Cannonball.md).

## Types

| Type | Object | Contact class | Spawned by |
|---|---|---|---|
| `$3a` | can be carried | 9, thrown d | map, and barrels in boss levels |
| `$49` | flies straight, parameters facing and X speed | 5 | [Kannon](Kannon--Technical.md), [K. Rool](King-K-Rool--Technical.md) |
| `$57` | fire that shows a ball for a while | 0, to a rolling Kong 6 | [Kleaver](Kleaver--Technical.md) |
| `$58` | rises with Y speed -80 | d | a hit on type `$57` |
| `$5e` | spiked, bounces with X speed 25 | 5 | K. Rool |

## The carriable ball

It uses `UpdateCarriable` (see [Barrel](Barrel--Technical.md)) with three differences:

- **It never breaks.** `HitCannonball` (`03:5dbc`) plays a sound, sets the target X speed to
  0, turns the X speed round at a quarter of its value and puts the ball back into state 2.
- **It stops on the floor.** In state 2 the ball returns to state 0 and class 9 on the first
  contact with the ground.
- **It frees itself from walls.** If it rests against a wall and the player is within 12
  pixels, it jumps to the X position of the player (`03:5d2e` and following).

`$49` loses its contact class for 10 timer steps after a touch, then hurts again.

## Loading a cannon

`UpdateBonusCannon` (`03:5df5`) needs a strong attack bit. `HitObjectWith` gives it to the
cannon from any thrown or carried object. The handler then looks through the slots for an
object with update index `$38`, the cannonball, and removes it. It does not check that this
was the object that hit the cannon. After loading the cannon works like a
[Bonus Barrel](Bonus-Barrel--Technical.md).

## A barrel becomes a ball

A fired barrel (`$2f`) that breaks in the air in a boss level leaves an object of type `$3a`
(`03:5fbe`). In the K. Rool fights this is where the ball to throw comes from.

## Frames

| Frame | Picture | Use |
|--:|---|---|
| 0 | cannon | Bonus Cannon |
| 1 | smooth ball | types `$3a`, `$49`, `$58` |
| 2, 3 | ball with short and with longer spikes | **unused** |
| 4 | ball with big spikes | type `$5e` |

Frames 2 and 3 (`06:7900`) fit between the smooth and the spiked ball, so they were probably
meant to show the spikes growing. `BouncingCannonballAnim` (`03:5cbe`) shows frame 4 from
the start.

## Placement

Twelve balls are placed: one in each of the five levels with a Bonus Cannon, four in room
`02` (Topsail Trouble), one in room `2D` (Barrel Bayou) and two in room `38` (Rambi Rumble).

<!-- category Technical articles -->
<!-- category Items and objects -->
