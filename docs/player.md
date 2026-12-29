# Game flow and player

Addresses are `bank:address`. State, contact and script numbers are hexadecimal.
Two-byte values in RAM are big endian. X grows to the right and Y downwards, so
an upward speed is negative.

## From power-on to a level

| Address | Step |
|---|---|
| `00:0100` | entry, stack at `$dfff`, hardware setup at `00:3771` |
| `00:0169` | `IntroSequence` |
| `00:017e` | `MainLoop`: title and file select. Sets the lives and clears the counters (`05:4090`) |
| `00:0199` | `MapLoop`: world map (`02:6ff5`) stores the choice in `hLevel`, then `RunLevel` |
| `00:01db` | `RunLevel`: one level, including its bonus rooms |
| `00:01c0` | `PlayEnding`, when a final boss set `wEndingRequested` |

With no lives left `MapLoop` shows the game over screen (`02:5d00`) and goes back
to `MainLoop`. The attract mode calls `RunLevel` through `RunDemoLevel` (`00:01d2`)
with recorded buttons.

### RunLevel

1. Load the sound banks. In boss levels (`hBossLevel`) the partner is always given
   (`hPartnerPresent` = 1).
2. Load the level (`00:2fed`) and place the player with `PlacePlayer` (`00:1185`).
   `wStartPositions` has five map positions: level start, continue barrel, and the
   places outside bonus exits 0 to 2. Entry 1 is used when `hContinueLevel` equals
   `hLevel`, and the collected K-O-N-G letters are restored with it.
3. `EnterRoom` (`00:025b`) draws the first screen.
4. `LevelLoop` (`00:028d`) runs once per frame until `wExitLevel` is set.

Order inside the loop: joypad, fades and palettes, queued sounds, counters, player,
camera, draw player, objects, tile animation, scrolling and VRAM updates, timers,
`SwapKongs`. The object step (`00:1438`) comes after the player step, so contacts
found by the player step use the distances of the frame before.

When the loop ends, `wExitType` and `wRoomType` decide what follows:

| `wExitType` | `wRoomType` | Result |
|---|---|---|
| `$ff` | `$ff` or `$fe` | level over. `wLevelComplete` set: save progress (`05:414e`). Else store the bonus flags and lose a life |
| 0-2 | any | `EnterBonus`: load room `wBonusRooms[n]`, start position 0 |
| 3, or `$ff` in a bonus room | 0-3 | `ReturnFromBonus` |

`ReturnFromBonus` sets bit 3, 4 or 5 of `hLevelFlags` when the bonus was won, and
bit 6 when the number of set bits equals `hBonusCount`. Then the parent level is
loaded again at start position 2 + exit number, with `wRoomType` = `$fe`. In star
bonus rooms the banana counter counts stars, so `hBananas` is saved and restored.
Room type 3 (warp) uses the same path but does not count as a bonus: there the kong
can die, whereas in types 0 to 2 a hit or a fall only throws him out of the room.

## Characters

`wPlayerCharacter` (`$df00`) selects the behaviour:

| | Character | States | Animations | Acceleration ground/air | on ice |
|---|---|---|---|---|---|
| 0 | Diddy | `02:4c11` | `02:4c6f` | 03 / 03 | 34 / 03 |
| 1 | Dixie | `02:4ee1` | `02:4f3f` | 03 / 03 | 34 / 03 |
| 2 | Rambi | `02:4467` | `02:44bf` | 13 / 03 | 35 / 03 |
| 3 | Squawks | `02:4061` | `02:40b9` | 13 / 13 | 13 / 13 |
| 4 | Enguarde | `02:4246` | `02:429e` | 15 / 15 | 15 / 15 |
| 5 | Squitter | `02:472b` | `02:4783` | 03 / 03 | 33 / 03 |
| 6 | Rattly | `02:486e` | `02:48c6` | 03 / 03 | 33 / 03 |
| 7 | skull cart | `02:4a35` | `02:4a8d` | 35 / 03 | 35 / 03 |

