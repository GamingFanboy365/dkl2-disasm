# The Flying Krock/Technical

<!-- infobox World number=7; Nodes=`02:7adf`, 4; Paths=`02:7aff`; Tiles=`1f:6a6f`; Tilemap=`1f:74b9`; SGB palette=`$0c` -->

How the world map of The Flying Krock is stored in the USA/Europe version. For a general
description see [The Flying Krock](The-Flying-Krock.md).

## Map data

| Data | Found through | Address |
|---|---|---|
| tiles | `WorldMapGraphics` + 42 (`02:77d7`) | `1f:6a6f`, 240 tiles |
| tilemap | the same entry | `1f:74b9`, 20 x 16 tiles |
| nodes | `WorldMapLayouts` + 28 (`02:77f9`) | `02:7adf`, 4 entries of 8 bytes |
| paths | the same entry | `02:7aff`, own list, 5 entries of 6 bytes |
| SGB palette | `WorldPalettes` (`02:71de`) | `$0c` |

## Nodes

X and Y are the node position in pixels. The four direction columns show the node that the
path leads to. "Walks on" is the button that `LevelExitDirections` (`02:7eeb`) presses for
the player after the level is cleared.

| Node | Type | Place | X, Y | Left | Right | Up | Down | Scroll | Walks on |
|--:|---|---|---|--:|--:|--:|--:|--:|---|
| 0 | `$11` | Screech's Sprint | 110, 130 | 2 | 1 | 3 | - | `$00` | up |
| 1 | `$81` | Kong Kollege | 140, 130 | 0 | - | - | - | `$00` | - |
| 2 | `$80` | Funky's Flights | 55, 105 | - | 0 | - | - | `$00` | - |
| 3 | `$6d` | K. Rool Duel | 124, 80 | - | - | - | 0 | `$00` | - |

## Levels

| Level | Id | Header | Map | Rooms | Song |
|---|---|---|---|---|---|
| [Screech's Sprint](Screechs-Sprint--Technical.md) | `$11` | `10:41c1` | `1a:5203` | `1c` | `$16` |
| [K. Rool Duel](K-Rool-Duel--Technical.md) | `$2d` | `10:43f1` | `17:5f56` | - | `$23` |

## Notes

- Only two levels. The last node is K. Rool Duel, type `$6d` = level `$2d`.
- The entrance (type `$89`) is node 6 of the main map, above K. Rool's Keep. `IsPathOpen`
  (`02:75a6`) opens the path once bit 0 of the flag byte of world 5 is set.
- `SaveLevelCleared` requests the ending for level `$2d` (`05:4186`).

<!-- category Technical articles -->
<!-- category Worlds -->
