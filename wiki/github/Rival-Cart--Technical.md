# Rival Cart/Technical

<!-- infobox Object types=`$06` cart, `$42` rider; Init=`03:494c`, `03:4ad1`; Update=`03:49a3`, `03:4ae3`; Contact class=e (pushes); Sprite sets=`$62`, `$08`; Spawn record=`10:5b48` -->

How the carts of Rickety Race work in the USA/Europe version. For a general description see
[Rival Cart](Rival-Cart.md).

## One at a time

`InitRivalCar` counts the objects with update index `$05`. If another cart exists, the new
one is removed at once and its map marker stays active. Otherwise it spawns the rider (type
`$42`), which copies position and frame of the cart and disappears with it.

The five carts are placed at X 1102, 2734, 4334, 5614 and 6414 in level `$16`. They have no
parameters.

## Speed

While the player is in a cart, the rival gets the X speed of the player plus a fixed amount,
as speed and as target.

| Situation | Difference |
|---|--:|
| ahead of the player | -6 |
| ahead, for 80 frames after a collision | +8 |
| behind the player | -14 |

If the player is not in a cart, the speed is 25. A collision is recognised by
`wContactCooldown`. It pushes the player's cart by 10 speed units (`05:5096`).

## Defeat and counting

Only a stomp defeats the cart: the handler turns contact bit 1 into bit 3 and calls
`CheckDefeated`. `RivalCarDefeatAnim` gives it the target speed -13.

`wRivalCount` starts at 5. `RemoveObject` (`00:24d4`) lowers it whenever an object with
update index `$05` is removed while the player is not a Kong. It does not ask why, so a cart
that is removed because it is too far behind counts like a defeated one.

At 0 the coin (type `$4b`, record `10:5eb0`, at X 8046) becomes visible and changes its
update index to that of a normal coin. It stands between the No-Animal Sign and the [Level
Target](Level-Target.md).

## Place display

Type `$4a` (`03:4858`) shows a chequered flag (set `$80`) and the digit `wRivalCount` + 1.
[Screech](Screech.md) uses the same display.

## Bug

The jump state tests the wrong byte: `03:4a87` lacks an `ld l, a`, so it reads the state
instead of the terrain result. The state always ends in the next update.

<!-- category Technical articles -->
<!-- category Enemies -->
