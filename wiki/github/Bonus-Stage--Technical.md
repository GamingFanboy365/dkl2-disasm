# Bonus Stage/Technical

<!-- infobox Room headers=`10:4405`, 65 entries of 12 bytes; Title card=`05:62ca` ShowBonusIntro; Timer=`05:4747` UpdateBonusTimer; Prize=`03:47f2` UpdateBonusCoin; Song=`$13` -->

How bonus stages work in the USA/Europe version. For a general description see
[Bonus Stage](Bonus-Stage.md). The entrances and the way back are covered in
[Bonus Barrel/Technical](Bonus-Barrel--Technical.md).

## Room header

| Byte | Meaning |
|--:|---|
| 0, 1, 2 | room number, tileset, object set |
| 3-6 | flags, song, liquid row, wind or liquid list, as in a level header |
| 7 | type: 0 find the token, 1 collect the stars, 2 destroy them all, 3 warp |
| 8 | seconds, BCD |
| 9 | stars or enemies needed, BCD |
| 10, 11 | start position, map column and row |

Room numbers come in groups of five. Rooms `5 * n` to `5 * n + 4` belong to object set
*n*. All 65 headers name song `$13`. If an exit has no room, the lookup falls back to room
`00` (`00:03ef`).

## Title card

`ShowBonusIntro` returns at once for a warp. For the other types it unpacks one of three
pictures from bank `1c`, prints the goal and starts song `$13`. The text shakes because
`rSCY` switches between -2 and 2 every 8 frames below line `$78`. The card ends after 180
frames or when A, B or Start is pressed.

## Timer

`UpdateBonusTimer` subtracts 1 (BCD) from `wBonusSeconds` (`$c5f8`) whenever the low six
bits of `wFrameCounter` are 0. A second is therefore 64 frames, about 1.07 real seconds.
If the counter is already 0 at such a step, the time is up:

1. song `$14` starts,
2. `wExitLevel` is set to 1 and `wExitType` to 3,
3. `hExitDelay` is set to `$23`.

The timer is skipped while the stage is already ending and in warp rooms.

## Goal and prize

`wBonusItemsLeft` (`$c5f9`, BCD) starts with header byte 9. Stars and defeated enemies
count it down. Token stages start at 0, so their coin is visible from the beginning.

| Object type | Parameter | Prize | Stages |
|---|--:|---|--:|
| `$53` | 1 | Kremkoin | 46 |
| `$54` | 2 | DK Coin | 5 |

`InitBonusCoin` (`03:4792`) hides the coin until the counter is 0. If the bonus was won
before, it uses sprite set `$7e` (the hollow coin) and `UpdateBonusCoinDone` (`03:47ae`).
This routine still sets `wLevelComplete` and plays the winning song `$15`, but adds no
coin.

In a star stage the banana counter on screen counts stars. The real number of bananas
waits in `hSavedBananas` (`$ffed`).

## Unused content

- Room `24`, a finished star stage, and ten placeholder rooms. See
  [Unused Content/Technical](Unused-Content--Technical.md).
- The prize coin records with parameter 0 (`10:5ec0`, Banana Coin) and 3 (`10:5ed0`, the
  unused coin). The first is found only in placeholder rooms, the second nowhere.
- Bit 5 of the level flags and exit 2 are reserved for a third bonus stage. No level has
  one.

<!-- category Technical articles -->
<!-- category Systems -->
