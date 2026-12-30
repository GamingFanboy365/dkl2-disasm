# Kremkoin/Technical

<!-- infobox Object types=`$53` prize, `$09` dropped, parameter 1; Init=`03:4792`, `03:666d`; Update=`03:47f2`, `03:66c9`; Contact class=0; Sprite set=`$37`, 8 frames; Counter=`hKremkoins` (`$ffb4`), BCD -->

How Kremkoins work in the USA/Europe version. For a general description see
[Kremkoin](Kremkoin.md). The routine that all coins share is on the
[Banana Coin](Banana-Coin--Technical.md) page.

## Bonus prize

`InitBonusCoin` calls `InitCoin` and hides the coin (bit 5 of slot byte `$17`).
`UpdateBonusCoin` clears its contact bit until `wBonusItemsLeft` is 0. In "find the token"
rooms that is the case from the start. Touching it starts the victory music and sets
`wExitTimer` to 35, `wExitType` to 3 and `wLevelComplete` to 1. `ReturnFromBonus`
(`00:0383`) then sets bit 3, 4 or 5 of `hLevelFlags`.

If that bit was already set, `InitCoin` shows frame 1 of set `$7e`, a coin with a tick, and
`InitBonusCoin` switches to `UpdateBonusCoinDone` (`03:47ae`). It ends the room in the same
way but adds nothing.

## The 47th coin

The last script of the K. Rool Duel fight runs state 13, `KRoolDropKremkoin` (`05:6780`). It
spawns type `$09` with parameter 1 at the position of the player, unless bit 2 of
`hLevelFlags` is set. `UpdateCoin` sets that bit, and only in boss levels (`hBossLevel`).
The script of Krocodile Kore does not contain state 13.

| Source | Kremkoins |
|---|--:|
| Rooms with a type `$53` prize | 46 |
| `KRoolDropKremkoin` | 1 |

## Unused

- **Kremkoin in the open.** Record `10:5ea0` (type `$09`, parameter 1) is not placed, and
  neither are two chests with a Kremkoin (`10:6400`, `10:6408`). Outside a boss level such a
  coin would not be remembered, so it could be collected again and again.
- **A fourth coin.** Set `$39` (`0b:6200`) has eight frames of a smaller coin in the design
  of the Kremkoin, probably an earlier version. Parameter 3 selects it. The records for it
  are complete: in the open (`10:5ea8`), as a bonus prize (`10:5ed0`) and in chests with one
  or three hits (`10:6418`, `10:6410`). None is placed.
- **Its counter.** By the arithmetic in `00:1f17` the fourth coin would add 1 to `$ffb6`.
  That byte is saved and loaded with the other coins (offset `$0c` of a slot) and has no
  other known use, so it is probably what remains of the counter.

<!-- category Technical articles -->
<!-- category Items and objects -->
