# Gangplank Galleon/Technical

<!-- infobox World number=1; Nodes=`02:787d`, 8; Paths=`02:7925`; Tiles=`15:5889`; Tilemap=`04:6400`; SGB palette=`$14` -->

How the world map of Gangplank Galleon is stored in the USA/Europe version. For a general
description see [Gangplank Galleon](Gangplank-Galleon.md).

## Map data

| Data | Found through | Address |
|---|---|---|
| tiles | `WorldMapGraphics` + 6 (`02:77b3`) | `15:5889`, 223 tiles |
| tilemap | the same entry | `04:6400`, 20 x 16 tiles |
| nodes | `WorldMapLayouts` + 4 (`02:77e1`) | `02:787d`, 8 of 8 bytes |
| paths | the same entry | `02:7925`, shared straight list |
| SGB palette | `WorldPalettes` (`02:71de`) | `$14` |

## Nodes

X and Y are the node position in pixels. The four direction columns show the node that the
path leads to. "Walks on" is the button that `LevelExitDirections` (`02:7eeb`) presses for
the player after the level is cleared.

| Node | Type | Place | X, Y | Left | Right | Up | Down | Scroll | Walks on |
|--:|---|---|---|--:|--:|--:|--:|--:|---|
| 0 | `$03` | Pirate Panic | 20, 70 | - | 1 | - | - | `$00` | right |
| 1 | `$00` | Mainbrace Mayhem | 65, 35 | 0 | - | - | 2 | `$00` | down |
| 2 | `$04` | Gangplank Galley | 65, 100 | 3 | - | 1 | - | `$00` | - |
| 3 | `$81` | Kong Kollege | 20, 130 | - | 4 | 2 | - | `$00` | - |
| 4 | `$24` | Lockjaw's Locker | 110, 130 | 3 | - | 5 | - | `$00` | up |
| 5 | `$01` | Topsail Trouble | 110, 80 | - | 6 | - | 4 | `$00` | - |
| 6 | `$80` | Funky's Flights | 135, 65 | 5 | - | 7 | - | `$00` | - |
| 7 | `$67` | Krow's Nest | 110, 40 | - | - | - | 6 | `$00` | down |

The path list is shared with other worlds. It holds straight paths only: path *n* leads to
node *n*.

## Levels

| Level | Id | Header | Map | Rooms | Song |
|---|---|---|---|---|---|
| [Pirate Panic](Pirate-Panic--Technical.md) | `$03` | `10:40a9` | `16:534d` | `06`, `05` (warp) | `$09` |
| [Mainbrace Mayhem](Mainbrace-Mayhem--Technical.md) | `$00` | `10:406d` | `16:48d8` | `00` (warp), `01` | `$07` |
| [Gangplank Galley](Gangplank-Galley--Technical.md) | `$04` | `10:40bd` | `16:56ec` | `07`, `05` (warp) | `$07` |
| [Lockjaw's Locker](Lockjaws-Locker--Technical.md) | `$24` | `10:433d` | `16:5aeb` | `3c` (warp) | `$07` |
| [Topsail Trouble](Topsail-Trouble--Technical.md) | `$01` | `10:4081` | `16:4d71` | `00` (warp), `02` | `$07` |
| [Krow's Nest](Krows-Nest--Technical.md) | `$27` | `10:4379` | `16:529a` | - | `$23` |

## Notes

- The last node is Krow's Nest, type `$67` = level `$27` with bit 6 set. `EnterMapLevel`
  (`02:7199`) copies that bit to `hBossLevel`. Beating it sets bit 0 of the flag byte of
  world 1, which opens the path from node 0 to node 1 (Krem Cauldron) on the main map.
- The entrance on the main map is node 0 at (145, 200), type `$83`.
- All five regular levels have a warp exit. Mainbrace Mayhem and Topsail Trouble share
  room `00`, Pirate Panic and Gangplank Galley share room `05`, and Lockjaw's Locker has
  room `3c`.

<!-- category Technical articles -->
<!-- category Worlds -->
