# Level Target/Technical

<!-- infobox Object type=`$11`; Init=`03:59b8`; Update=`03:59c0`; Contact class=0; Sprite set=`$6c`, 6 frames; Spawn record=`10:5f08`; Placed=39 -->

How the Level Target works in the USA/Europe version. For a general description see [Level
Target](Level-Target.md).

It has no parameters, and each level from `$00` to `$26` has one.

## Trigger

`UpdateLevelTarget` reacts to a contact if all of these hold:

- the slot state is 0, so it works only once
- `wOnSolidObject` is 0: the player is not standing on another object
- the player state is `$07` (land), `$15` (bounce off an enemy) or `$1c` (jump while
  carrying)
- the Y speed is not negative

There is no test of height or speed.

## Effect

| What | Value |
|---|---|
| `LevelTargetHitAnim` | the plate springs down and up, frames 0-5 |
| Player speed | X 0, Y -90 |
| Player state | `$18` (launched) |
| Launch timers `$df25`, `$df26` | 10 and 100 |
| Bits 0 and 1 of `wPlayerFlags` | cleared: no floor collision, no gravity |
| `wPlayerControlLost` | 2 |
| `hContinueLevel` | `$ff`, which forgets the Star Barrel |
| `wLevelComplete` | 1 |
| Music | `$12` |
| `wExitTimer` | 45, in steps of 4 frames |

The bosses set `wLevelComplete` and `wExitTimer` themselves, most of them through
`BossDefeatedReward` (`05:6c64`).

## Unused

`DebugWinLevel` (`05:4a3a`) ends a level as if it had been won, without a target. Nothing
calls it.

<!-- category Technical articles -->
<!-- category Items and objects -->
