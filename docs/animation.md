# Animation and boss scripts

Moving things are driven by small byte scripts. The generated source prints them with the macros in
[`config/macros.inc`](../config/macros.inc). Addresses are `bank:address`, bytes are hexadecimal.

| Format | Region kind | Interpreter | Scripts in |
|---|---|---|---|
| Player animation | `playeranim` | `UpdatePlayerAnim` `00:1294` | bank 02, `Anim_Kong_State` |
| Object animation | `objectanim` | `UpdateObjectAnim` `00:1a60` | banks 03 and 05, `...Anim` |
| Boss script | `bossscript` | `BossRunState` `05:75dd` | bank 05, `...Script` |
| Boss path | `path` | `BossFollowPath` `05:767f` | bank 05, `...Path` |

How scripts are found: `CharacterTables` (`02:4001`) leads to a table with one player script per state. Object
code passes the start to `SetObjectAnim` (`03:780b`) or `BossSetAnimation` (`05:7751`) in BC.

## Animation scripts

Both interpreters read commands until one of them ends the step: a frame, a wait or a stop. One step is
one call of the interpreter, and a timer value of n lasts n steps. Pointers are big endian and stay in the
script's bank. The position and the timer are kept here:

| | Player | Object slot |
|---|---|---|
| Script position | `wPlayerAnimPtr` | +1a, +1b |
| Timer | `wPlayerAnimTimer` | +1c |
| Loop counter | `wPlayerAnimLoop` | +1d |
| State | `wPlayerState` | +1f |
| Frame, sprite set | `wPlayerFrame`, `wPlayerSpriteSet` | +0e, +0f |

A byte below `$80` shows frame `byte >> 2` for `(byte & 3) + 3` steps, so frames go from 0 to 31 and last 3-6
steps. All other bytes are commands.

### Commands of both interpreters

"Forward" X speeds are mirrored when the player or object faces the other way. Positive Y is down.

| Byte | Macro | Effect | Player | Object |
|--:|---|---|---|---|
| | `anim_frame frame, steps` | show a frame | `00:1420` | `00:1beb` |
| 80 | `anim_jump label` | continue at the label | `00:135f` | `00:1ad5` |
| 81 | `anim_set set` | sprite set, which also selects the hit box | `00:1365` | `00:1adb` |
| 82 | `anim_target_speed x, y` | speeds to approach, X forward | `00:13dd` | `00:1b78` |
| 83 | `anim_loop label` | decrease the loop counter, jump while it is not 0 | `00:13cb` | `00:1b64` |
| 84 | `anim_loop_count n` | set the loop counter: the loop body runs n times, 0 means 256 | `00:1341` | `00:1b19` |
| 85 | `anim_state n` | write the state, see below | `00:1334` | `00:1ae4` |
| 90 | `anim_turn` | turn round (the player also gets bit 3 of `wPlayerFlags3`) | `00:134f` | `00:1b0d` |
| 91 | `anim_speed_x x` | speed and target speed, forward | `00:1392` | `00:1b48` |
| 93 | `anim_jump_if condition, label` | jump if the condition holds | `00:13f0` | `00:1b96` |
| 95 | `anim_stop` | keep the last frame, see below | `00:12a6` | `00:1ad3` |
| 97 | `anim_speed_y y` | Y speed. For objects also the target speed | `00:138b` | `00:1b38` |
| 9c | `anim_wait n` | keep the frame. Player: n steps. Object: `(n & 3) + 3` steps | `00:1416` | `00:1bc9` |

Conditions of `93`:

| Value | Constant | Used by | Holds when |
|--:|---|---|---|
| 0 | `ANIM_IF_AIRBORNE` | player | the player is not on the ground |
| 1 | `ANIM_IF_B_HELD` | player | B is held |
| 2 | `ANIM_IF_TIMER_0` | object | the slot timer is 0 |
| 3 | `ANIM_IF_TIMER` | object | the slot timer is running |
| other | | both | always |

The four conditions are not shared: 2 and 3 always jump for the player, 0 and 1 always jump for objects.

### Player only

| Byte | Macro | Effect | Handler | Uses |
|--:|---|---|---|--:|
| 86 | `anim_flag_stop` | set bit 0 of `wPlayerFlags2` and stop. Nothing reads the bit | `00:132a` | 0 |
| 87 | `anim_wait_ground n` | wait here until the player stands or the ground is less than n pixels away | `00:13b5` | 0 |
| 88 | `anim_target_y y` | target Y speed | `00:1348` | 31 |
| 89 | `anim_target_x x` | target X speed, forward | `00:13a5` | 6 |
| 92 | `anim_land_state n, state` | enter the state when falling and less than n pixels above the ground | `00:136c` | 31 |
| 94 | `anim_wait_jump n` | wait n steps if A has been held for 5 frames | `00:1319` | 0 |
| 96 | `anim_stop2` | same as 95. Ends the death scripts of Diddy and Dixie | `00:141c` | 2 |
| 9b | `anim_show n` | hide (0) or show the player and stop | `00:1377` | 1 |
| 9d | `anim_jump_hold n` | set `wJumpHoldTimer` | `00:1312` | 8 |

