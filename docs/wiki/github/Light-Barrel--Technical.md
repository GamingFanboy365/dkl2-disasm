# Light Barrel/Technical

<!-- infobox Object type=`$55`; Init=`03:53b8`; Update=`03:53e3`; Contact class=0; Sprite set=`$70`, frame 3; Spawn records=`10:6538`, 6 -->

How the Light Barrel works in the USA/Europe version. For a general description see
[Light Barrel](Light-Barrel.md).

## Countdown

The barrel writes four times its parameter to `$df6f`, the same countdown as that of the
[Krockhead Barrel](Krockhead-Barrel--Technical.md). One unit of the parameter lasts 64
frames.

| Parameter | Record | Frames | Level | Room `40` |
|--:|---|--:|--:|--:|
| 5 | `10:6538` | 320 | 6 | 5 |
| 10 | `10:6540` | 640 | 0 | 0 |
| 15 | `10:6548` | 960 | 6 | 0 |
| 20 | `10:6550` | 1280 | 6 | 0 |
| 25 | `10:6558` | 1600 | 1 | 0 |
| 30 | `10:6560` | 1920 | 0 | 0 |

The records with 10 and 30 are not placed.

## Slot state

At a touch the state becomes 5 and falls by one per frame down to 1 when the contact ends.
The sound is played only if it was below 2. That keeps the sound from repeating while the
player stays on the barrel, although the countdown is set again in every frame of contact.
The Krockhead Barrel has no such delay and stays silent for as long as the countdown runs.

## Darkness

Bit 7 of the level flags (`wLevelHeaderFlags`) marks a dark level. `UpdateLiquidSplit`
(`05:469a`) then chooses the background palette in every frame:

| `$df6f` | Palette |
|---|---|
| 0 | `$ff`, all colours black |
| 1 to 11 | normal, but black in 5 of every 16 frames |
| 12 and more | `$1b`, normal |

Only the background register is changed. The sprite palettes stay as they are.

<!-- category Technical articles -->
<!-- category Barrels -->
