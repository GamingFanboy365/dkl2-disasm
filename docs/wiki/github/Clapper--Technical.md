# Clapper/Technical

<!-- infobox Object type=`$52`; Init=`03:4601`; Update=`03:4617`; Contact class=0, 6 while the player falls; Sprite sets=`$86`, `$85`; Spawn records=`10:6518`, 4 -->

How Clapper works in the USA/Europe version. For a general description see
[Clapper](Clapper.md).

## Being stomped

`UpdateClapper` checks the stomp bit (bit 4 of `wPlayerFlags`) on every frame. Without it
Clapper has contact class 0, so walking past him does nothing. With it he has class 6, and
the engine knocks the player back. If the object then has the stomp bit, the routine

1. writes parameter 0 times 4 to the shared countdown at `$df6f`,
2. starts `ClapperSpitAnim` (`03:466a`), which sets state 1.

In state 1 he has class 0. The script takes 162 steps and returns to state 0, then he can be
used again.

## Countdown

The countdown drops by one every 16 frames, so one unit of the parameter lasts 64 frames.
While it is not 0:

| Where | Effect |
|---|---|
| `05:4e7c` | the liquid no longer hurts in levels with header flag bit 6 |
| `00:295a` | with header flag bit 2, map cells from `$3a` on count as cell `$3d`, which is solid |
| `05:44a5` | with flag bit 2, the water animation stops |
| `05:46c2` | the liquid palette is off. Below `$10`, the last 256 frames, it flickers |

Only Clapper's Cavern (level `07`, flags `$45`) has bit 2. In an emulator a Kong walked on
the surface during the countdown and was hurt as soon as it reached 0. Lava Lagoon (level
`25`, flags `$40`) has only bit 6, so there the water stays water and can be swum in.

## Placement

| Parameter | Frames | Lava Lagoon | Clapper's Cavern |
|--:|--:|--:|--:|
| 10 | 640 | - | 3 |
| 15 | 960 | 3 | 1 |
| 20 | 1280 | - | 1 |
| 25 | 1600 | 4 | - |

All four spawn records are in use.

## Sprites

| Set | Frames | Use |
|---|---|---|
| `$86` | 0-4 | waiting |
| `$85` | 0-7 | breathing in |
| `$86` | 5-8 | blowing |

Light barrels and Krockhead barrels use the same countdown byte, but never in the same level
as Clapper.

<!-- category Technical articles -->
<!-- category Characters -->
