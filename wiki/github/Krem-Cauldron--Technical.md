# Krem Cauldron/Technical

<!-- infobox World number=2; Nodes=`02:78bd`, 13; Paths=`02:7925`; Tiles=`15:6266`; Tilemap=`04:6623`; SGB palette=`$11` -->

How the world map of Krem Cauldron is stored in the USA/Europe version. For a general
description see [Krem Cauldron](Krem-Cauldron.md).

## Map data

| Data | Found through | Address |
|---|---|---|
| tiles | `WorldMapGraphics` + 12 (`02:77b9`) | `15:6266`, 248 tiles |
| tilemap | the same entry | `04:6623`, 28 x 16 tiles |
| nodes | `WorldMapLayouts` + 8 (`02:77e5`) | `02:78bd`, 13 of 8 bytes |
| paths | the same entry | `02:7925`, shared straight list |
| SGB palette | `WorldPalettes` (`02:71de`) | `$11` |

## Nodes

X and Y are the node position in pixels. The four direction columns show the node that the
path leads to. "Walks on" is the button that `LevelExitDirections` (`02:7eeb`) presses for
the player after the level is cleared.

| Node | Type | Place | X, Y | Left | Right | Up | Down | Scroll | Walks on |
|--:|---|---|---|--:|--:|--:|--:|--:|---|
| 0 | `$18` | Hothead Hop | 200, 130 | - | - | 1 | - | `$01` | up |
| 1 | `$09` | Kannon's Klaim | 200, 50 | 2 | - | - | 0 | `$01` | left |
| 2 | `$25` | Lava Lagoon | 165, 100 | 4 | 1 | 3 | - | `$01` | - |
| 3 | `$81` | Kong Kollege | 165, 60 | - | - | - | 2 | `$01` | - |
| 4 | `$19` | Redhot Ride | 135, 115 | - | 2 | 5 | - | `$01` | up |
| 5 | `$0a` | Squawks's Shaft | 140, 70 | 6 | - | - | 4 | `$01` | - |
| 6 | `$80` | Funky's Flights | 95, 70 | - | 5 | - | 7 | `$00` | - |
| 7 | `$1b` | Barrel Bayou | 98, 130 | 8 | - | 6 | - | `$00` | left |
| 8 | `$26` | Glimmer's Galleon | 60, 105 | 9 | 7 | - | - | `$00` | left |
| 9 | `$1c` | Krockhead Klamber | 25, 135 | - | 8 | 10 | - | `$00` | up |
| 10 | `$05` | Rattle Battle | 30, 90 | - | - | 11 | 9 | `$00` | up |
| 11 | `$02` | Slime Climb | 32, 55 | - | - | 12 | 10 | `$00` | up |
| 12 | `$68` | Kleaver's Kiln | 32, 30 | - | - | - | 11 | `$00` | left |

The path list is shared with other worlds. It holds straight paths only: path *n* leads to
node *n*.

## Levels

| Level | Id | Header | Map | Rooms | Song |
|---|---|---|---|---|---|
| [Hothead Hop](Hothead-Hop--Technical.md) | `$18` | `10:424d` | `16:7411` | `28`, `29` | `$10` |
| [Kannon's Klaim](Kannons-Klaim--Technical.md) | `$09` | `10:4121` | `16:6c36` | `0f` | `$10` |
| [Lava Lagoon](Lava-Lagoon--Technical.md) | `$25` | `10:4351` | `16:63f6` | `3d`, `3e` | `$07` |
| [Redhot Ride](Redhot-Ride--Technical.md) | `$19` | `10:4261` | `16:7852` | `2a` | `$10` |
| [Squawks's Shaft](Squawkss-Shaft--Technical.md) | `$0a` | `10:4135` | `16:6fa3` | `10`, `11` | `$10` |
| [Barrel Bayou](Barrel-Bayou--Technical.md) | `$1b` | `10:4289` | `17:5fc6` | `2d`, `2e` | `$0b` |
| [Glimmer's Galleon](Glimmers-Galleon--Technical.md) | `$26` | `10:4365` | `18:6156` | `3f`, `40` | `$07` |
| [Krockhead Klamber](Krockhead-Klamber--Technical.md) | `$1c` | `10:429d` | `18:57d9` | `2f` | `$0b` |
| [Rattle Battle](Rattle-Battle--Technical.md) | `$05` | `10:40d1` | `18:466c` | `08` | `$07` |
| [Slime Climb](Slime-Climb--Technical.md) | `$02` | `10:4095` | `18:4000` | `03` | `$07` |
| [Kleaver's Kiln](Kleavers-Kiln--Technical.md) | `$28` | `10:438d` | `16:52b8` | - | `$23` |

## Notes

- This is the only world map that is wider than the screen. The scroll value of a node is
  1 for the first six and 0 for the rest, which shows the right or the left part.
- With 13 nodes and 11 levels this is the largest layout. Kong Kollege is a side node
  above Lava Lagoon, off the main route.
- The last node is Kleaver's Kiln, type `$68` = level `$28` with bit 6 set. Beating it
  sets bit 0 of the flag byte of world 2, which opens the way to node 2 (Krazy Kremland)
  on the main map.
- The entrance on the main map is node 1 at (100, 245), type `$84`.

<!-- category Technical articles -->
<!-- category Worlds -->
