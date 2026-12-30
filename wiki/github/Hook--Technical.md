# Hook/Technical

<!-- infobox Object type=`$0f`; Init=`03:5b01`; Update=`03:5b1a`; Contact class=b; Sprite set=`$44`, 1 frame; Spawn records=`10:5ee0`, `10:5ee8` -->

How hooks work in the USA/Europe version. For a general description see [Hook](Hook.md).

The parameter is 0 for a visible hook and `$80` for an invisible one. `InitHook` sets bit 5
of slot byte `$17` for any value other than 0.

## Grabbing

`PlayerGrabHook` (`05:5050`) runs for contact class b. It does nothing if `wPlayerCharacter`
is 2 or more, or if the player state is `$19` or higher, which includes everything done
while carrying. Otherwise it stops the player, turns gravity off with the target speed -70,
copies the position of the hook, sets the player state to `$20` and the hook state to 1, and
changes the hook to class 0.

## Letting go

The hook does the work, because the player's handler for state `$20` is empty. `UpdateHook`
waits until frame 4 of set `$45` (Dixie) or `$4c` (Diddy) is shown and then tests the
buttons:

| Buttons | Player state | Y speed |
|---|--:|--:|
| A | `$05` jump | -81 |
| A and Down | `$06` fall | 81 |

The slot timer is kept at 10 while the player hangs there. After the release it runs out in
about 20 frames, and the hook gets class b back. The same happens if the player leaves state
`$20` for another reason.

The invisible bit is cleared by a grab and not set again, so the hook stays visible until it
is removed and spawned anew.

## Placement

| Record | Kind | Placed |
|---|---|--:|
| `10:5ee0` | visible | 99 |
| `10:5ee8` | invisible | 19 |

No bonus room has one. Two more are created by code: `KreepyKrowClimb` (`05:6e43`) spawns
visible hooks at (112, 576) and (144, 531).

<!-- category Technical articles -->
<!-- category Items and objects -->
