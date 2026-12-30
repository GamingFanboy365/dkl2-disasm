# Klinger/Technical

<!-- infobox Object type=`$02`; Init=`03:7039`; Update=`03:704c`; Contact class=2; Sprite sets=`$0a`, 8 frames, `$34`, 4 frames; Spawn records=`10:5c40`, 6 -->

How the Klinger works in the USA/Europe version. For a general description see
[Klinger](Klinger.md).

## Setup

`InitKlinger` moves the object one pixel to the right of the position in the record, then
calls `InitVerticalPatrol` (`03:74e4`). Contact class 2: a stomp, a roll or a strong attack
defeats it. The player gets neither stomp nor roll flag while bit 2 or 3 of `wPlayerFlags`
(on a rope) is set, so contact on a rope always hurts.

| Parameter | Meaning | Values in the ROM |
|--:|---|---|
| 0 | facing, 1 = left | 0, 1 |
| 1 | 0 = patrol range, 1 = rope ends | 0, 1 |
| 2, 3 | top and bottom in cells | -1 and 1, -2 and 2 |
| 4 | speed up | -8 |
| 5 | speed down | 25 |

## Movement

`UpdateVerticalPatrol` (`03:7556`) reverses the target Y speed when the object enters the
top cell or leaves the bottom one. `UpdateKlinger` then compares the direction with the slot
state and changes the script:

- **Up**, state 0: `KlingerAnim` (`03:708c`), frames 0-7, 6 frames each.
- **Down**, state 1: `KlingerDownAnim` (`03:7099`) holds frame 5.

`KlingerDefeatAnim` (`03:709d`) switches to set `$34`. Set `$0a` has a hit box that reaches
24 pixels up and 16 pixels to one side only.

## Placement

| Range | Facing left | Facing right |
|---|--:|--:|
| one cell up and down | 27 | 10 |
| two cells up and down | 28 | 17 |

82 in total: 75 in eight levels, four in room `02` (Topsail Trouble) and three in room `32`
(Dungeon Danger).

## Unused rope mode

Records `10:5c50` and `10:5c68` set parameter 1 and have no range. `UpdateVerticalPatrol`
then tests bit 4 (vertical rope) of the terrain result at `03:7596`. That byte is never
filled in for objects without terrain collision. In an emulator such a Klinger turned round
once and then slid out of the map. Neither record is placed.

<!-- category Technical articles -->
<!-- category Enemies -->
