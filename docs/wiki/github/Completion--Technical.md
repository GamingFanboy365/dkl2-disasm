# Completion/Technical

<!-- infobox Percentage=`02:60e8` DrawFilePercent; Endings=`05:406e` ShowEnding; Ranking=`05:54f3` SetRanking; Levels with an ending=`$2c`, `$2d` -->

How the completion percentage and the endings work in the USA/Europe version. For a
general description see [Completion](Completion.md).

## Percentage

`DrawFilePercent` goes through the 50 level flag bytes of a slot and counts bits 0
(cleared), 3, 4 and 5 (bonus stages won) in BCD. The highest possible count is 46 + 51 = 97.

| Count | Shown |
|--:|---|
| 0 | empty slot |
| 1-49 | the count |
| 50-73 | count + 1 |
| 74-96 | count + 3 |
| 97 | 100 |

The routine adds 1 from 50 on, then 2 more if the result is 75 or higher. The values 50,
75 and 76 cannot appear.

## Endings

`wEndingRequested` is set by the final bosses. `PlayEnding` (`00:01c0`) then calls
`AutoSaveAfterEnding` (`02:5ec1`), `ShowEnding` and returns to the title screen.

| Step | Routine | Song |
|---|---|---|
| level `$2d` | `ShowKRoolFall` (`05:52db`), 15 explosions | none |
| level `$2c` | `ShowIsleSinking` (`05:63e0`) | `$12` |
| ranking | `ShowVideoGameHeroes` (`05:5435`) | `$02` |
| cast | `ShowCast` (`05:55a3`) | `$24` |
| credits | `ShowStaffCredits` (`05:58a5`) | `$08` |

The ending does not depend on whether the level was cleared before.

## Ranking

`SetRanking` compares `hDKCoins` (BCD) with `$40` and `$30`. The rivals have fixed scores,
`$39` and `$29`. The figures are object type `$48`, placed from left to right as third,
first and second.

| Figure | Sprite set |
|---|---|
| Mario | `$7a` |
| Yoshi | `$7b` |
| Diddy | `$5b` |

The scores are drawn at `$9a04`, `$9a09` and `$9a0e`. A or B continues.

## Coin totals

| Source | DK Coins | Kremkoins |
|---|--:|--:|
| placed in levels | 33 | 0 |
| object type `$4b`, visible once `wRivalCount` is 0 (level `$16`) | 1 | 0 |
| bonus rooms | 5 | 46 |
| K. Rool, `KRoolBeatenAgain` (`05:681f`) in level `$2c` | 1 | 0 |
| K. Rool, `KRoolDropKremkoin` (`05:6780`) in level `$2d` | 0 | 1 |
| total | 40 | 47 |

K. Rool's coins are dropped only while bit 1 (DK Coin) or bit 2 (Kremkoin) of the level
flags is clear.

<!-- category Technical articles -->
<!-- category Systems -->
