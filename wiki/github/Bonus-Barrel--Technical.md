# Bonus Barrel/Technical

<!-- infobox Object types=`$18` barrel, `$3b` cannon; Init=`03:60cb`, `03:5de5`; Update=`03:60f7`, `03:5df5`; Contact class=a (enter); Sprite sets=`$6d`, `$75` -->

How bonus entrances and bonus stages work in the USA/Europe version. For a general
description see [Bonus Barrel](Bonus-Barrel.md).

## Entrance objects

| Parameter | Meaning |
|--:|---|
| 0 | bonus exit number, 0-2 |
| 1 | not 0 = invisible (bit 5 of slot byte `$17`) |

`UpdateBonusBarrel` waits until the player is inside (slot state not 0) and makes the barrel
visible. When the slot timer reaches 0 it copies its position to the player, launches them
with `LaunchFromBarrel` (`03:6484`), sets `wPlayerControlLost` to 2 and writes the exit
number to `wExitType`. The Bonus Cannon has contact class 0 until a cannonball (type `$3a`)
is put in, then class a.

| Entrances | Total | Invisible |
|---|--:|--:|
| barrels to bonus stages | 46 | 9 |
| cannons to bonus stages | 5 | 0 |
| barrels to warps | 5 | 5 |

## Entering and returning

`LevelLoop` ends when `wExitLevel` is set, and `DispatchBonusExit` (`00:037e`) reads the
exit number. `wBonusRooms`, filled from bytes 17-19 of the level header, gives the room for
each exit. Bit 7 there marks a warp, which does not count towards the bonus total.

After a bonus stage `ReturnFromBonus` sets bit 3, 4 or 5 of `hLevelFlags` if it was won,
plus bit 6 once the number of set bits equals `hBonusCount`. The level is loaded again at
the position stored for that exit in header bytes 11-16, with `wRoomType` = `$fe`.

## Stage types

The room header stores the type (byte 7) and the time in BCD seconds (byte 8).

| `wRoomType` | Stage | Used | Unused |
|--:|---|--:|--:|
| 0 | find the token | 26 | 2 |
| 1 | collect the stars | 14 | 1 |
| 2 | destroy them all | 11 | 0 |
| 3 | warp | 3 | 8 |

`wBonusItemsLeft` (`$c5f9`, BCD) counts down the remaining stars or enemies. The prize stays
invisible until it reaches 0, and taking the prize wins the stage. It is object type `$53`
with parameter 1 (Kremkoin) in 46 stages and type `$54` with parameter 2 (DK Coin) in five.

## Unused content

- **Room `24`** (header `10:4637`, map `17:54f7`) is a finished star stage on a roller
  coaster: 25 seconds, 20 of 26 stars, four Flitters. No level refers to it, but it runs
  when forced.
- **Ten placeholder rooms** (`04 09 0E 13 18 1D 21 22 27 2C`) reuse the map of warp `05`
  with the tileset of their own world. Two are set up as token stages, eight as warps.
- **Bonus exit 2** is supported everywhere, but no placed entrance uses it.

<!-- category Technical articles -->
<!-- category Barrels -->
