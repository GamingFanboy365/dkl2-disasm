# Squawks/Technical

<!-- infobox Character=3; State table=`02:4061`; Animation table=`02:40b9`; Acceleration=`$13` everywhere; Sprite set=`$5f`, 14 frames; Egg=object `$21`, set `$64` -->

How Squawks works in the USA/Europe version. For a general description see
[Squawks](Squawks.md).

## Flight

State `00`, `SquawksFly` (`02:4111`), covers all normal movement. The X target is `$19`
forward and `$23` with B held. Back turns him at once.

Pressing A loads a flap timer (`$df25`): 30 frames, 15 with Down held, 45 with Up held. A
ceiling clears it. The target Y speed follows from the timer:

| Situation | Target before gravity | Result |
|---|---|---|
| no flap | -50 (`$ce`) | sinks at 20 |
| no flap, Down held | -40 (`$d8`) | sinks at 30 |
| start of a flap | -59 minus the timer | speed eases towards a rise of 19, 34 with Up, 4 with Down |

The rise gets weaker as the timer runs down. During a flap the wing animation runs at double
speed.

## Eggs

A new press of B starts state `01`, `SquawksShoot` (`02:41dd`), unless `wAttackCooldown` is
running. On frame 11 it spawns object `$21`, 12 pixels above his position, and sets the
cooldown to 20 frames.

| Property | Value |
|---|---|
| X speed | 40 plus the speed of Squawks |
| Y speed | -30, with gravity |
| Life | 40 frames (slot timer `$14`) |
| Contact class | d, a strong attack |
| After a hit | bounces back at a quarter of its speed, class 0 |

Init is `03:5106`, update `03:5146`. The strong attack defeats classes 2 to 7 in
`CheckDefeated`. Tested in an emulator with a Zinger, a Kruncha, a Spiny and a Klampon.
Squawks himself never gets the stomp or roll bit (`05:52a8`).

## Parrot Chute Panic

In level `23` the state jumps to `SquawksDescend` (`02:41b0`) before the tests of A and B.
The falling speed is 13, with Down 19 and with Up 7. The state table, sprites and character
number are the same as elsewhere, so there is no second parrot in the data.

## Placement

11 animal barrels (type `$1d`, parameter 3, record `10:5f60`): ten in six levels and one in
room `1a` (Bramble Blast). Room `3b` (Parrot Chute Panic) has no barrel but a sign next to
its start position, because the character is kept when a room is loaded.

Screech (object `$5f`) waits until `wPlayerCharacter` is 3 before the race starts.

## Unused content

- **Sign for Squawks only** (record `10:64c8`, type `$1e` with animal 3) is never placed.
- **States `23` and `24`** (swimming) have entries that cannot be reached.

<!-- category Technical articles -->
<!-- category Characters -->
