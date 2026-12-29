# Ghost Rope/Technical

<!-- infobox Object type=`$31`; Init=`03:4c13`; Update=`03:4c25`; Contact class=8; Sprite set=`$66`, 7 frames; Spawn records=`10:6568`-`10:6580`, `10:5f80` -->

How the Ghost Rope works in the USA/Europe version. For a general description see [Ghost
Rope](Ghost-Rope.md).

## Cycle

The only parameter is a phase that is added to `wFrameCounter`. The low byte of the sum
controls the rope, so the cycle has 256 frames and all ropes run on the same clock.

| Sum | Behaviour |
|---|---|
| `$00`-`$7f` | the frame rises by one every 4 frames, up to 7 |
| `$80`-`$bf` | invisible in 3 of every 8 frames |
| `$c0`-`$ff` | the frame drops by one every 4 frames, then the rope is hidden |

The frame number is the length of the rope. The set has only the frames 0 to 6, and a number
that is too high shows the last one.

## Climbing

Contact class 8 has a special case for update index `$2f` (`00:0f78`). The player can hold
the rope if

- the frame is 3 or higher
- `hRopeRegrabTimer` is 0
- the player is close enough: within 3 pixels sideways, measured in halved distances

The test ignores the invisible bit, so a flickering rope can be held. Frames 3 and up are
shown for about 200 of the 256 frames. `wGhostRopeColumn` stores the 16-pixel column in
which the player counts as being on the rope.

## Placement

| Phase | Levels | Bonus room `14` |
|---|--:|--:|
| `$00` | 15 | 2 |
| `$40` | 2 | 1 |
| `$80` | 6 | 2 |
| `$c0` | 9 | 2 |

The rope of Web Woods has phase `$00`, the others belong to Ghostly Grove. Room `18`, which
no level refers to, has one more.

## Unused

Record `10:5f80` is a rope with phase `$00` in the common object list. It is never placed:
all ropes use the list at `10:6568`.

<!-- category Technical articles -->
<!-- category Items and objects -->
