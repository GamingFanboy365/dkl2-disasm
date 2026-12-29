# Click-Clack/Technical

<!-- infobox Object type=`$2b`; Init=`03:678c`; Update=`03:67ab`; Contact class=2, on its back 9, 2 or 6; Sprite sets=`$1f`, 10 frames, `$20`, 12 frames; Spawn records=`10:5bc8`, 2 -->

How the Click-Clack works in the USA/Europe version. For a general description see
[Click-Clack](Click-Clack.md).

## Modes

Click-Clack is a walker (`InitWalker`, speed 15) that keeps its mode in byte 6 of the extra
data. It does not use `CheckDefeated` but tests the contact bits itself.

| Mode | Meaning | Class |
|--:|---|--:|
| 0 | walks | 2 |
| 1 | turns over, `ClickClackFlipAnim` (`03:6944`) | 0 |
| 3 | lies on its back, carried or thrown | see below |
| 2 | gets up, `ClickClackWakeAnim` (`03:6958`) | 6 |
| 4 | defeated, `ClickClackDefeatAnim` (`03:6938`) | 0 |

From mode 0 a stomp leads to mode 1, a roll or a strong attack to mode 4. In modes 2 and 3
any of the three defeats it.

## On its back

`UpdateClickClackLying` (`03:6859`) chooses the class in each frame while it rests:

| Player | Class | Effect |
|---|--:|---|
| holds an object | 6 | is knocked back |
| can stomp, rolls or has a strong attack | 2 | defeats it |
| else | 9 | can pick it up |

It is also the only resting object of class 9 that thrown objects hit. `HitObjectWith`
(`05:41eb`) has a test for its update index, `$29`.

## Timer

| Event | Slot timer | Frames |
|---|--:|--:|
| landed on its back | 100 | 200 |
| picked up | 210 | 420 |
| put down | 60 | 120 |

`UpdateCarriable` has two special cases for this. When the timer ends, `StartClickClackWake`
(`03:68b0`) starts mode 2. If the object is still in the hands, it takes it away and puts
the player in state `07`.

## After a throw

When the flight ends, wall contact or a hit leads to mode 4. A landing without either leads
to mode 2.

## Placement

34 with a range of one cell to each side and three with two cells, all with movement 2 and
facing left. That is 34 in seven levels and three in room `1c` (Screech's Sprint). Both
records are used.

<!-- category Technical articles -->
<!-- category Enemies -->
