# Kleaver/Technical

<!-- infobox Object type=`$46`; Init=`05:6f69`; Update=`05:6f82`; Script=`05:7193`, 24 steps; Contact class=5, 0 after a hit; Sprite set=`$11`, 9 frames; Spawn record=`10:64f8`; Hits=4 -->

How Kleaver works in the USA/Europe version. For a general description see
[Kleaver](Kleaver.md).

## States

| State | Routine | Action |
|--:|---|---|
| 0 | `05:6fa9` | fly to X 176 or 704, then 45 timer units (90 frames) |
| 1 | `05:6fea` | turn round |
| 2 | `05:6ffc` | shoot until hit |
| 3 | `05:7070` | chase, parameter = speed, until the other side is reached |
| 4 | `05:70c5` | sink while shaking |
| 5 | `05:70d7` | raise the Krockheads |
| 6 | `05:70e1` | pull back, rush over the ledge at up to 40, rise |
| 7 | `05:70f3` | follow the player overhead for 173 units |
| 8 | `05:7162` | bob down and up, turn round |
| 9 | `05:7174` | defeated |
| 10 | `05:7189` | block the buttons before the end (`wExitTimer` = `$ff`) |

States 2 and 7 are the only ones that accept a hit (bits 0 and 3 of slot byte `$17`). If
state 7 runs out of time it writes -3 to its own parameter and jumps back to state 0.

## Shots

`KleaverShootAnim` counts three swings and fires on frame 6 of each. All shots fly at
speed 25.

- Swings 1 and 2, and swing 3 if a cannonball exists: fireball, type `$56`, class 5.
- Swing 3 otherwise: barrel, type `$2f`, class 3. `UpdateFiredBarrel` (`03:5fa7`) turns it
  into a cannonball (`$3a`) when the player touches it in a boss level.

The test looks for update index `$38`, the carriable cannonball.

## The floor cannonball

State 7 spawns type `$57` below Kleaver at Y 168. It is a puff at first, then shows sprite
set `$75` for 300 frames and ends in a puff again.

`UpdateFireCannonball` (`03:5bba`) keeps class 0 unless bit 5 of `wPlayerFlags`, the rolling
attack, is set. Only then it becomes class 6. A contact knocks the player back (halved in
level `$28`) and replaces the ball by type `$58`, a cannonball of class d with speed -80. In
an emulator test jumps onto the ball had no effect and a roll launched it.

## Krockheads

State 5 sets `wRealHeld` to `$20`. It drops by one every 16 frames, so the six Krockheads
(parameter 2) stay up for 512 frames.

## Chase

State 3 has the parameters 25, 27 and 30. The speed is applied towards the player in every
frame, so Kleaver turns back if the player does, and the state only ends at X 176 or 704.

<!-- category Technical articles -->
<!-- category Bosses -->
