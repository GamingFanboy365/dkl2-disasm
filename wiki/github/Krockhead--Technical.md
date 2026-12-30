# Krockhead/Technical

<!-- infobox Object types=`$1f`, `$20` springy; Init=`03:54ae`, `03:54d8`; Update=`03:54ea`, `03:553a`; Contact class=8 (platform); Sprite set=`$1d`, 8 frames; Spawn records=`10:63b0`, 4 -->

How the Krockhead works in the USA/Europe version. For a general description see
[Krockhead](Krockhead.md).

Contact class 8 is a platform. `HitObjectWith` (`05:41eb`) ignores the class, and neither
handler calls `CheckDefeated`, so nothing can defeat a Krockhead.

## Type `$1f`

`InitKrockhead` starts it with frame 0 and the invisible flag (bit 5 of slot byte `$17`).
While that flag is set the object cannot be stood on. Every eighth frame `UpdateKrockhead`
takes one step:

- **Rise:** clears the flag and raises the frame number up to 3.
- **Sink:** lowers it to 0, then sets the flag.

| Parameter | Rises | Placed |
|--:|---|--:|
| 0 | always | 23 |
| 1 | for eight steps out of 16, sinks for the other eight | 0 |
| 2 | while the countdown `$df6f` runs | 42 |

## Countdown

A Krockhead Barrel (type `$3c`) writes its parameter times 4 to `$df6f`. The value drops
every 16 frames.

| Barrel parameter | Frames | Placed |
|--:|--:|--:|
| 5 | 320 | 4 |
| 10 | 640 | 3 |
| 15 | 960 | 2 |
| 20 | 1280 | 1 |

In Kleaver's Kiln `KleaverShake` (`05:70d7`) writes 32, which is 512 frames.

## Type `$20`

`UpdateKrockheadSpringy` waits until the player stands on it, starts `KrockheadThrowAnim`
(`03:55d5`), frames 4-7, and gives the player the launched state `18` with a Y speed of
-111, or -121 if A is held. A bounce off an enemy gives -101 or -111.

## Sinking under the weight

`KrockheadSink` (`03:5581`) moves the object 2 pixels down while the player stands on it and
back up afterwards. State bit 0 keeps track. Both types call it.

## Placement

69 in total: 62 in five levels, one in room `2a` (Redhot Ride) and six in room `2b` (Fiery
Furnace). The record for the bobbing kind, `10:63c0`, is not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
