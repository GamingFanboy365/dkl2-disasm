# King Zing/Technical

<!-- infobox Object type=`$45`; Init=`05:7290`; Update=`05:72a9`; Script=`05:7428`, 15 steps; Contact class=5, 0 after a hit; Sprite set=`$12`, 4 frames; Spawn record=`10:64f0`; Hits=5 -->

How King Zing works in the USA/Europe version. For a general description see [King
Zing](King-Zing.md).

## States

| State | Routine | Parameter | Action |
|--:|---|---|---|
| 0 | `05:72f5` | path 0-2 | patrol until hit, the path repeats |
| 1 | `05:73a9` | speed | chase for 240 timer units (480 frames), cannot be hurt |
| 2 | `05:73fb` | - | hurt: turn round, retreat at speed 10 |
| 3 | `05:72e9` | - | start releasing Zingers |
| 4 | `05:740d` | - | defeated |

The script has five patrols with the paths 0, 1, 0, 1, 2 and four chases with the speeds 8,
10, 13, 13. State 3 comes after the second chase.

## The hit test

State 0 compares the sign of the horizontal distance to the player with bit 0 of the facing
byte. It accepts a hit only if both agree, which means that he looks away from the player.
Then bits 0 and 3 of slot byte `$17` must be set. The facing follows the flight: it changes
only when the X speed is 10 or more, so he keeps it on vertical stretches.

## Patrol speed

`BossFollowPath` sets a target speed of twice the distance to the next point in tiles. All
three paths trace the same double loop between X 96 and 320 and Y 64 and 256, but with fewer
points on the later ones.

| Path | Address | Points | Horizontal speed | Vertical speed |
|--:|---|--:|--:|--:|
| 0 | `05:7356` | 20 | 18-20 | 12 |
| 1 | `05:737f` | 12 | 28 | 24 |
| 2 | `05:7398` | 8 | 56 | 24 |

## Zingers

State 3 sets byte 5 of the extra data of the slot. While it is set, `UpdateKingZing` spawns
type `$59` at its own position whenever the low seven bits of `wFrameCounter` are 0. The
object (`03:45cb`) stands still, shows Zinger frames for 192 frames between two puffs and
removes itself. It has class 5 and `CheckDefeated`, so an egg defeats it. The defeat of King
Zing clears the byte.

The flashing in state 1 is bit 5 (invisible) of slot byte `$17`, set in 3 of every 8 frames.

<!-- category Technical articles -->
<!-- category Bosses -->
