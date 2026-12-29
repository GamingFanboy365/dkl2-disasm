# Shuri/Technical

<!-- infobox Object type=`$33`; Init=`03:6c7b`; Update=`03:6c88`; Contact class=2; Sprite set=`$31`, 5 frames; Spawn record=`10:5de8`, 1 -->

How the Shuri works in the USA/Europe version. For a general description see
[Shuri](Shuri.md).

## Setup

`InitShuri` sets contact class 2 and `ShuriAnim` (`03:6cd4`), which loops frames 0-3 for 3
frames each. The type has no parameters, no gravity and no terrain collision.

## Launch

In state 0 `UpdateShuri` reads both distances from `hObjectDistances`, which are halved:

| Test | Limit in pixels |
|---|--:|
| vertical, Shuri above the player | 40 |
| vertical, Shuri level with or below the player | 60 |
| horizontal, both sides | 60 |

If the player is inside, the routine reverses the sign of both values and writes them to the
target speeds in slot bytes `$12` and `$13`. A distance of 60 pixels gives a speed of 30, or
almost 2 pixels per frame. The direction is that of the player at this moment. The real
speed follows the target with the usual smoothing, so the first part of the path can be
slightly bent.

`ShuriLaunchAnim` (`03:6ce2`) sets state 1, after which `UpdateShuri` only checks for a
defeat. The object flies on until it is removed.

`ShuriDefeatAnim` (`03:6ced`) uses frame 4.

## Placement

22 in total: 19 in three levels and three in room `0a` (Arctic Abyss). The unused room `0e`
has one more.

<!-- category Technical articles -->
<!-- category Enemies -->