### Objects only

| Byte | Macro | Effect | Handler | Uses |
|--:|---|---|---|--:|
| 96 | `anim_remove` | free the slot, see below | `00:1afb` | 20 |
| 98 | `anim_timer n` | set the slot timer, which drops every second frame | `00:1b22` | 1 |
| 99 | `anim_unless_timer` | skip the next byte while the slot timer runs | `00:1b2c` | 3 |
| 9a | `anim_extra_life` | one more life, up to 255 | `00:1aee` | 1 |
| 9e | `anim_no_terrain` | terrain collision off | `00:1bd5` | 0 |
| 9f | `anim_sound channel, sound` | request a sound effect on `wSoundRequest1` + channel | `00:1be0` | 3 |

`98`, `99` and condition 2 belong to Kruncha. After a hit he is angry while the timer runs, and `99` leaves out
three of his eleven frames so that he steps faster.

### Details

- **State change.** For the player `85` ends the step and the position stays on the command. The new state
  starts its own script. It also cancels `92`. For an object it only writes bits 0-6 to the
  state byte, and the script goes on. Bosses use `anim_state $8f` this way: state `$0f` loads the next pair of
  the boss script.
- **Stop.** The player's position stays on the stop. An object's position is not saved, so every
  step runs the commands after its last frame or wait again. That is harmless in the existing scripts.
- **Object waits are short.** Only two bits of the length count. The `anim_wait 20` in three scripts of
  King K. Rool lasts 3 steps, not 20. Longer pauses are loops of `anim_wait 3`, which lasts 6 steps.
- **Remove reads on.** After `96` the object interpreter continues with the following bytes until one of
  them ends the step, even where the script is over and code follows. What it does there only touches the
  freed slot. No script has an extra life or a sound in that place.
- **Unknown commands** are skipped as one byte (`anim_ignored`). Three barrel scripts (`03:4ac4`, `03:5ff1`,
  `03:6068`) contain the player's command `88 00`. An object skips the `88` and shows the `00` as
  frame 0 for 3 steps.

### Unused

- Player commands 86, 87 and 94, and object command 9e, have a handler but occur in no script.
- `Unused_Anim_Rattly_Walk` (`02:49af`) and `Unused_Anim_Cart_Fall` (`02:4beb`) are complete player scripts that
  no table points to.
- `ClickClackLyingAnim` (`03:6927`) ends with a stop behind an endless loop.

## Boss scripts

A boss script is a list of (state, parameter) pairs. `BossInitScript` (`05:75bd`) stores its address in the extra
bytes of the slot and sets the state byte to `$0f`. `BossRunState` (`05:75dd`) runs once per step:

1. If the state byte is `$0f` it loads the next pair, and writes the state with bit 4 set. That uses up the step.
2. Otherwise it jumps to the routine of the state, through a table of big endian pointers such as `KRoolStates`
   (`05:65bd`). Bit 4 tells the routine that this is its first call, and the routine clears it.
3. A routine that is finished writes `$0f`, directly or with `anim_state $8f` in its animation.

The states and what they do with the parameter are listed in the source next to each routine.

| Macro | Bytes | Meaning |
|---|---|---|
| `boss_step state, parameter` | 2 | run a state |
| `boss_branch state, label` | 2 | the parameter is a distance to the label |

`BossJumpScript` (`05:771a`) moves the position by the parameter, a signed number of pairs counted from the next
pair. States that can fail call it to repeat a part of the fight: K. Rool goes back when he
was not hit while inhaling, Krow when his swoop ends without a hit or his eggs are gone. All 18 distances point
backwards, so in the existing scripts a parameter of `$80` or more is a distance, except for state 0, where
it is a waiting time. The disassembler relies on that.

There are seven scripts: K. Rool, Krocodile Kore, Krow, Kreepy Krow, Kleaver, King Zing and the
captured Donkey Kong (see [screens.md](screens.md#bosses)).

## Boss paths

A path is a list of (x, y) points in tiles, `path_point x, y`, ended by `$ff` (`path_end`). `BossSetPath`
(`05:7664`) takes two of them, BC for a boss that faces right and DE for left, and stores the choice in
`wBossPathPtr`. `BossFollowPath` (`05:767f`) sets the speed to twice the distance in tiles when it starts
for a point. It takes the next point when both axes have arrived, and returns 1 at the end. Kleaver, for example,
enters with one of the two paths in `KleaverEnterPaths` (`05:6fe4`).
