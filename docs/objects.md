# Objects

Enemies, barrels, items, platforms and bosses are *objects*. Eight can exist at once.
This file covers their data structure, the type tables, all types, and bank `03`, which
holds the behaviour of every type except the bosses (bank `05`, see `screens.md`).

Two-byte values are big endian. Speeds are in 1/16 pixel per frame.
`python3 tools/extract.py objects` exports the types, spawn records and animation
scripts described here as JSON and CSV.

## Object slots

`wObjects` (`$C100`) has 8 slots of `$20` bytes. A slot is free when its first byte is `$FF`.

| Offset | Meaning |
|--:|---|
| 00 | SRAM address of the "taken" flag of the map marker (`$DEAB`, a dummy, for objects made by code) |
| 02 | member index, for markers that belong to a group |
| 03 | bank of the current metasprite |
| 04, 05 | address of the current metasprite (big endian) |
| 06 | number of hardware sprites in it |
| 07 | first sprite tile (allocation) |
| 08 | first sprite tile (upload target) |
| 09 | X position |
| 0b | Y position |
| 0d | facing: bit 0 = left |
| 0e | bits 0-5 frame, bit 7 = tiles are loaded |
| 0f | sprite set, also the number of the hit box (`1f:4e05`) |
| 10, 11 | X, Y fraction in 1/16 pixel |
| 12, 13 | target X, Y speed |
| 14, 15 | X, Y speed. Each frame X moves 1/8 of the way to its target, Y at most 3 |
| 16 | bit 0 terrain collision, bit 1 gravity (`$46` is added to the target Y speed), bit 2 selects the turning test: patrol range for walkers, rope for vertical patrols, bit 3 keeps the object while its map cell is within the 7 x 7 cells around the camera (`00:1797`), high nibble contact class |
| 17 | contact bits, see below |
| 18 | slope type under the object |
| 19 | terrain result: bit 0 on the ground, bit 1 at a wall |
| 1a | animation script pointer |
| 1c | animation timer |
| 1d | loop counter, or a parameter of the handler |
| 1e | update index |
| 1f | state |

Bits of byte 17: 0 touched, 1 by a stomp, 2 by a roll, 3 by a strong attack (thrown
object, animal charge, invincibility), 4 defeated, 5 invisible, 6 probe: without terrain
collision (bit 0 of byte 16), bytes 18 and 19 describe the map cell 8 pixels ahead in the facing direction (`00:2741`).

Every slot has 8 more bytes at `wObjectExtra` (`$C2A0`). Patrolling objects keep their limits
there, barrel cannons their settings. Byte 4 is always the *slot timer*, which
drops by one every second frame. `hObjectDistances` (`$FFB7`) has the distance of each
object to the player, halved, `$7F` = too far.

## Type tables

| Table | Entry | Use |
|---|---|---|
| `1f:4001` | 4 bytes, ids `$00`-`$60` | sprite memory class, init index, update index, start flags |
| `03:4001` | bank and address, 94 entries | init handlers |
| `03:411b` | bank and address, 95 entries | update handlers |

Init and update indexes are separate, so types share handlers. An init handler gets the
slot in `HL` and `DE` and the spawn parameters in `BC`. An update handler gets the slot in `DE`. It
runs every frame, then returns to `ObjectHandlerDone` (`00:1904`), which advances the
animation, applies speed, gravity and terrain, and requests sprite tiles.

An init handler picks the contact class (`SetObjectClass`, `03:77fb`) and the animation
script (`SetObjectAnim`, `03:780b`). There is no separate "hit" handler: update handlers test
the contact bits. Enemies do it with `CheckDefeated` (below).

## Spawning

**From the map.** A marker leads through the object set of the level (`wObjectSet`) to one
of 39 lists of 8-byte spawn records (`10:4955`). `00:21e6` copies the
record to `$FFD7` and spawns it.

| Byte | Meaning |
|--:|---|
| 0 | type id |
| 1 | position in the 32 x 32 cell in units of 2 pixels: X in the high nibble, Y in the low one |
| 2-7 | parameters |

Type `$00` is a banana formation. It never becomes an object: `00:2340` creates up
to 20 bananas in their own list (`$C200`), so its slots in the handler tables are only the
default 0.

**From code.** `SpawnObjectFar` (`00:23dd`) takes `A` = id, `BC` = X, `DE` = Y
and the parameters at `$FFD7`. `SpawnFromObject` (`03:77b2`) does the same relative to another
object, mirrored with its facing.

