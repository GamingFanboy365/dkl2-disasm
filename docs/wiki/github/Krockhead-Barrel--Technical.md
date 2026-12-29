# Krockhead Barrel/Technical

<!-- infobox Object type=`$3c`; Init=`03:5436`; Update=`03:5461`; Contact class=0; Sprite set=`$70`, frame 5; Spawn records=`10:5fa0`, 4 -->

How the Krockhead Barrel works in the USA/Europe version. For a general description see
[Krockhead Barrel](Krockhead-Barrel.md).

## Countdown

A touch writes four times the parameter to `$df6f`. `TickCountdown` lowers it by one every
16 frames, so one unit of the parameter lasts 64 frames. The address is `wRealHeld` in the
demo, where it holds the buttons of the player.

| Parameter | Record | Frames | Placed |
|--:|---|--:|--:|
| 5 | `10:5fa0` | 320 | 4 |
| 10 | `10:5fa8` | 640 | 3 |
| 15 | `10:5fb0` | 960 | 2 |
| 20 | `10:5fb8` | 1280 | 1 |

All barrels share the one countdown. A new touch overwrites it, also with a smaller value.

The slot state is 1 while the countdown runs, and `KrockheadBarrelFlickerAnim` (`03:54a5`)
then swaps frame 5 with a plain barrel (set `$6a`) every 6 animation ticks.
`InitKrockheadBarrel` tests the countdown too, so a barrel that scrolls into view during it
flickers at once.

## Who listens

`UpdateKrockhead` (`03:54ea`) reads the countdown only for Krockheads with parameter 2. See
[Krockhead](Krockhead--Technical.md). The same byte is the light of the
[Light Barrel](Light-Barrel--Technical.md), and in levels with a rising liquid it makes the
player test skip the liquid (`05:4e7c`).

## Placement

- Krockhead Klamber: 5, 10, 10, 15 and 20
- Mudhole Marsh: 5, 10 and 15
- Room `2B`, a bonus stage of Fiery Furnace: two with 5

<!-- category Technical articles -->
<!-- category Barrels -->