* `CharacterTables` (`02:4001`): a state table pointer and an animation table pointer
  per character. `LoadCharacterTables` copies them to `wStateTablePtr` and
  `wAnimTablePtr`.
* `CharacterInit` (`02:4021`): 8 bytes per character: first state, death state,
  character number, an unused byte, ground and air acceleration, and the same pair
  for ice levels (bit 0 of the level flags at `$df62`).
* Kong tables have 47 entries (states 00-2e), the others 44 (00-2b). `$0000` marks a
  missing state.

`hLeadKong` remembers which kong rides an animal, `hPartnerPresent` tells whether a
second kong is there. Select swaps the kongs when `SwapKongs` finds the player in
state 00 or 23 and both kongs present.

In Parrot Chute Panic (level `$23`) Squawks uses a different control inside state 00:
no flapping and no eggs, Up and Down only change the falling speed (`02:41b0`).

## Player step

`UpdatePlayer` (`00:06a0`) runs every frame:

1. Copy the joypad to `wPlayerHeld` and `wPlayerPressed`. When the player faces left,
   Left and Right are swapped, so handlers read Right as *forward* and Left as *back*.
2. Call the state handler: entry `wPlayerState & $7f` of the state table, with
   `$06fe` pushed as return address.
3. `PlayerStateDone`: if bit 7 of `wPlayerState` is set, clear it and start the
   animation script of that state. Handlers therefore change state by writing the
   number with bit 7 set.
4. Landing trigger, animation script, damage and contact reaction (`05:4e7c`).
5. Ease the speeds, move, test the floor, detect honey, wind, slopes and ropes.

### States

`-` means that the character has no handler. An animal without an entry for its own
kind of move reuses the kong handler.

| | State | Kongs | Rambi | Squawks | Enguarde | Squitter | Rattly | Cart |
|---|---|---|---|---|---|---|---|---|
| 00 | stand (animals: main state) | `4f9d` | `454e` | `4111` | `4337` | `47e3` | `495f` | `4ae5` |
| 01 | turn round | `4fd9` | `4fd9` | `41dd` spit egg | `440d` | `4fd9` | `4fd9` | - |
| 02 | walk | `5039` | `45be` run | - | `4430` stab | `47db` run | `4923` super crouch | - |
| 03 | run | `50bb` | `45be` | - | `42f6` charge up | `47db` | `491e` jump | - |
| 04 | roll | `5150` | `466f` attack | - | `4430` dash | `4810` stub | `4d25` fall | - |
| 05 | jump | `4ccd` Diddy, `5235` Dixie | `4691` | - | - | `4ccd` | `491e` | `4b8d` |
| 06 | fall | `4d25` Diddy, `52b1` Dixie | `46ab` | - | - | `4d25` | `49cf` | `4ba4` |
| 07 | land | `52f2` | `46ba` | - | - | `46ba` | `49e0` | - |
| 08 | slide down a steep slope | `5329` | `5329` | - | - | `5329` | `5329` | - |
| 09 | helicopter spin | `534c` | - | - | - | - | - | - |
| 0a | wait on a vertical rope | `53b6` | `4517` charge up | - | - | - | - | - |
| 0b | climb up | `53e8` | - | - | - | - | - | - |
| 0c | climb down | `5480` | - | - | - | - | - | - |
| 0d | turn on a rope | `5513` | - | - | - | - | - | - |
| 0e | hop off a rope sideways | `5545` | - | - | - | - | - | - |
| 0f | wait on a horizontal rope | `555e` | - | - | - | - | - | - |
| 10 | move along a horizontal rope | `5583` | - | - | - | - | - | - |
| 11 | climb onto a rope from its top | `5554` | - | - | - | - | - | - |
| 12 | crouch | `560a` | - | - | - | - | - | - |
| 13 | stand up from a crouch | `5646` | - | - | - | - | - | - |
| 14 | die | `5659` | `5659` | `5659` | `5659` | `5659` | `5659` | `4bf8` |
| 15 | bounce off an enemy | `5679` | `45a3` | `5679` | `5679` | `5679` | `5679` | `4ba4` |
| 16 | knocked back | `56bf` | `56bf` | `5a44` | `440d` | `56bf` | `56bf` | `4ba4` |
| 17 | inside a barrel | `56d1` | `56d1` | `56d1` | `56d1` | `56d1` | `56d1` | `56d1` |
| 18 | launched | `56e3` | `56e3` | `4215` | `4215` | `56e3` | `56e3` | `56e3` |
| 19 | pick up a barrel | `576b` | - | - | - | - | - | - |
| 1a | stand while carrying | `577a` | - | - | - | - | - | - |
| 1b | walk while carrying | `57e6` | - | - | - | - | - | - |
| 1c | jump while carrying | `58a4` | - | - | - | - | - | - |
| 1d | fall while carrying | `58e6` | - | - | - | - | - | - |
| 1e | throw | `58f0` | - | - | - | - | - | - |
| 1f | put down | `5907` | - | - | - | - | - | - |
| 20 | hang from a hook | `5966` | - | - | - | - | - | - |
| 21 | slide while carrying | `5950` | - | - | - | - | - | - |
| 22 | land while carrying | `5916` | - | - | - | - | - | - |
| 23 | swim | `5971` | `5971` | `5971` | - | `5971` | `5971` | `5971` |
| 24 | turn in water | `5a3b` | `5a3b` | `5a3b` | - | `5a3b` | `5a3b` | `5a3b` |
| 25-2a | no handler for anyone | - | - | - | - | - | - | - |
| 2b | puff of smoke (kong swap, animal hit) | `5a44` | `5a44` | `5a44` | `440d` | `5a44` | `5a44` | `4bf8` |
| 2c | stuck to a honey wall | `5a70` | | | | | | |
| 2d | float in rising wind | `5a94` | | | | | | |
| 2e | partner takes over after a hit | `5a44` | | | | | | |

