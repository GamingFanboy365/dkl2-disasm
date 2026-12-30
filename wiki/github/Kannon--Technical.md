# Kannon/Technical

<!-- infobox Object types=`$2e` Kannon, `$49` cannonball, `$2f` barrel; Init=`03:4d62`, `03:5cc2`, `03:5f86`; Update=`03:4d8c`, `03:5cdd`, `03:5fa7`; Contact class=2, cannonball 5, barrel 3; Sprite sets=`$0d`, 5 frames, `$0e`, 2 frames; Spawn records=`10:5bd8`, 8 -->

How Kannon works in the USA/Europe version. For a general description see
[Kannon](Kannon.md).

## Setup

| Parameter | Meaning | Values in the ROM |
|--:|---|---|
| 0 | facing | 0, 1 |
| 1 | 0 = cannonballs, 1 = barrels | 0, 1 |
| 2 | delay for the slot timer | 60, 30 |

`InitKannon` sets the slot timer to 0, so the first shot follows at once. After that the
delay counts every second frame: a shot every 120 or 60 frames.

## Shooting

`UpdateKannon` reloads the timer and calls `SpawnFromObject` (`03:77b2`) with type `$49` or
`$2f`, 7 pixels in front, 12 pixels up, speed 25. If no slot is free, the shot is dropped,
the timer runs on, and neither sound nor `KannonFireAnim` (`03:4dd3`) is started. There is
no test for the distance or direction of the player.

## The shots

| | Cannonball, `$49` | Barrel, `$2f` |
|---|---|---|
| Class | 5 | 3 |
| Player | always hurt | hurt unless stomping |
| Terrain | none | breaks on the floor |
| After a hit | class 0 until 18 frames or so later, then 5 again | breaks |

- The cannonball sets the slot timer to 10 at a touch and turns back to class 5 when it
  reaches
1. A strong attack has the same effect, so it cannot be destroyed.
- In levels with `hBossLevel` set a fired barrel that breaks in the air leaves a carriable
  cannonball (type `$3a`). Kannon does not appear there, but King K. Rool uses the same
  barrels.

## Placement

| Setting | Left | Right |
|---|--:|--:|
| cannonballs, delay 60 | 5 | 2 |
| barrels, delay 30 | 1 | 0 |

The barrel Kannon is in Rattle Battle.

## Unused settings

Cannonballs with the short delay (`10:5be0`, `10:5c00`), barrels with the long delay
(`10:5be8`, `10:5c08`) and the barrel Kannon that faces right (`10:5c10`) are not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
