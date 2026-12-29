# Screech/Technical

<!-- infobox Object type=`$5f`; Init=`03:4253`; Update=`03:4260`; Contact class=0; Sprite set=`$83`, 6 frames; Spawn record=`10:6510`; Route=`03:4365`, 47 steps -->

How Screech works in the USA/Europe version. For a general description see
[Screech](Screech.md).

## Start

Screech has no parameters. He stands at (2638, 1518) in level `$11`, 64 pixels to the right
of the Squawks barrel. `UpdateScreech` waits until both conditions hold:

- `wPlayerCharacter` is 2 or higher, so any animal would do
- Screech is on the left of the player

He then sets bit 0 of his state byte, sets `wRivalCount` to 0 and starts music `$11`.

## Route

Each step at `ScreechPath` is a pair of bytes. Bits 0-3 of the first are right, left, up and
down, and the second is a number of frames. A step with the number n lasts n + 1 frames.
Each axis has the target speed 16, 0 or -16, which is one pixel per frame. Diagonal steps
set both.

All 47 steps take 7829 frames, about 131 seconds. At full speed they lead to (551, 1224),
next to the No-Animal Sign at (526, 1292). For comparison, the forward speed of Squawks
is 30.

`DespawnFarObject` skips update index `$5d`, so Screech is never removed for being too far
away.

## End

| Event | Result |
|---|---|
| The player is a Kong again | bit 1 of the state is set, Screech stops, music `$02` |
| The byte `$0f` in the route is reached | music `$06`, `wExitTimer` = `$28`, `wPlayerControlLost` = 1: the player falls and loses a life |

In the second case `wRivalCount` becomes 1.

## Place display

`CheckRivalCounter` (`05:4dd8`) spawns the chequered flag (type `$4a`) whenever
`wRivalCount` changes. The number is `wRivalCount` + 1: 1 at the start of the race, 2 after
losing. The counter is shared with the carts of Rickety Race and starts at 5 in every level.

<!-- category Technical articles -->
<!-- category Characters -->
