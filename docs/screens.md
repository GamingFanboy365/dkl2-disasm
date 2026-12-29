# Screens, HUD and bosses

Covers bank `$02` from `$5D00` and all of bank `$05`. The save format is in [save.md](save.md).

## Order of the screens

| Screen | Routine |
|---|---|
| Copyright | 05:621f |
| Title | 05:60e4 |
| File select | 02:5ecc |
| World map | 02:6ff5 |
| Funky's Flights | 02:643b |
| Kong Kollege | 02:6308 |
| Klubba's Kiosk | 02:6565 |
| Bonus stage goal | 05:62ca |
| Game over | 02:5d00 |
| Ending: the keep explodes and a figure falls into the sea, after K. Rool Duel | 05:52db |
| Ending: Crocodile Isle sinks, after Krocodile Kore | 05:63e0 |
| Video Game Heroes, cast, staff credits | 05:5435, 05:55a3, 05:58a5 |

`ShowEnding` (05:406e) picks the ending by level and then runs the last three screens in a row.

Pictures are a compressed tile block plus a compressed tilemap; `tools/extractors/graphics.py` lists them.

## Title and demo

After 34 x 64 frames without input the title starts the demo (05:6185): level `$16`, Rickety Race, with input from
04:7F54. The input is a list of (held buttons, frames) pairs, read by 00:38b3. Bits 0-7 are A, B, Select, Start,
Right, Left, Up, Down.

The list has 34 pairs and no end mark. In an emulator run the Kong falls after 27 pairs and the demo ends, so the
last 7 pairs are not played.

## File select

Select switches between playing and erasing. Start, A or B confirms, and erasing asks once more (05:64d3).
The same screen shows the result of a save in Kong Kollege.

Cheats are entered here while Left or Right is held (05:40a6). At most 10 presses are kept, and the list is cleared
when the direction is released.

| Buttons | Effect | `hCheats` bit |
|---|---|---|
| A A B B | 50 lives | 0 |
| B B A A | 40 Banana Coins | 1 |
| A B A B | 47 Kremkoins | 2 |

The effects are applied when the game starts (05:412c). 47 Kremkoins is exactly Klubba's price.

## World maps

`hWorld` is 0 for the main map and 1-7 for the worlds: Gangplank Galleon, Krem Cauldron, Krazy Kremland, Gloomy
Gulch, K. Rool's Keep, Lost World, Flying Krock.

`WorldMapGraphics` (02:77ad) has the graphics of each world, `WorldMapLayouts` (02:77dd) its nodes and paths.

A node has 8 bytes: type, x, y, the paths to the left, right, up and down (`$FF` = none), and the scroll position.

| Type | Meaning |
|---|---|
| `$00`-`$2D` | Level. Bit 6 is added for the last level of a world |
| `$80`, `$81`, `$82` | Funky's Flights, Kong Kollege, Klubba's Kiosk |
| `$83`-`$89` | Entrance of world 1-7 |

A path has 6 bytes: target node, number of waypoints, two (x, y) waypoints. Worlds with straight paths share one
list in which path n leads to node n. A path is open when the level at either end is cleared (02:75a6).

After a level is cleared the Kongs walk on by themselves, in the direction given by
`LevelExitDirections` (02:7eeb).

## Shops

All three shops use one routine (02:6796) and one data layout, the shop header:

| Offset | Contents |
|---|---|
| 0, 2, 4 | Pointers to the greeting, farewell and refusal lists, four messages each |
| 6 | Number of options |
| 7 | Pointers to the options, then to the free variant of option 1 |

A message is a line count (1-3) and that many strings. The message is picked by the frame counter.

| Shop | Price |
|---|---|
| Funky's Flights | 2 Banana Coins, free after the first flight in a world |
| Kong Kollege | 2 Banana Coins, the first save in each world is free |
| Klubba's Kiosk | 47 Kremkoins, once |

For Klubba the two coin counters are swapped before and after the shop code (02:6683).

## Text

`PrintString` (00:0552) takes characters from `$20` on through a 67-byte table at 00:0578 that gives the tile number.
`$FF` in the table skips a cell, `$FE` draws an empty tile. A string ends with `$FF` or any byte below `$20`.

- Two Kong Kollege strings have no `$FF` and rely on the second rule (near 02:6c72).
- The world maps load fewer font tiles, so their strings use the digits 0 and 2 for the apostrophe and full stop.
- The staff credits have their own character code (05:5949).

## HUD and level effects

| What | Routine |
|---|---|
| Hearts, icon of the second Kong | 05:4408, 05:4430 |
| Coin counter after a pickup | 05:4352 |
| K-O-N-G letters | 05:47fc |
| Bonus stage timer, BCD seconds of 64 frames | 05:4747 |
| Rising liquid | 05:4597, lists at 05:4631 |
| Palette change at the liquid surface | 05:469a |
| Wind zones and drifting leaves | 05:4a43, 05:4b6c |
| Animated tiles, types 1-7 | 05:4487 |
| Pause | 05:49c6. Select while paused leaves a level that is already cleared |

## Bosses

Boss objects run a script of (state, parameter) pairs. The engine at 05:75bd loads the next pair when the state
byte is `$0F` and calls the state's routine from a table. Bit 4 of the state byte marks the first call.
Flight paths are lists of (x, y) tiles, one for each facing (05:7664).

| Object | Boss | Script | States |
|---|---|---|---|
| `$43` | K. Rool | 05:685d, Krocodile Kore 05:691d | 05:65bd |
| `$44` | Krow (world 1) | 05:6c8b | 05:6a87 |
| `$44` | Kreepy Krow (other worlds) | 05:6f22 | 05:6d0a |
| `$45` | King Zing | 05:7428 | 05:72df |
| `$46` | Kleaver | 05:7193 | 05:6f93 |
| `$5B` | Donkey Kong in Stronghold Showdown | 05:7500 | 05:74be |

## Super Game Boy

`hNoSGB` is 0 on a Super Game Boy. 04:4283 points to 21 palette packets of 16 bytes: a length, then a PAL01 or PAL23
command with seven colours. World maps choose one through 02:71de. Packets 16 and 20 (counting from 0) are identical.

## Unused

| Address | What |
|---|---|
| 02:5ea5 | Marks worlds and levels in slot 1 as cleared. Probably a test routine |
| 02:630b | Second entry of Kong Kollege with a different start state |
| 02:67e7 | Third option type in shops: price and a pointer to a message to buy. Every option is of type 0 or `$FF` |
| 02:7b2d | The Lost World has a map entrance name, but no entrance node. It repeats the name of the Flying Krock |
| 02:7f19-7fff | Leftover bytes, no reference found |
| 05:4a3a | Ends the level as if it had been won. Nothing calls it |
| 05:4497 | Entry 0 of the tile animation table is not reached |
| 05:6d0a | States 8 and 9 of Kreepy Krow are null pointers |
| 05:776e-7fff | Leftover bytes, mostly runs of set or clear bits |
| 04:7f8a-7f97 | The last 7 pairs of the demo |

Save data without effect is listed in [save.md](save.md#bugs-and-unused-data).

## Smaller map details

- `02:7562` `GetOpenDirections` tests Select and then runs only a `nop`, probably a
  disabled debug option.
- `02:75fb`: from an uncleared level, the path to a shop is open only when the shop comes
  earlier in the node list.
- `02:752c`: Klubba's node on the main map shows the completion marks of the Lost World.