`00:24d4` removes an object. If it was not defeated, its marker becomes active again.

## Contact classes

The high nibble of byte `$16`. The player's side of each class is in `player.md`.

| Class | Used for | Defeated by |
|--:|---|---|
| 0 | items, touch barrels | - |
| 2 | most enemies | stomp, roll, strong attack |
| 3 | Klampon, fired barrels, a bounced egg | stomp, strong attack |
| 4 | Spiny | roll, strong attack |
| 5, 6 | spiked enemies, projectiles, hazards | strong attack |
| 7 | Klobber's barrel for animals | - |
| 8 | platforms, ropes, Krockheads | - |
| 9 | objects to pick up | - |
| a | barrels to enter, coaster car | - |
| b | hook | - |
| c | doorway | - |
| d | the player's projectiles, thrown objects | tested against other objects |
| e | running Klobber, rival coaster car | pushes |

`CheckDefeated` (`03:7480`) compares the class with the contact bits. On a defeat it
starts the given script, turns terrain collision off and gravity on, turns the object away
from the player and sets bit 4 of byte `$17`. Like `PlayAnimIfTouched` (`03:7470`)
it then drops its return address, so the rest of the caller's handler does not run.

## Shared behaviour

**Walkers** (`InitWalker`, `03:7513`) take four parameters:

| Parameter | Meaning |
|---|---|
| facing | added to the facing set by the animation script |
| movement | when it turns, see below |
| left, right | range as signed cell offsets from the marker |

| Movement | Terrain collision and gravity | Turns |
|--:|---|---|
| 0 | yes | at walls. It climbs slopes and falls off ledges |
| 1 | no, moves on a fixed line | at the range limits |
| 2 | yes | at the range limits |
| 3 | no, moves on a fixed line | where the cell 8 pixels ahead has no flat floor: at walls, slopes and ledges |

All four were run in an emulator. `CheckTurnAround` (`03:75c5`) makes the test and plays the turning script.
Flying and swimming types turn gravity off again after `InitWalker`.

**Vertical patrol** (`03:74e4`, `03:7556`): facing, mode, top and bottom as
cell offsets, speed up, speed down. Mode 0 patrols between top and bottom, and with both speeds 0 the object stays
in place. Mode 1 ignores the range and is meant to turn where the vertical rope ends (bit 4 of byte 19). Nothing fills in that
byte for these objects, so a test Klinger reversed once and then slid out of the map. Only two Klinger records
use mode 1 (`10:5c50`, `10:5c68`), and neither is placed.

**Circular motion** (`03:7637`, `03:76ec`): facing, start angle,
end angle, radius (a shift: 2 = 64 pixels, 3 = 32), step per frame. Equal start and end angles give a full circle.

**Carriable objects** all use `UpdateCarriable` (`03:7153`). State 0 rests, 1 is carried, 2 thrown
and 3 broken. While carried, the object follows the player's animation frame through
eight offset tables (`03:732d`-`7399`): lift, hold, walk and throw for Diddy and
for Dixie. X = `$64` marks the frame of release.

**Barrel cannons** (`03:615b`, `03:61f6`):

| Parameter | Meaning |
|--:|---|
| 0 | bits 0-1 movement: 0 still, 1 horizontal, 2 vertical. Bits 2-4 aiming, below. Bit 7: invisible until entered |
| 1 | row of `LaunchTable` (`03:6519`): frames without gravity, frames without steering, speed |
| 2 | range in cells: high nibble left or up, low nibble right or down |
| 3 | directions 0-15, clockwise from up: high nibble at rest, low nibble when firing |
| 4 | movement speed, or the first swing step. Later steps come from the low nibble of parameter 2 |
| 5 | 0 = can fire at any time, else only while it pauses |

| Aiming | Behaviour |
|--:|---|
| 0 | turns to its firing direction and fires by itself |
| 1 | turned with Left and Right, fires with A |
| 2 | spins, fires with A. With parameter 5 it pauses at the four diagonal (1) or straight (2) directions |
| 3 | swings between its two directions, fires with A |
| 4 | turns to its firing direction, then waits for A |

**Shared countdown.** Krockhead barrels, Clappers and light barrels all start the
countdown at `$DF6F` with their parameter x 4. It drops every 16 frames, so one unit
of the parameter lasts 64 frames.

## Animation scripts

