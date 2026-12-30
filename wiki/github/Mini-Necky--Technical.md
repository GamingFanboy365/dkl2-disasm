# Mini-Necky/Technical

<!-- infobox Object types=`$34`, `$5a` in the Kreepy Krow fight; Init=`03:6bba`, `03:4590`; Update=`03:6be5`, `03:45a4`; Contact class=2; Sprite set=`$2e`, 11 frames; Spawn records=`10:5d68`, 6 -->

How the Mini-Necky works in the USA/Europe version. For a general description see
[Mini-Necky](Mini-Necky.md).

## Setup

| Parameter | Meaning | Values in the ROM |
|--:|---|---|
| 0 | facing | 0, 1 |
| 1 | what starts the dive: 0 = distance, 1 = timer, 2 = either | 0, 1, 2 |

`InitMiniNecky` also sets the slot timer to 60, which is 120 frames. The object has no
gravity and no terrain collision.

## When it dives

`UpdateMiniNecky` does nothing more once the state is not 0. Before that:

- **Distance**, `CheckNeckyDive` (`03:6c16`): the bird must be above the player, and both
  distances must be less than 80 pixels.
- **Timer**: dives when the slot timer is 0, without looking at the player.

## The dive

`NeckyDiveAnim` (`03:6c55`) is a list of target speeds:

| Frames | X | Y | Sprite frame |
|--:|--:|--:|--:|
| 6 | 10 | 30 | 7 |
| 12 | 15 | 20 | 8 |
| 12 | 20 | 15 | 9 |
| 6 | 25 | 5 | 10 |
| rest | 35 | 0 | 10 |

X is mirrored with the facing, and nothing turns the bird towards the player. With the
smoothing of the speeds it sinks about 33 pixels. It then flies on level until it is
removed. Frames 0-5 are the hovering loop, frame 6 belongs to `NeckyDefeatAnim` (`03:6c70`).

## Kreepy Krow

Type `$5a` has only the facing as parameter. `KreepyKrowNeckies` (`05:6dee`) spawns it at the
left and right side of the arena in turn. `KrowNeckyAnim` (`03:45ad`) flies in with speed 15
for 54 frames, hovers for 18 and jumps to `NeckyDiveAnim`.

## Placement

| Setting | Placed |
|---|--:|
| distance, facing left | 11 |
| timer, facing left | 5 |
| timer, facing right | 1 |

The one that faces right is in Kannon's Klaim, the other 16 are in Mudhole Marsh.

## Unused settings

Both records with parameter 1 = 2 (`10:5d78`, `10:5d90`) and distance facing right
(`10:5d80`) are not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
