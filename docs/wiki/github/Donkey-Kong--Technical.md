# Donkey Kong/Technical

<!-- infobox Object types=`$5b`, `$5c`; Init=`05:748e`, `05:7535`; Update=`05:74ad`, `05:7569`; Contact class=0; Sprite set=`$7f`, 13 frames -->

How Donkey Kong works in the USA/Europe version. For a general description see
[Donkey Kong](Donkey-Kong.md).

## Tied up, type `$5b`

Placed once, in Stronghold Showdown (level `2b`). It uses the boss engine with
`CapturedDKScript` (`05:7500`) and three states:

| State | Routine | Effect |
|--:|---|---|
| 0 | `05:74c4` | hangs for ten swings, 180 steps |
| 1 | `05:74d1` | moves in his facing direction at speed 10 for another 180 steps |
| 2 | `05:74de` | rises at speed 20, plays music `$14`, sets `wLevelComplete` and `wExitTimer` = `$2d` |

`InitCapturedDK` starts music 2 and always sets him to face left, so the speed of -10 moves
him to the right. Contact class 0 means that the player cannot touch him.

The script has a fourth pair with state 3, which has no entry in the state table
(`05:74be`). The object is gone before the script gets there.

## On a rope, type `$5c`

Spawned by `KRoolDropDK` (`05:6747`), state 8 of the K. Rool script, at X = `$68` when K.
Rool faces right and `$b4` when he faces left, Y = `$14`. `UpdateRopeDK` only returns, the
animation script does everything.

| Parameter | Script | Movement |
|--:|---|---|
| 0 | `RopeDKVisitAnim` (`05:756a`) | down 90 steps at speed 20, hang 90 steps, up 90 steps, remove |
| not 0 | `RopeDKFallAnim` (`05:758e`) | down and hang the same way, break free, fall at speed 70, frames 8 to 12, stay |

With a parameter other than 0 terrain collision is switched on. K. Rool's script uses
parameter 0 twice, at its start and at the end of the third round, and parameter 1 after the
fifth round. `KRoolScriptKore` (`05:691d`) has no state 8.

## Sprite set

| Frames | Picture |
|---|---|
| 0-2 | tied to the rope, swinging |
| 3-5 | breaking free |
| 6, 7 | falling |
| 8-11 | landing |
| 12 | punch |

All 13 frames are used.

<!-- category Technical articles -->
<!-- category Characters -->
