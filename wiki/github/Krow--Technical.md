# Krow/Technical

<!-- infobox Object type=`$44`; Init=`05:6a4f`; Update=`05:6a6f`; Contact class=5, 0 after a hit; Sprite set=`$13`, 6 frames; Spawn record=`10:6500`; Hits=4 -->

How both fights with Krow work in the USA/Europe version. For a general description see
[Krow](Krow.md).

## One object, two bosses

The object has no parameters. `InitKrow` and `UpdateKrow` test `hWorld`: in world 1 they run
`KrowScript` (`05:6c8b`), in any other world `KreepyKrowScript` (`05:6f22`). Sprites and
animations are shared.

A hit counts only in the swoop states and only if bits 0 and 3 of slot byte `$17` are set,
which needs a thrown or held object. Waiting times below are in timer units of two frames.

## Krow's Nest

| State | Routine | Action |
|--:|---|---|
| 0 | `05:6a9b` | wait |
| 1 | `05:6ab7` | fly to the top, spawn object `$4e` (parameter 0) |
| 2 | `05:6b21` | carry the egg across |
| 3 | `05:6b54` | swoop: 30 units of hovering, then the path. A hit leads to state 6 |
| 4 | `05:6bbc` | go on if an egg is left, else jump back |
| 5 | `05:6bd4` | cross at the top, object `$4f` above the player every 30 units |
| 6 | `05:6aeb` | return after a hit |
| 7 | `05:6c1f` | object `$4e` (parameter 1) above the player |
| 8 | `05:6c4c` | defeated |
| 9 | `05:6b4d` | last swoop: a hit leads to a wait of 60 units, then state 8 |

A missed swoop jumps back to state 4, so Krow swoops again for as long as an object other
than himself exists.

## Kreepy Krow

| State | Routine | Action |
|--:|---|---|
| 0, 10 | `05:6a9b` | wait. State 10 also breaks eggs of type `$50` that are left over |
| 1 | `05:6d7a` | swoop over the lower deck and back |
| 2 | `05:6dcd` | the same path shape over the upper deck |
| 3 | `05:6e43` | climb: spawns two hooks, drops object `$4f` every 44 units |
| 4 | `05:6dee` | four objects `$5a` from alternating sides |
| 5 | `05:6d5e` | object `$4e` at X 56 |
| 6 | `05:6d20` | move back after a hit |
| 7 | `05:6ee2` | wait until the player stands, then defeated |

| Round | Units between Mini-Neckies | Egg parameter | Wait before the swoop |
|--:|--:|--:|--:|
| 1 | 60 | 1 | 35 |
| 2 | 50 | 1 | 35 |
| 3 | 40 | 2 | 35 |
| 4 | 30 | 2 | 25 |

A missed swoop repeats the whole round. The hooks appear at (112, 576) and (144, 531). State
3 ends when the player stands in the top 256 pixels of the map, or falls after the launch
with the camera in its top 64 pixels.

## Eggs

| Type | Parameter | Behaviour |
|---|--:|---|
| `$4e` | 0 | class 5 beside Krow. Released when he enters state 0, then class 3 and bouncing |
| `$4e` | 1 | falls with class 5, does not bounce |
| `$4e` | 2 | class 3, bounces to the right |
| `$4f` | - | class 5, ignores the floor. Breaks when the player enters a barrel (state `$17`) |
| `$50` | - | what a `$4e` becomes on the floor: class 9, can be carried |

A stomp ends the bouncing at once. `InitKrowEgg` is at `03:43c5`, `InitEggToThrow` at
`03:4546`.

## Flight

Every path speed is twice the distance to the next point in tiles. Both bosses sweep over 13
tiles, so their target speed is 26 in every round. State 2 of Kreepy Krow is not faster than
state 1.

## Unused

States 8 and 9 in the table of Kreepy Krow (`05:6d0a`) are null pointers that no script pair
uses.

<!-- category Technical articles -->
<!-- category Bosses -->
