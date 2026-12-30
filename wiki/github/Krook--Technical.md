# Krook/Technical

<!-- infobox Object types=`$25` walking, `$29` standing, `$23` hook; Init=`03:4e21`, `03:4deb`, `03:52eb`; Update=`03:4e2e`, `03:4dfd`, `03:5318`; Contact class=2, hook 5; Sprite sets=`$06`, 12 frames, `$07`, 11 frames, `$65`, 5 frames; Spawn records=`10:5c18`, 5 -->

How the Krook works in the USA/Europe version. For a general description see
[Krook](Krook.md).

## Two types

**Standing**, type `$29`: the only parameter is the facing. `KrookThrowLoopAnim` (`03:4e08`)
repeats every 174 frames.

**Walking**, type `$25`: a walker with speed 8. It throws when the player is within 100
pixels horizontally and less than 20 vertically. It then turns to the player, enters state 5
and runs `KrookThrowAnim` (`03:4f0c`), 155 frames long, before it walks on.

Both have class 2 and share `KrookDefeatAnim` (`03:4f00`), frame 11 of set `$06`.

## The throw

`ThrowKrookHook` (`03:4e7d`) waits for frame 6 of the throwing script, changes it to 7 so
that it acts once, and spawns type `$23` 7 pixels in front and 12 above. The hook gets the
facing of the Krook, its slot number and speed 45.

## The hook

| Phase | Behaviour |
|---|---|
| out | speed 45 for 20 frames |
| back | the target speed changes by 1 per frame, down to -45 |
| end | removed when it passes the X position where it started |

In a simulation of these rules it reached 115 pixels and was gone after 129 frames, before
the next throw.

- **Hit.** Any contact sets bit 0 of its state and class 0, and `KrookHookFallAnim`
  (`03:53a9`) lets it drop. Thrown objects have the same effect.
- **Krook gone.** Once the 20 frames are over, the hook is removed as soon as the slot of
  its Krook is empty or marked as defeated.

Both hook scripts end their loop with frame 5, but set `$65` only has frames 0-4.
`GetSpriteTileSet` (`00:21c5`) limits the number to the last frame, so frame 4 is shown
twice as long.

## Placement

| Type | Setting | Placed |
|--:|---|--:|
| `$29` | facing left | 6 |
| `$29` | facing right | 6 |
| `$25` | movement 1, one cell to each side | 3 |
| `$25` | movement 3, turns where the flat floor ends | 1 |

Record `10:5c28` (walking, two cells to each side) is not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