Interpreted by `UpdateObjectAnim` (`00:1a60`). A byte below `$80` shows frame
`byte >> 2` for `(byte & 3) + 3` steps.

| Byte | Arguments | Meaning |
|--:|---|---|
| 80 | address | jump |
| 81 | n | sprite set |
| 82 | x, y | target speed, X mirrored with the facing |
| 83 | address | decrease the loop counter, jump while it is not 0 |
| 84 | n | loop counter |
| 85 | n | state (bits 0-6) |
| 90 | - | turn round |
| 91 | x | X speed and target X speed |
| 93 | c, address | jump: c = 2 if the slot timer is 0, 3 if it runs, else always |
| 95 | - | stop |
| 96 | - | remove the object |
| 97 | y | Y speed and target Y speed |
| 98 | n | slot timer |
| 99 | - | skip the next byte unless the slot timer is 0 |
| 9a | - | extra life |
| 9c | n | wait `(n & 3) + 3` steps |
| 9e | - | terrain collision off |
| 9f | n, sound | sound effect on request channel n |

## Types

Classes as above. "Source" is *map* for types with spawn records, otherwise the code that spawns them.

| Id | Name | Init | Update | Sprite sets | Class | Source | Parameters |
|--:|---|---|---|---|---|---|---|
| 01 | Neek | `03:696c` InitNeek | `03:6979` UpdateNeek | 18 | 2 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 02 | Klinger | `03:7039` InitKlinger | `03:704c` UpdateKlinger | 0a | 2 | map | flip; 0 patrols the Y range, 1 broken rope mode (never placed); top; bottom; speed up; speed down |
| 03 | Kruncha | `03:70ab` InitKruncha | `03:70c8` UpdateKruncha | 15 | 6; angry 5 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 04 | Spiny | `03:6a29` InitSpiny | `03:6a36` UpdateSpiny | 21 | 4 facing the player, else 5 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 05 | Klomp | `03:6a94` InitKlomp | `03:6aa1` UpdateKlomp | 03 | 2 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 06 | Rival coaster car | `03:494c` InitRivalCar | `03:49a3` UpdateRivalCar | 62 | e | map | - |
| 07 | Flitter (vertical) | `03:6ad9` InitFlitterVertical | `03:6afb` UpdateFlitterVertical | 02 | 2 | map | flip; 0 patrols the Y range, 1 broken rope mode (never placed); top; bottom; speed up; speed down |
| 08 | KONG letter | `03:65e3` InitKongLetter | `03:6611` UpdateKongLetter | 35 | 0 | map | letter 0-3 |
| 09 | Coin | `03:666d` InitCoin | `03:66c9` UpdateCoin | 36 37 38 | 0 | map | 0 Banana Coin, 1 Kremkoin, 2 DK Coin |
| 0a | DK Coin | `03:666d` InitCoin | `03:66c9` UpdateCoin | 38 | 0 | map | always 2 |
| 0b | Banana bunch | `03:6537` InitBananaBunch | `03:653f` UpdateBananaBunch | 3a | 0 | map | - |
| 0c | Red balloon | `03:6740` InitRedBalloon | `03:674e` UpdateRedBalloon | 3b | 0 | map | - |
| 0d | Barrel cannon | `03:615b` InitBarrelCannon | `03:61f6` UpdateBarrelCannon | 3d | a | map | mode: bits 0-1 movement, 2-4 aiming, 7 hidden; launch strength; range: left or up, right or down; directions: at rest, firing; speed or swing step; 0 = fires at any time, else at stops |
| 0e | TNT barrel | `03:6090` InitTntBarrel | `03:60aa` UpdateTntBarrel | 3e | 9 | map | - |
| 0f | Hook | `03:5b01` InitHook | `03:5b1a` UpdateHook | 44 | b | map | bit 7 invisible |
| 10 | Hot-air balloon | `03:5a4d` InitHotAirBalloon | `03:5a5a` UpdateHotAirBalloon | 46 | 8 | map | - |
| 11 | Level target | `03:59b8` InitLevelTarget | `03:59c0` UpdateLevelTarget | 6c | 0 | map | - |
| 12 | Klampon | `03:69af` InitKlampon | `03:69bc` UpdateKlampon | 01 | 3 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 13 | Flitter (horizontal) | `03:6ae6` InitFlitterHorizontal | `03:6b06` UpdateFlitterHorizontal | 02 | 2 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 14 | Zinger (vertical) | `03:6b3d` InitZingerVertical | `03:6b6c` UpdateZingerVertical | 1e | 5 | map | flip; 0 patrols the Y range, 1 broken rope mode (never placed); top; bottom; speed up; speed down |
| 15 | Zinger (horizontal) | `03:6b4a` InitZingerHorizontal | `03:6b77` UpdateZingerHorizontal | 1e | 5 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 16 | Flotsam | `03:6f3c` InitFlotsam | `03:6f51` UpdateFlotsam | 1c | 2 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 17 | Kaboing | `03:6f86` InitKaboing | `03:6fb8` UpdateKaboing | 00 | 2 | map | flip; 1 = turns before each jump; jump speed; X speed |
| 18 | Bonus barrel | `03:60cb` InitBonusBarrel | `03:60f7` UpdateBonusBarrel | 6d | 0 | map | bonus exit; $80 = invisible |
| 19 | Star barrel | `03:5864` InitStarBarrel | `03:5895` UpdateStarBarrel | 6e | 0 | map | 1 = player continues facing left |
| 1a | Doorway | `03:56db` InitDoorway | `03:573a` UpdateDoorway | 6f | c | map | 0 invisible and open, 1 breakable wall, 2 only a picture once opened; exit, 3 = leave |
| 1b | Invincibility barrel | `03:57ea` InitInvincibilityBarrel | `03:57f2` UpdateInvincibilityBarrel | 70 | 0 | map | - |
| 1c | DK barrel | `03:581e` InitDkBarrel | `03:5826` UpdateDkBarrel | 71 | 0 | map | - |
| 1d | Animal barrel | `03:5904` InitAnimalBarrel | `03:5930` UpdateAnimalBarrel | 73 | a | map | character 2-6 |
| 1e | No-animal sign | `03:55e1` InitNoAnimalSign | `03:5605` UpdateNoAnimalSign | 72 | 0 | map | flip; reward id, $ff none; reward parameter; animal, 0 = any |
| 1f | Krockhead | `03:54ae` InitKrockhead | `03:54ea` UpdateKrockhead | 1d | 8 | map | 0 stays, 1 bobs, 2 up while the timer runs |
| 20 | Krockhead (springy) | `03:54d8` InitKrockheadSpringy | `03:553a` UpdateKrockheadSpringy | 1d | 8 | map | - |
| 21 | Squawks's egg | `03:5106` InitSquawksEgg | `03:5146` UpdateSquawksEgg | 64 | d | code 02:4207 | - |
| 22 | Squitter's web | `03:5197` InitSquitterWeb | `03:51f9` UpdateSquitterWeb | 63 | d, open 8 | code 05:6086 | - |
| 23 | Krook's hook | `03:52eb` InitKrookHook | `03:5318` UpdateKrookHook | 65 | 5 | code 03:4eb8 | - |
| 24 | Klobber | `03:4f28` InitKlobber | `03:4f56` UpdateKlobber | 6a | 9 or 7; running e | map | - |
| 25 | Krook (walking) | `03:4e21` InitKrookWalking | `03:4e2e` UpdateKrookWalking | 06 | 2 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 26 | Barrel | `03:6076` InitBarrel | `03:607f` UpdateBarrel | 6a | 9 | map | - |
| 27 | Crate | `03:5d01` InitCrate | `03:5d0a` UpdateCrate | 6b | 9 | map | - |
| 28 | Rolling barrel | `03:5ffc` InitRollingBarrel | `03:6007` UpdateRollingBarrel | 6a | 9 | map | - |
| 29 | Krook (standing) | `03:4deb` InitKrookStanding | `03:4dfd` UpdateKrookStanding | 07 | 2 | map | flip |
| 2a | Splash | `03:50f2` InitSplash | `03:50ff` UpdateSplash | 67 | 0 | code 02:5a1b, 05:60db | - |
| 2b | Click-Clack | `03:678c` InitClickClack | `03:67ab` UpdateClickClack | 1f | 2; upside down 9 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 2c | Funky Kong (shop) | `03:4d10` InitFunkyShop | `03:4d18` UpdateFunkyShop | 69 | 0 | code 02:64a2 | - |
| 2d | Wrinkly Kong | `03:4ce8` InitWrinkly | `03:4cf0` UpdateWrinkly | 68 | 0 | code 02:6377 | - |
| 2e | Kannon | `03:4d62` InitKannon | `03:4d8c` UpdateKannon | 0d | 2 | map | flip; 0 cannonballs, 1 barrels; delay |
| 2f | Fired barrel | `03:5f86` InitFiredBarrel | `03:5fa7` UpdateFiredBarrel | 6a | 3 | code 03:4dbb (Kannon), 05:66d5 | flip; X speed |
| 30 | File cursor | `03:4c77` InitFileCursor | `03:4c92` UpdateFileCursor | 5b | 0 | code 02:5f54 | - |
| 31 | Ghost rope | `03:4c13` InitGhostRope | `03:4c25` UpdateGhostRope | 66 | 8 | map | phase |
| 32 | Lockjaw | `03:6cf8` InitLockjaw | `03:6d2b` UpdateLockjaw | 2f | 2 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 33 | Shuri | `03:6c7b` InitShuri | `03:6c88` UpdateShuri | 31 | 2 | map | - |
| 34 | Mini-Necky | `03:6bba` InitMiniNecky | `03:6be5` UpdateMiniNecky | 2e | 2 | map | flip; dive: 0 when the player is near, 1 after a delay, 2 both |
| 35 | Puftup (horizontal) | `03:6e2b` InitPuftupHorizontal | `03:6e79` UpdatePuftupHorizontal | 19 | 2 | map | flip; turns: 0 at walls, 1 at X range, 2 at X range on the floor, 3 where the flat floor ends; left; right |
| 36 | Puftup (vertical) | `03:6e40` InitPuftupVertical | `03:6e87` UpdatePuftupVertical | 1a | 2 | map | flip; 0 patrols the Y range, 1 broken rope mode (never placed); top; bottom; speed up; speed down |
| 37 | Puftup (still) | `03:6e4d` InitPuftupStill | `03:6e87` UpdatePuftupVertical | 1a 19 | 2 | map | flip; 0 inflates and deflates |
| 38 | Zinger (circling) | `03:6b5f` InitZingerCircling | `03:6b85` UpdateZingerCircling | 1e | 5 | map | flip; start angle; end angle; radius; step |
| 39 | Chest | `03:5e54` InitChest | `03:5e78` UpdateChest | 1b | 9 | map | extra hits; reward id; reward parameter |
| 3a | Cannonball | `03:5d1b` InitCannonball | `03:5d2e` UpdateCannonball | 75 | 9 | map | - |
| 3b | Bonus cannon | `03:5de5` InitBonusCannon | `03:5df5` UpdateBonusCannon | 75 | 0, loaded a | map | bonus exit; nonzero = invisible |
| 3c | Krockhead barrel | `03:5436` InitKrockheadBarrel | `03:5461` UpdateKrockheadBarrel | 70 | 0 | map | duration in units of 64 frames |
| 3d | Cast screen character | `03:4d2c` InitCastActor | `03:4d34` UpdateCastActor | 69 | 0 | code 05:5605 | - |
| 3e | Puff | `03:4d39` InitPuff | `03:4d41` UpdatePuff | 3c | 0 | code 05:538e, 05:53c9, 05:649a | - |
| 3f | Falling figure (K. Rool Duel ending) | `03:4d4d` InitFallingFigure | `03:4d55` UpdateFallingFigure | 79 | 0 | code 05:53aa | - |
| 40 | Kong in the coaster car | `03:4bab` InitCoasterKong | `03:4bc0` UpdateCoasterKong | 77 78 | 9 | code 05:42eb | - |
| 41 | Coaster car | `03:4b31` InitCoasterCar | `03:4b48` UpdateCoasterCar | 62 | a | map | - |
| 42 | Rival coaster rider | `03:4ad1` InitRivalRider | `03:4ae3` UpdateRivalRider | 08 | 9 | code 03:4992 | - |
| 43 | King K. Rool | `05:658a` InitKRool | `05:65ac` UpdateKRool | 10 | boss | map | - |
| 44 | Krow | `05:6a4f` InitKrow | `05:6a6f` UpdateKrow | 13 | boss | map | - |
| 45 | King Zing | `05:7290` InitKingZing | `05:72a9` UpdateKingZing | 12 | boss | map | - |
| 46 | Kleaver | `05:6f69` InitKleaver | `05:6f82` UpdateKleaver | 11 | boss | map | - |
| 47 | Klubba | `03:4935` InitKlubba | `03:493d` UpdateKlubba | 7d | 0 | code 02:65d8 | - |
| 48 | Ranking figure | `03:4902` InitRankingFigure | `03:491a` UpdateRankingFigure | 7a 7b 5b | 0 | code 05:556d | 0 Mario, 1 Yoshi, 2 Diddy |
| 49 | Fired cannonball | `03:5cc2` InitFiredCannonball | `03:5cdd` UpdateFiredCannonball | 75 | 5 | code 03:4dbb (Kannon), 05:66d5, 05:671d | flip; X speed |
| 4a | Rival counter | `03:4858` InitRivalCounter | `03:4880` UpdateRivalCounter | 80 | 0 | code 05:4dec | - |
| 4b | Race DK Coin | `03:4836` InitRaceDkCoin | `03:483b` UpdateRaceDkCoin | 38 | 0 | map | always 2 |
| 4c | Track barrel | `03:57a0` InitTrackBarrel | `03:57b2` UpdateTrackBarrel | 70 | 0 | map | 0 check mark, 1 cross |
| 4d | Track gate | `03:46d5` InitTrackGate | `03:46f0` UpdateTrackGate | 84 | 5 | map | 0 or 1: which switch state opens it |
| 4e | Krow's egg | `03:43c5` InitKrowEgg | `03:43fa` UpdateKrowEgg | 81 | 5, bounced 3 | code 05:6ad6, 05:6c42, 05:6d77 | 0 beside Krow, 1 and 2 falling |
| 4f | Krow's egg (climb) | `03:44fc` InitKrowEggClimb | `03:4516` UpdateKrowEggClimb | 81 | 5 | code 05:6c03, 05:6eaa | - |
| 50 | Egg to throw | `03:4546` InitEggToThrow | `03:454f` UpdateEggToThrow | 81 | 9 | code 03:44a6 | - |
| 51 | Lost partner | `03:468e` InitLostPartner | `03:46b0` UpdateLostPartner | 33 51 | 0 | code 05:51d1 | - |
| 52 | Clapper | `03:4601` InitClapper | `03:4617` UpdateClapper | 86 | 6 | map | duration in units of 64 frames |
| 53 | Bonus prize coin | `03:4792` InitBonusCoin | `03:47f2` UpdateBonusCoin | 36 37 | 0 | map | 0 Banana Coin, 1 Kremkoin |
| 54 | Bonus prize DK Coin | `03:4792` InitBonusCoin | `03:47f2` UpdateBonusCoin | 38 | 0 | map | always 2 |
| 55 | Light barrel | `03:53b8` InitLightBarrel | `03:53e3` UpdateLightBarrel | 70 | 0 | map | duration in units of 64 frames |
| 56 | Kleaver's fireball | `03:5c29` InitKleaverFireball | `03:5c44` UpdateKleaverFireball | 3c | 5 | code 05:705d | flip; X speed |
| 57 | Fireball with cannonball | `03:5bad` InitFireCannonball | `03:5bba` UpdateFireCannonball | 3c 75 3c | 6 | code 05:715f | - |
| 58 | Launched cannonball | `03:5b94` InitLaunchedCannonball | `03:5bac` UpdateLaunchedCannonball | 75 | d | code 03:5c05 | - |
| 59 | King Zing's Zinger | `03:45cb` InitKingZingZinger | `03:45d8` UpdateKingZingZinger | 3c 1e 3c | 5 | code 05:72dc | - |
| 5a | Krow's Mini-Necky | `03:4590` InitKrowNecky | `03:45a4` UpdateKrowNecky | 2e | 2 | code 05:6e2b | flip |
| 5b | Donkey Kong (tied up) | `05:748e` InitCapturedDK | `05:74ad` UpdateCapturedDK | 7f | 0 | map | - |
| 5c | Donkey Kong (on a rope) | `05:7535` InitRopeDK | `05:7569` UpdateRopeDK | 7f | 0 | code 05:6766 | - |
| 5d | Empty type (never spawned) | `05:681d` InitEmptyObject | `05:681e` EmptyRoutine_05_681e | - | 0 | - | - |
| 5e | Bouncing cannonball | `03:5c61` InitBouncingCannonball | `03:5c9e` UpdateBouncingCannonball | 75 | 5 | code 05:66d5 | flip; bounce speed |
| 5f | Screech | `03:4253` InitScreech | `03:4260` UpdateScreech | 83 | 0 | map | - |
| 60 | Sinking isle | `03:4238` InitSinkingIsle | `03:4240` UpdateSinkingIsle | 88 | 0 | code 05:6423 | - |

