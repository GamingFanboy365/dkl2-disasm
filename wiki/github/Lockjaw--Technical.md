# Lockjaw/Technical

<!-- infobox Object type=`$32`; Init=`03:6cf8`; Update=`03:6d2b`; Contact class=2; Sprite sets=`$2f`, 11 frames, `$30`, 5 frames; Spawn records=`10:5dc8`, 4 -->

How the Lockjaw works in the USA/Europe version. For a general description see
[Lockjaw](Lockjaw.md).

## Setup

`InitLockjaw` calls `InitWalker` (`03:7513`), saves the Y position in bytes 5 and 6 of the
extra data, and clears bits 0 and 1 of slot byte `$16`: no terrain collision, no gravity.
The swimming speed is 10.

## Update

State 0 is swimming. `CheckTurnAround` keeps it within its range. The routine compares Y
with the saved value and moves back with speed 4 or -4 if they differ. Only at the exact
saved height does it look for the player. Both distances count: less than 60 pixels
horizontally, less than 50 vertically.

When the player is in range it:

- turns towards the player,
- stores both distances (halved, sign reversed) in extra bytes 2 and 3,
- starts `LockjawBiteAnim` (`03:6e01`).

| State | Frames | Behaviour |
|--:|--:|---|
| 5 | 54 | stands, set `$30`, frames 0-2 three times |
| 6 | 42 | the stored values are used as target speeds |
| 5 | 36 | stands, then swimming frames |

After that the script jumps back to `LockjawAnim` (`03:6dda`) and state 0. The charge is
aimed only once, at the start of the 54 frames.

`LockjawDefeatAnim` (`03:6dea`) uses frames 6 and 7 of set `$2f`, the turn frames 8-10.

## Placement

| Range | Left | Right |
|---|--:|--:|
| one cell to each side | 8 | 0 |
| two cells to each side | 12 | 12 |

32 in four levels, all with movement 1. The record for one cell facing right (`10:5de0`) is
not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
