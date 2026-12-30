# Banana Coin/Technical

<!-- infobox Object type=`$09`, parameter 0; Init=`03:666d`; Update=`03:66c9`; Contact class=0; Sprite set=`$36`, 8 frames; Counter=`hBananaCoins` (`$ffb3`), BCD -->

How Banana Coins and the shared coin code work in the USA/Europe version. For a general
description see [Banana Coin](Banana-Coin.md).

## One routine for all coins

`InitCoin` serves the types `$09`, `$0a`, `$4b`, `$53` and `$54`. The first parameter
chooses the sprite set (`$36` + parameter) and, once collected, the counter (`$ffb3` +
parameter).

| Parameter | Coin | Sprite set | Counter |
|--:|---|---|---|
| 0 | Banana Coin | `$36` | `hBananaCoins` (`$ffb3`) |
| 1 | [Kremkoin](Kremkoin--Technical.md) | `$37` | `hKremkoins` (`$ffb4`) |
| 2 | [DK Coin](DK-Coin--Technical.md) | `$38` | `hDKCoins` (`$ffb5`) |
| 3 | unused coin | `$39` | `hSavedUnused` (`$ffb6`) |

A touched coin sets bit 7 of its slot state, plays sound 9 and changes to screen
coordinates. `DrawCollectedCoin` (`00:1ef0`) moves it to the counter, at most 15 pixels per
frame, and adds 1 in BCD unless the counter is `$99`. `FinishPickups` (`05:4def`) credits
coins that are still on the way when a level ends.

## Sources

| Source | Coins |
|---|--:|
| Records in levels (`10:5e98`) | 99 |
| Chests (`10:63f8`) | 4 |
| No-animal signs (`10:64a8`) | 9 |
| `BossDefeatedReward` (`05:6c64`) | 4 |

`BossDefeatedReward` spawns the coin at the position of the player. All four bosses that use
it are in bank `05`; [King K. Rool](King-K-Rool.md) has other prizes.

## Saving

`LoadSelectedSlot` (`02:6245`) loads the count from offset 9 of the slot, but `StartSession`
sets it to 0 right afterwards (`05:4097`). The cheat then overwrites it with `$40`.

## Unused

- Two bonus prize records are not placed in any used room: a Banana Coin (`10:5ec0`), which
  only placeholder rooms contain, and the fourth coin (`10:5ed0`).
- A chest with a Banana Coin that needs three hits (`10:63f0`) is not placed.
- The fourth coin is described on the [Kremkoin](Kremkoin--Technical.md) page.

<!-- category Technical articles -->
<!-- category Items and objects -->
