# Banana/Technical

<!-- infobox Object types=`$00` formation, `$0b` bunch; Bunch init=`03:6537`; Bunch update=`03:653f`; Sprite set=`$3a` (bunch), 4 frames; Counter=`hBananas`, BCD -->

How bananas work in the USA/Europe version. For a general description see
[Banana](Banana.md).

## Single bananas

A map marker whose record has type `$00` never becomes an object. `SpawnBananaGroup`
(`00:2340`) reads the number of bananas from byte 1 of the record and one offset for each
from the following bytes, and puts them in `wBananas` (`$c200`), a list of 20 slots of 8
bytes. The marker in SRAM keeps one "taken" bit per banana.

A touched banana gets a speed in byte 5 and 6 and a 1 in byte 7. `MoveCollectedBanana`
(`00:2077`) then moves it in screen coordinates and counts it only when it has left the
screen. `FinishPickups` (`05:4def`) credits those still in flight when a level ends.

When `hBananas` is `$99` the next banana writes 0 and adds 1 to `hLives`, which stops
at 255. `StartSession` (`05:4090`) clears the count, the save file has no field for it.

## Bunches

`UpdateBananaBunch` waits for contact bit 0 and then sets bit 6 of the slot state. From then
on it raises the state every fourth frame, takes a free slot of `wBananas` for a banana that
is already flying, and removes itself when the count reaches 11. That makes ten bananas. The
state is raised before the search, so a banana is lost if all 20 slots are in use.

## Formations

| Records | Shape | Markers in used maps |
|---|---|--:|
| `10:5ff0`, `10:6058` | one banana, in the centre or at the left edge of the cell | 3232 |
| `10:5ff8` | three in a row | 32 |
| `10:6000` | three in a column | 38 |
| `10:6010` | three on a diagonal going down | 2 |
| `10:6018`-`10:6030` | triangle of six, pointing in four directions | 68 |

The markers include those of the star rooms, which use the same records.

## Unused records

Five formations of three are not placed: the rising diagonal (`10:6008`), two gentle slopes
and two steep ones (`10:6038`-`10:6050`). There is also a chest record with a bunch that
needs three hits (`10:63e0`).

<!-- category Technical articles -->
<!-- category Items and objects -->
