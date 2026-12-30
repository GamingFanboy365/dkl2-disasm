# DK Coin/Technical

<!-- infobox Object types=`$0a` level, `$4b` race, `$54` bonus prize; Init=`03:666d`, `03:4836`, `03:4792`; Update=`03:66c9`, `03:483b`, `03:47f2`; Contact class=0; Sprite set=`$38`, 8 frames; Counter=`hDKCoins` (`$ffb5`), BCD -->

How DK Coins work in the USA/Europe version. For a general description see
[DK Coin](DK-Coin.md). The routine that all coins share is on the
[Banana Coin](Banana-Coin--Technical.md) page.

## Types

All of them have parameter 2.

| Type | Record | Coins | Behaviour |
|---|---|--:|---|
| `$0a` | `10:5e90` | 33 | visible from the start |
| `$4b` | `10:5eb0` | 1 | hidden until `wRivalCount` is 0 (Rickety Race) |
| `$54` | `10:5eb8` | 5 | prize of the rooms `0D`, `1E`, `1F`, `20` and `2B`, hidden until `wBonusItemsLeft` is 0 |
| `$0a` | from code | 1 | `KRoolBeatenAgain` (`05:681f`), state 12 of the script of Krocodile Kore |

`UpdateCoin` sets bit 1 of `hLevelFlags`. `LevelFailed` (`00:0363`) stores these flags as
well, which is why the coin stays collected after a lost life. If the bit is set, `InitCoin`
shows frame 0 of set `$7e` and selects an update handler that does nothing. K. Rool does not
drop his coin again when the bit is set.

A bonus prize needs two flags: bit 1 for the coin and bit 3, 4 or 5 for the won room, which
`ReturnFromBonus` adds.

## Ranking

`SetRanking` (`05:54f3`) compares `hDKCoins` with `$40` and `$30`. The scores of the rivals
are constants: `$39` for figure 0 (Mario) and `$29` for figure 1 (Yoshi). 30 coins are
therefore needed for second place and 40 for first.

`UpdateWorldFlags` (`02:7750`) sets bit 1 of a world's flags when all levels of that world
have their coin.

## Unused

- A chest (`10:6468`) and a no-animal sign (`10:64a0`) with a DK Coin inside are complete
  but not placed.
- The placeholder rooms `21`, `22` and `2C` contain type `$54` prizes, but no level leads
  there.

<!-- category Technical articles -->
<!-- category Items and objects -->
