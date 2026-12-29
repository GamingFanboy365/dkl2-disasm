# Hot-Air Balloon/Technical

<!-- infobox Object type=`$10`; Init=`03:5a4d`; Update=`03:5a5a`; Contact class=8 (platform); Sprite set=`$46`, 1 frame; Spawn record=`10:5f00` -->

How the Hot-Air Balloon works in the USA/Europe version. For a general description see
[Hot-Air Balloon](Hot-Air-Balloon.md).

It has no parameters. 30 are placed: 20 in Redhot Ride, 8 in Fiery Furnace and two in room
`2a`.

## Vertical movement

The balloon has neither gravity nor terrain collision, so it sinks through the floor and the
lava surface. Its target Y speed is 0 until the player stands on it in a state that
`UpdateHotAirBalloon` accepts, then 3 (3/16 pixel per frame). Nothing sets it back to 0. In
an emulator test a balloon went on sinking at this speed after the rider was gone.

| Player state | Reaction |
|---|---|
| `$00`-`$04`, `$19`-`$1f` | sink and steer by position |
| `$12`, `$13` (crouching) | sink and steer always |
| others | nothing changes |

## Steering

The target X speed is cleared in every frame. For the states of the first row the handler
looks at the distance between player and balloon:

- If the player looks towards the middle, or is less than 5 (halved) pixels from it, bit 1
  of `wPlayerFlags2` is cleared and the player walks normally.
- Otherwise the bit is set, which blocks the player like a wall. The player's X target
  becomes 12 or -12 while Right or Left is held, else 0. The balloon takes over the player's
  X speed as speed and target.

The sub-pixel part of the balloon is also derived from the player's, which keeps both in
step.

## Removal

Like most objects a balloon is removed when it is far enough from the camera. Its map marker
becomes active again, and the next spawn uses the original position.

<!-- category Technical articles -->
<!-- category Items and objects -->
