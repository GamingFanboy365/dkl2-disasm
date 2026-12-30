# Bugs/Technical

<!-- infobox Version=USA/Europe; With visible effect=5; Without known effect=10 -->

Errors found by reading the code of the USA/Europe version. For a general description see
[Bugs](Bugs.md). "Tested" means that the effect was reproduced in an emulator.

## With a visible effect

| Address | Error | Basis |
|---|---|---|
| `02:62cc` `CopySaveSlot` | takes its destination with `pop bc` and gets its own return address. The 80 bytes are written to ROM addresses, so backups are never copied back | tested |
| `05:4a1f` pause | for an uncleared level the code jumps back to the test for Start with the level flags in A. Bit 3 of the flags means "bonus stage 1 won" and is also the Start bit, so Select resumes the game | tested |
| `05:4097` `StartSession` | clears the Banana Coins that were just loaded from the slot | code |
| `05:4194` | a cleared world gets only bit 0. The map tests bit 7 for Dixie's mark (`02:7732`), which nothing sets | code |
| `00:2094`, `00:24ef` | `wBonusItemsLeft` keeps its value when a bonus stage is lost. In the level `wRoomType` is then `$fe`, so bananas and defeated enemies go on lowering it. At 0 sound `$0e` plays | code |
| `05:43cf` coin counter | when the copy queue is full, the routine increments `wCoinTimer` instead of the shown value. The digits are then probably not drawn again until the number changes | code |

## Without a known effect

| Address | Error |
|---|---|
| `00:0985` | the wall test for player states `$23` and up sets a register that is overwritten at once |
| `00:0c00` | reads the facing byte where the frame byte was probably meant. The test is always true and the player always drops from a rope object |
| `00:2516` `RemoveObject` | clearing the "taken" flag of member *n* of a group clears those of members 1 to *n* |
| `03:4746`, `03:474f` | two comparisons in the track gate code can never matter, because zero was tested before |
| `03:4a87` | a missing `ld l, a` makes the rival cart test its state instead of the terrain. Its jump state ends on the next update |
| `03:5043` | Klobber tests the stomp bit where the wall bit was probably meant |
| `03:6090` `InitTntBarrel` | sets flag bit 0 twice. The second was probably meant to be bit 1, gravity |
| `03:6ed3` | an inflated Puftup writes `$f8` to the terrain result, where a speed was probably meant |
| `03:7596` | vertical patrol mode 1 (follow a rope) tests a terrain bit that is never filled in. A Klinger that uses it slides out of the map (tested). Only the unplaced records `10:5c50` and `10:5c68` select the mode |
| `05:4888` | the off-screen branch for the letter N jumps back to the test for O. The letter never gets that far |

## Sloppy data

- Two Kong Kollege strings near `02:6c72` have no end mark. The next byte is below `$20`
  and ends them too.
- Three barrel scripts (`03:4ac4`, `03:5ff1`, `03:6068`) contain the player command `$88`,
  which objects do not have. It is skipped, and its argument 0 is shown as frame 0 for 3
  steps.
- In bonus and warp rooms Select always ends the pause, without a sound. `HandlePause`
  returns there before it looks at the level flags.
- If a bonus exit had no room, `00:03ef` would load room `00`. No placed entrance does
  this.

<!-- category Technical articles -->
<!-- category Systems -->