Notes on single types:

- **Coins (`$09`, `$0a`, `$4b`, `$53`, `$54`)** share one init routine. A Kremkoin or DK
  Coin that is already recorded in `hLevelFlags` appears hollow and cannot be taken.
- **Bonus prizes (`$53`, `$54`)** stay invisible until `wBonusItemsLeft` is 0. Taking one wins the room.
- **Kruncha** cannot be defeated by stomping or rolling. While calm (class 6) it only knocks the player
  back. Any contact makes it angry: it switches to sprite set `$16`
  and class 5 until its timer ends.
- **Spiny** changes its class with its facing: a roll works from the front, but not from behind.
- **Mini-Necky** only dives by distance when it is above the player and within 40 (halved) pixels both ways.
- **Level target** has no height or speed threshold. It needs a player in state 07, 15 or 1c who is not moving up
  and not standing on an object.
- **Click-Clack** lies upside down after a stomp, can be carried, and gets up when its timer ends:
  `$64` steps after the stomp, `$d2` after being picked up, `$3c` after being put down. It also gets up when it lands
  after a throw.
- **Klobber** waits as a barrel, then chases the player. A hit turns it into a carriable barrel for a while.
- **Krockhead** parameter: 0 always up, 1 bobs, 2 up only during the shared countdown. The
  springy type throws the player.
