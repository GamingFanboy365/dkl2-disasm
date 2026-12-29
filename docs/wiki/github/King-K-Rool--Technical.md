# King K. Rool/Technical

<!-- infobox Object type=`$43`; Init=`05:658a`; Update=`05:65ac`; Scripts=`05:685d`, `05:691d`; Contact class=5, 0 when hit; Sprite sets=`$0f`, 7 frames, and `$10`, 4 frames; Spawn record=`10:64e8`; Hits=5 and 1 -->

How K. Rool works in the USA/Europe version. For a general description see [King K.
Rool](King-K-Rool.md).

`InitKRool` picks the script: `KRoolScriptKore` in level `$2c`, `KRoolScript` everywhere
else.

## States

| State | Routine | Action |
|--:|---|---|
| 0 | `05:65d9` | wait, parameter in units of two frames |
| 1 | `05:65fd` | run to the other side (X 72 or 216), parameter = speed |
| 2 | `05:664c` | does nothing, used while he turns or fires |
| 3 | `05:664e` | inhale for 120 units (240 frames) |
| 4 | `05:66a9` | shoot, parameter = row of `KRoolShots` |
| 5 | `05:67a8` | knocked down, then up again |
| 6 | `05:67bb` | defeated in K. Rool Duel |
| 7 | `05:672f` | hit, class 0 |
| 8 | `05:6747` | spawn Donkey Kong (type `$5c`), parameter 1 = he drops free |
| 9 | `05:6769` | spawn a DK Barrel at (144, 112) |
| 10 | `05:67c7` | end the level |
| 11 | `05:66f7` | shoot at speed 35, parameter = height |
| 12 | `05:681f` | defeated in Krocodile Kore, DK Coin |
| 13 | `05:6780` | Kremkoin |

The coins of states 12 and 13 appear at the player's position, and only if bit 1 or 2 of
`hLevelFlags` is still clear. State 11 does not aim: its parameter raises the shot by 0, 10
or 20 pixels in a fixed order.

## Shots

| Row | Type | Speed | |
|--:|---|--:|---|
| 0 | `$2f` barrel | 30 | |
| 1 | `$49` cannonball | 30 | |
| 2 | `$49` | 35 | |
| 3 | `$49` | 40 | |
| 4 | `$49` | 45 | unused |
| 5, 6, 7 | `$5e` bouncing | 25 | rebound speed 40, 60, 80 |

The barrel has class 3. Touched by the player it breaks and leaves a cannonball (`$3a`).

## Inhaling

State 3 writes 25 or -25 to `wWindSpeedAir` and `wWindSpeedGround`, always towards K. Rool.
It ends early if bits 0 and 3 of slot byte `$17` are set. `HitObjectWith` sets them for
thrown objects and also for the one in the player's hands, so walking into him with the ball
counts.

`EndInhale` then calls `ExplodeShots` (`05:67d8`), whether he was hit or not. It blows up
all objects with update index `$1a` (DK Barrel) and `$38` (cannonball).

Without a hit the script moves by the parameter of state 3. In K. Rool Duel that is the
start of the round.

## K. Rool Duel

| Round | Runs | Shots before the barrel |
|--:|---|---|
| 1 | 25 | row 1 |
| 2 | 30, 35 | row 2, twice |
| 3 | 35, 40 | row 3, four times |
| 4 | 40, 45 | state 11: 0, 20, 10, 0, 20, 0, 20 |
| 5 | 45, 60 | rows 5, 6, 7, 5, 7 |

After hits 1 to 4 he fires one more cannonball (row 2 once, then row 3).

## Krocodile Kore

| Round | Runs | Shots | Parameter of state 3 |
|--:|---|---|--:|
| 1 | 30, 30 | row 2, three times | 0 |
| 2 | 35, 40 | state 11: 0, 20, 0, 20, 0, 20, 20 | 0 |
| 3 | 45, 45, 50 | rows 7, 6, 5, 7, 5, 7, 7 | 0 |
| 4 | 50, 55, 55 | rows 7 and 3, three times before and after the runs, then row 0 | -31 |

Parameter 0 goes on with or without a hit, and rounds 1 to 3 have no barrel. Only round 4
leads to state 7. An emulator run with forced hits confirmed five hits for the Duel and one,
in round 4, for the Kore.

<!-- category Technical articles -->
<!-- category Bosses -->