All handlers are in bank 02. Most of them end in `CommonTransitions` (`02:5c6b`),
where the bits of B allow: 0 fall when not on the ground, 1 jump, 2 roll, 3 turn,
4 run, 5 walk, 6 stand, 7 crouch.

Several handlers are a bare `ret` or end in a call that does not keep H. The first
lines of `PlayerStateDone` assume H = `$df`, so in those states they clear bits at
unrelated addresses (writes to ROM space, without effect) and skip the clearing of
`wPlayerFlags2` and `wPlayerFlags3`.

### Speeds and acceleration

Speeds are signed bytes in 1/16 pixels per frame. Handlers do not set them directly:
they set a target (`wPlayerTargetXSpeed`, `wPlayerTargetYSpeed`) and
`ApplyPlayerVelocity` moves the real speed towards it.

* An acceleration byte `MS` means: only on frames where `frame counter & M` is 0, add
  `(target - speed) >> S`, at least 1 while the speed is too low. `$03` is a quick
  start, `$34` the slippery ice, `$35` the heavy cart.
* Under water (`wPlayerUnderwater`) the value is always `$05`.
* The skull cart uses `$35`, or `$03` when its target is backwards.
* Gravity is `target Y speed + $46`, with the change per frame limited to +4/-3. Falling
  therefore levels out at `$46`, and a target of `$ba` (-`$46`) means no gravity, as on
  ropes, in barrels and while swimming.
* While `wJumpHoldTimer` runs and A is held the Y speed stays as it is. Letting A go
  makes the jump lower.

| Value | Use |
|---|---|
| `$19` | walk, Squawks (`$23` with B held) |
| `$23` | run, helicopter spin, air control |
| `$28` | jump with B held |
| `$1e` | Enguarde forward, carry walk, air control while falling (Dixie keeps `$23`) |
| `$3f` | Rambi's charge, Enguarde's dash |
| `$0f` | Rattly on the ground, `$19` with B held |
| `$af` | start of a jump (-81, about 5 pixels per frame) |
| `$9b` / `$91` | bounce off an enemy, the second with A held |
| `$8c` / `$82` | the same for Rattly. `$8c` is also his charged jump |
| `$dd`/`$23`, `$ba` | knockback X and Y, halved in level `$28` |

