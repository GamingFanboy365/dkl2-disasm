# KONG Letters/Technical

<!-- infobox Object type=`$08`; Init=`03:65e3`; Update=`03:6611`; Contact class=0; Sprite set=`$35`, 1 frame; Spawn records=`10:5e70`, 4 -->

How the KONG Letters work in the USA/Europe version. For a general description see
[KONG Letters](KONG-Letters.md).

## Collecting

The only parameter is the letter, 0 to 3 for K, O, N and G. `InitKongLetter` removes the
object at once if its bit in `wKongLetters` (`$df23`) is set.

On contact `UpdateKongLetter` sets bit 7 of the slot state and changes the position to
screen coordinates. `DrawCollectedLetter` (`00:1e6e`) moves the letter to the status bar,
sets its bit in `wKongLetters` on arrival and frees the slot. Letters still in flight when
the level ends are credited by `FinishPickups` (`05:4def`).

`UpdateKongLetters` (`05:47fc`) draws the letters that were found for as long as
`wLetterTimer` runs. If the low four bits are all set when the timer ends, it sets bit 4,
lets the letters fly off in turn and calls `GiveLetterLife` (`05:48e3`), which adds 1 to
`hLives` up to 255.

## Keeping letters

`RunLevel` clears `wKongLetters` whenever a level starts from the map. If `hContinueLevel`
equals the level, it loads the copy `hContinueLetters` that the star barrel made. Bonus
rooms do not touch the variable.

## Sprite

Set `$35` stores all letters as a single frame of eight sprites. The object draws two of
them, starting at letter x 4 tiles, with the layout at `00:1f91`. The layout of the set
itself is all zero.

## Placement

153 letters are placed in 39 levels. Gusty Glade has only O and G and Hothead Hop only O, N
and G. The missing three come from chest records with type `$08` as reward: `10:6420` (K,
two placed) and `10:6440` (N, one placed).

The chest list also has O and G, and all four letters in a version that needs three hits.
None of these six records is used (`10:6428`-`10:6438`, `10:6448`-`10:6458`).

## Quirk

When the N is off the screen, `05:4888` jumps back to the test for the O. The N never moves
that far, so this has no effect.

<!-- category Technical articles -->
<!-- category Items and objects -->
