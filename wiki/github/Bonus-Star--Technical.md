# Bonus Star/Technical

<!-- infobox Object type=`$00` (banana formation); Room type=1; Tiles=`$8780`, 8 tiles; Counter=`wBonusItemsLeft` (`$c5f9`), BCD -->

How the stars of the bonus stages work in the USA/Europe version. For a general description
see [Bonus Star](Bonus-Star.md).

## Bananas in disguise

Stars are not objects of their own. They are the same formations in `wBananas` as
[bananas](Banana--Technical.md). When `wRoomType` is 1, two things differ:

- `LoadLevel` saves `hBananas` in `hSavedBananas`, sets it to 0 and loads `StarTiles` from
  bank `1f` to `$8780` instead of `BananaTiles` (`00:312f` and following).
- `DrawBanana` (`00:1fea`) takes the branch at `00:205d`. It draws two sprites per star and
  switches between two pictures every eighth frame. A banana is a single sprite.

## Counting

When a collected star has left the screen, `00:2094` lowers `wBonusItemsLeft`. The byte
comes from byte 9 of the room header and is BCD. At 0 a sound is played and the prize coin
becomes visible. `UpdateBananaCounter` (`00:1c10`) shows this number in place of `hBananas`.

`hBananas` still counts up from 0 in the background. It cannot reach 100, since no room has
more than 40 stars, and `ReturnFromBonus` puts the saved value back.

In other bonus rooms real bananas pass the same code. It lowers `wBonusItemsLeft` if it is
not 0, so a banana in a "destroy them all" room would count as a defeated enemy. None of
these rooms contains bananas.

## Placement

The 14 used rooms hold 286 stars. The required number equals the number placed in all of
them except room `26` (Krazy Koaster), which needs 12 of 34.

## Unused

Room `24`, another roller coaster stage, needs 20 of its 26 stars in 25 seconds. No level
leads to it. See [Bonus Barrel](Bonus-Barrel--Technical.md).

<!-- category Technical articles -->
<!-- category Items and objects -->