- **Chest**: the first parameter is the number of extra hits, the next two are the id and parameter of the object it drops.
- **No-animal sign**: changes an animal back into the lead Kong and spawns its reward.
- **Bonus cannon** needs a cannonball (`$3a`) before it acts as a bonus barrel.
- **Track barrels** toggle `wTrackSwitch` (`$C5EF`), which opens one group of track gates and closes the other.
- **Race DK Coin** appears once `wRivalCount`, here the number of rival cars left, is 0.
- **Screech** waits until the player is Squawks, then follows a fixed route (`03:4365`): 47 steps
  of direction bits and duration.

## Unused

What was checked: the markers that the game builds in SRAM for all 46 levels and the 64
bonus rooms were read from an emulator and resolved to spawn records, and all callers
of the spawn routines were traced for ids.

- **Type `$5d`** has handlers that only return (`05:681d`, `05:681e`). No record and no code uses it.
- **Doorway modes** (`$1a`). Rooms only use mode 0 with exit 3, the way out. Nine more records exist for modes 0-2
  with exits 0-2 (`10:6360`-`63a0`). They describe bonus entrances in the level itself: open, behind a wall that a strong
  attack breaks (`03:5778`, remembered at `$C5AF`), and a picture shown only after the wall was opened.
  The code is complete, but no level has one. The placed doorways are mode 0, which keeps the invisible bit
  set, so the doorway picture (set `$6f`) is never drawn.
