# Bugs in the original game

Found while reading the code. "Tested" means the effect was reproduced in an emulator.
The others follow from the code but were not triggered in play.

## With a visible effect

| Address | Bug | Checked |
|---|---|---|
| `02:62cc` `CopySaveSlot` | The routine takes its destination with `pop bc`, which gives it its own return address. The copy is written to ROM and lost, so a damaged save is never repaired from its two backups. See [save.md](save.md) | tested |
| `05:4a1f` pause | Select while paused should do nothing in a level that is not cleared yet. The code jumps back to the Start test with the level's save flags in A, and bit 3 of those flags is "bonus 1 won". If it is set, Select resumes the game | tested |
| `05:4194` | Clearing a world never sets bit 7 of its flags, which the map reads as "cleared by Dixie" (`02:7732`). The mark is always Diddy's | code |
| `05:4097` | Banana Coins are saved and loaded, then set to 0 at the start of the session | code |
| `00:2094`, `00:24ef` | `wBonusItemsLeft` is not cleared when a bonus stage is lost. Back in the level (`wRoomType` = `$fe`) every banana and every defeated enemy still lowers it, and the "goal reached" sound plays when it gets to 0 | code |
| `05:43cf` | When the copy queue is full, the coin counter changes its timer instead of its "shown" value, so the digits are probably not redrawn | code |

## Without a known effect

| Address | Bug |
|---|---|
| `00:0c00` | Reads the facing byte where the frame byte was probably meant, so the test is always true and the player always falls off a rope object |
| `00:0985` | The wall test for states 23 and up only sets a register that is overwritten at once |
| `00:2516` `RemoveObject` | Clearing the "taken" flag of group member *n* clears those of members 1 to *n*. It is not known whether any placed object has such an index |
| `03:7596` | Vertical patrol mode 1 (follow a rope) tests a terrain bit that is never filled in for these objects. In an emulator a Klinger using it turned round once and then slid out of the map. Only two records use the mode (`10:5c50`, `10:5c68`) and neither is placed |
| `03:4746`, `03:474f` | Two `cp $02` tests of the track gate can never matter because of the zero tests before them |
| `03:4a87` | A missing `ld l, a` makes the rival car test its state instead of the terrain, so its jump state always ends on the next update |
| `03:5043` | Klobber tests the stomp bit where the wall bit was probably meant |
| `03:6090` `InitTntBarrel` | Sets flag bit 0 twice. The second was probably meant to be bit 1, gravity |
| `03:6ed3` | An inflated Puftup writes `$f8` to the terrain result byte, where a speed was probably meant |
| `05:4888` | The off-screen branch for the letter N jumps back to the test for O. N never gets that far |
