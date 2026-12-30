# Spiny/Technical

<!-- infobox Object type=`$04`; Init=`03:6a29`; Update=`03:6a36`; Contact class=4 facing the player, else 5; Sprite set=`$21`, 12 frames; Spawn records=`10:5a88`, 8 -->

How the Spiny works in the USA/Europe version. For a general description see
[Spiny](Spiny.md).

## Setup

`InitSpiny` calls `InitWalker` (`03:7513`) with `SpinyAnim` (`03:6a6a`) and starts with
contact class 4. The walking speed is 12.

## Class by facing

`UpdateSpiny` chooses the class anew in every frame. It takes the sign of the X distance in
`hObjectDistances` (object minus player), combines it with the facing by XOR and gets:

| Spiny | Class | Defeated by |
|---|--:|---|
| faces the player | 4 | roll, strong attack |
| faces away | 5 | strong attack |

The player's side (`05:4f80`) makes the same distinction. Class 4 hurts on a stomp and on
any touch without a roll, class 5 on every touch. With bit 6 of `wPlayerFlags` set neither
class hurts: Rambi has it all the time, Rattly while he can stomp.

After `CheckDefeated` the routine clears the contact bit, so a failed attack leaves no
trace.

| Script | Address | Frames |
|---|---|---|
| walk | `03:6a6a` | 0-7, 6 frames each |
| turn | `03:6a7c` | 8, turn, 9, 8 |
| defeat | `03:6a88` | 10, 11 |

The class changes in the middle of the turn, when `anim_turn` flips the facing.

## Placement

| Movement | Range | Left | Right |
|---|---|--:|--:|
| 0, turns at walls | - | 21 | 0 |
| 1, fixed line | one cell to each side | 24 | 0 |
| 1, fixed line | two cells to each side | 5 | 0 |
| 2, on the floor | one cell to each side | 2 | 0 |
| 3, turns where the flat floor ends | - | 55 | 10 |

117 in total: 105 in 17 levels and 12 in rooms `16`, `35`, `37`, `38` and `3a`. The unused
room `18` has three more.

## Unused settings

`10:5a98` (movement 2, two cells) and `10:5ab8` (movement 0, facing right) are not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