- **Coin parameter 3** (records `10:5ea8`, `10:5ed0`): coins normally use 0-2.
  Value 3 selects sprite set `$39`, a small coin that nothing else shows. Two chests with this coin
  (`10:6410`, `10:6418`) and two with a Kremkoin (`10:6400`, `10:6408`) are not placed either.
- **Kremkoins in the open**: the record for coin type `$09` with parameter 1 (`10:5ea0`) is not placed.
- **Bonus exit 2**: no bonus barrel (`10:5f20`, `10:5f38`) or bonus cannon (`10:6480`) uses it.
- **Bobbing Krockhead** (parameter 1, `10:63c0`): not placed.
- **No-animal signs** for Squawks and Enguarde (`10:64c8`, `10:64d0`) and one with a DK Coin
  as reward (`10:64a0`).
- **Chests** with a DK Coin (`10:6468`) or a hook (`10:6460`) inside.
- 154 of the 368 spawn records are never placed (see [levels.md](levels.md)). Most of the others are plain
  variants of ranges, facings and barrel directions.
- **Barrel sprite**: frame 2 of sprite set `$70`, a barrel with a minus sign, is not shown by any script or handler in bank 03.
- **Animation command `$88`** occurs in three scripts (`03:4ac4`, `03:5ff1`, `03:6068`), but the interpreter has no
  handler for it and skips it. Its argument 0 is then taken as frame 0.
- **Dead code**: `03:774c` clears a slot timer and is never called. `03:7185` is a lone `RET`.
- **`03:7818`-`7fff`** follows the last routine. The first 16 bytes repeat the end of `SetObjectAnim`, probably
  left by an older, longer build. The rest is memory noise.
