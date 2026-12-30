# Chest/Technical

<!-- infobox Object type=`$39`; Init=`03:5e54`; Update=`03:5e78`; Contact class=9, d when thrown; Sprite set=`$1b`, 1 frame; Spawn records=`10:63d0`, 20 -->

How the chest works in the USA/Europe version. For a general description see
[Chest](Chest.md). Lifting and throwing are described on the [Barrel](Barrel--Technical.md)
page.

## Parameters

| Parameter | Meaning |
|--:|---|
| 0 | hits needed before the last one: 0 or 2 |
| 1 | type of the object it drops, `$ff` would be none |
| 2 | parameter of that object |

`InitChest` copies them to bytes 0 to 2 of the extra data of the slot.

## Hits

`UpdateChest` calls `HitChest` (`03:5efb`) when contact bit 0 is set, both while the chest
is carried and while it is thrown. The bit only comes from `HitObjectWith` (`05:41eb`), so
the target has to be an enemy or another object that this test accepts. The terrain is
tested separately:

- On the floor the X speed drops to three quarters each frame until it is 0. Then the chest
  returns to state 0 and class 9.
- At a wall it stops at once.

`HitChest` stops the chest. Unless the slot timer is still running, it sets the timer to 5
and lowers the hit counter. The timer keeps one contact from counting several times.

With the counter at 0 the chest plays the nine frames of set `$43`. At frame 2
`DropChestReward` (`03:5f44`) spawns the reward at the position of the chest.

## Records

| Reward | One hit | Three hits |
|---|---|---|
| Red Balloon | `10:63d8`, 2 placed | `10:63d0`, 2 placed |
| banana bunch | `10:63e8`, 1 placed | `10:63e0` |
| Banana Coin | `10:63f8`, 4 placed | `10:63f0` |
| Kremkoin | `10:6408` | `10:6400` |
| unused fourth coin | `10:6418` | `10:6410` |
| letter K | `10:6420`, 2 placed | `10:6428` |
| letter O | `10:6430` | `10:6438` |
| letter N | `10:6440`, 1 placed | `10:6448` |
| letter G | `10:6450` | `10:6458` |
| hook | `10:6460` | - |
| DK Coin | `10:6468` | - |

The 14 records without a number are not placed. The [hook](Hook.md) record leads to the same
object that is placed in levels as something to hang from. The fourth coin is described
under [Kremkoin](Kremkoin--Technical.md).

<!-- category Technical articles -->
<!-- category Items and objects -->