`SlopeSpeedTable` (`00:0b64`) adds a push that depends on the slope type
(`wPlayerSlope & $0f`, bit 3 = direction). On normal ground only types 4-6 and 12-14
push; the second half of the table pushes on every slope and is used on ice.

The cart ignores the acceleration idea of the kongs: `CartSpeedTable` (`02:4b5d`)
gives its target speed for 11 slopes, with one row for braking, one for neutral and
one for Right held. Target Terror (`$15`) starts one row earlier in the same table
and is slower than the other cart levels.

Wind (`wWindSpeedAir`, `wWindSpeedGround`) is added to the X target except on
ropes, when blocked by a wall and in states 14, 17, 1e, 20, 2b and 2e.

### Surroundings

`wPlayerEnv` is the attribute byte of the tile under the player, shifted right once
on the ground and raw on ropes. Attribute bits per map tile half (the collision test
reuses bit 2 of its result to report a wall in the way):

| Bit | Meaning |
|--:|---|
| 0 | height profile is mirrored |
| 1 | ceiling instead of floor |
| 2 | platform that can be passed from below (probably) |
| 3 | horizontal rope |
| 4 | vertical rope |
| 5 | honey: no sliding on the floor, walls start state 2c. Also set on a few roller coaster tiles |
| 6 | hurts: brambles, spikes |
| 7 | rope end that can be entered from above with Down |

On a rope the X or Y position snaps to the middle of the 16 or 32 pixel cell. From a
vertical rope the player can change to a horizontal one and back.

## Animation scripts

`wPlayerAnimPtr` points to a byte script in bank 02, run by `UpdatePlayerAnim`
(`00:1294`). Bytes below `$80` show a frame: bits 2-6 are the frame number, bits 0-1
plus 3 its duration in steps. Other bytes are commands, followed by their parameters
(pointers are big endian):

| Byte | Parameters | Effect |
|---|---|---|
| 80 | ptr | jump |
| 81 | set | sprite set, also selects the hit box |
| 82 | x, y | target speeds, X mirrored by the facing |
| 83 | ptr | count the loop counter down and jump while it is not 0 |
| 84 | n | set the loop counter |
| 85 | state | enter a state, stop |
| 86 | - | set bit 0 of `wPlayerFlags2`, stop |
| 87 | n | wait here until the ground is less than n pixels away |
| 88 | y | target Y speed |
| 89 | x | target X speed |
| 90 | - | turn round |
| 91 | x | X speed and target |
| 92 | n, state | enter the state when the ground comes nearer than n pixels while falling |
| 93 | c, ptr | conditional jump. c = 0: not on the ground, c = 1: B held |
| 94 | n | wait n steps if A has been held for 5 frames |
| 95, 96 | - | stop |
| 97 | y | Y speed |
| 9b | n | n = 0 hides the player, else shows him, stop |
| 9c | n | wait n steps |
| 9d | n | set `wJumpHoldTimer` |

Objects use the same idea with their own interpreter, `UpdateObjectAnim`
(`00:1a60`). It shares 80-84, 90, 91, 93, 95, 97 and 9c. 85 sets the object's state
byte, 96 removes the object, 98 and 99 use a per-object timer, 9a gives an extra
life, 9e turns floor collision off and 9f queues a sound.

## Contacts and damage

`UpdateObjectDistances` and `CheckObjectContacts` handle four of the eight objects per
frame. Hit boxes are two bytes per sprite set at `1f:4e05`, four nibbles for the
extents in units of 4 pixels, mirrored with the facing. The high nibble of the object
flags (`slot + $16`) is its contact type. It is copied to bits 4-7 of `wPlayerFlags2`
and handled at `05:4ef7`:

| Type | Reaction |
|--:|---|
| 1 | bounce when stomping |
| 2 | hurts unless stomped or rolled into |
| 3 | hurts unless stomped, a roll does not help |
| 4 | hurts unless rolled into, a stomp does not help |
| 5 | always hurts |
| 6 | knocks back. The skull cart only gets a push of 10 speed units |
| 7, 8, 9 | nothing here. 8 is a solid platform, 9 can be picked up |
| a | barrel to enter, state 17 |
| b | hook, state 20 |
| c | touch only, items and the like |
| d | never tested |
| e | knocks back unless stomped |
| f | bounce when stomping, and can be picked up |

Stomping means bit 4 of `wPlayerFlags`, set while falling fast enough. Rolling is
bit 5. With bit 6 set (Rambi, a stomping Rattly, Enguarde in states 02 and 04, and after a hit)
types 1-7 and e do not hurt.

A hit (`05:50f4`) does nothing while `wInvincibleTimer` runs. Otherwise:

* in a bonus room the player is thrown out;
* with a partner present the partner is lost. A lone kong is replaced by the other one
  (state 2e), an animal stays and shows the puff (state 2b). `wInvincibleTimer`
  becomes `$4b`, which counts down every second frame;
* without a partner the player dies: state 14, `wPlayerControlLost` = 1, and
  `wExitTimer` ends the level `$28` * 4 frames later.

## Unused

* `02:4d3d` and `02:52c5`: 14 bytes of code behind a `ret` in the fall handlers of
  Diddy and Dixie. They would allow target speed `$2d` or `$28` in the air when Right
  and B are held. The matching code in the jump handlers is still active, so the
  higher speed is lost as soon as the kong starts to fall.
* `02:49af` (7 bytes) and `02:4beb` (6 bytes): two complete animation scripts that no
  table points to. The first sits among Rattly's scripts but uses Squitter's sprite set
  and walking speed, the second is a cart script that only waits for the ground.
* Script commands 86, 87 and 94 are implemented but no player script uses them. Bit 0
  of `wPlayerFlags2`, set by 86 and cleared every frame, is tested by nothing.
* States 25-2a are empty for every character.
* Diddy has a state 09 entry with Dixie's handler and Dixie's sprites, but only Dixie's
  jump handler enters this state.
* States 23 and 24 are filled in for Rambi, Squawks, Squitter, Rattly and the cart,
  although the code that starts swimming (`05:608a`) accepts only the kongs. In
  addition the shared scripts there use one kong's sprites.
* Squitter's state 04 is a stub: an empty handler and a script that goes straight back
  to state 00. The webs are fired by separate code at `05:603a`.
* Byte 3 of each `CharacterInit` entry is never used. The death state in byte 1 is
  configurable but is 14 for everyone.
* `$df1f` receives the last slope type and is apparently never read.
* `00:10ba`-`00:10cc` compares the contact type with 2, 8 and 9, but every branch leads
  to the same place.
* `00:0000`-`00:003f`, `00:004b`-`00:00ff` and `02:5ced`-`02:5cff` contain meaningless
  bytes. The game uses no `rst` and never enables the timer, serial or joypad interrupts.

`00:0617` (`GetSinCos`) and `00:04c4` (`SetPlayerCharacterFar`) look unreferenced from
bank 00 but are in use: bank 03 calls the first for objects on circular paths
(`03:7678`, `03:7703`) and the second when the character changes (`03:4b7e`,
`03:56c5`, `03:5978`).

## Quirks in the code

- `00:0c00`: when the player leaves a rope object, the code reads slot byte `$0d` (facing,
  0 or 1) and tests whether it is below 3, which is always true. The contact code
  (`00:0fa1`) makes the same test on byte `$0e` (frame), so this is probably an
  off-by-one mistake in the original.
- `00:0985`: the wall test in states 23 and up only loads a register that is
  overwritten at once, so it has no effect.
- `00:0a30`: a target speed of 0 counts as "right". From reading the code, a kong standing
  on a steep slope starts to slide only when it pushes left (not tested in play).
