# Krazy Kremland/Technical

<!-- infobox World number=3; Nodes=`02:7973`, 10; Paths=`02:7925`; Tiles=`15:6e37`; Tilemap=`04:6496`; SGB palette=`$13` -->

How the world map of Krazy Kremland is stored in the USA/Europe version. For a general
description see [Krazy Kremland](Krazy-Kremland.md).

## Map data

| Data | Found through | Address |
|---|---|---|
| tiles | `WorldMapGraphics` + 18 (`02:77bf`) | `15:6e37`, 253 tiles |
| tilemap | the same entry | `04:6496`, 20 x 27 tiles |
| nodes | `WorldMapLayouts` + 12 (`02:77e9`) | `02:7973`, 10 of 8 bytes |
| paths | the same entry | `02:7925`, shared straight list |
| SGB palette | `WorldPalettes` (`02:71de`) | `$13` |

## Nodes

X and Y are the node position in pixels. The four direction columns show the node that the
path leads to. "Walks on" is the button that `LevelExitDirections` (`02:7eeb`) presses for
the player after the level is cleared.

| Node | Type | Place | X, Y | Left | Right | Up | Down | Scroll | Walks on |
|--:|---|---|---|--:|--:|--:|--:|--:|---|
| 0 | `$21` | Hornet Hole | 90, 140 | - | 1 | - | - | `$10` | - |
| 1 | `$81` | Kong Kollege | 135, 140 | 0 | - | 2 | - | `$10` | - |
| 2 | `$15` | Target Terror | 135, 100 | 3 | - | - | 1 | `$00` | left |
| 3 | `$0f` | Bramble Blast | 65, 85 | - | 2 | 4 | - | `$00` | up |
| 4 | `$16` | Rickety Race | 85, 60 | 5 | - | - | 3 | `$00` | left |
| 5 | `$10` | Bramble Scramble | 37, 27 | - | 4 | - | 6 | `$00` | - |
| 6 | `$80` | Funky's Flights | 37, 140 | - | - | 5 | 7 | `$10` | - |
| 7 | `$1d` | Mudhole Marsh | 37, 199 | - | 8 | 6 | - | `$10` | right |
| 8 | `$22` | Rambi Rumble | 87, 177 | 7 | 9 | - | - | `$10` | right |
| 9 | `$69` | King Zing Sting | 122, 195 | 8 | - | - | - | `$10` | right |

The path list is shared with other worlds. It holds straight paths only: path *n* leads to
node *n*.

## Levels

| Level | Id | Header | Map | Rooms | Song |
|---|---|---|---|---|---|
| [Hornet Hole](Hornet-Hole--Technical.md) | `$21` | `10:4301` | `18:4adb` | `37` | `$0e` |
| [Target Terror](Target-Terror--Technical.md) | `$15` | `10:4211` | `16:4001` | `23`, `25` | `$18` |
| [Bramble Blast](Bramble-Blast--Technical.md) | `$0f` | `10:4199` | `18:6d33` | `19`, `1a` | `$16` |
| [Rickety Race](Rickety-Race--Technical.md) | `$16` | `10:4225` | `16:4484` | - | `$18` |
| [Bramble Scramble](Bramble-Scramble--Technical.md) | `$10` | `10:41ad` | `18:745e` | `1b` | `$16` |
| [Mudhole Marsh](Mudhole-Marsh--Technical.md) | `$1d` | `10:42b1` | `18:5c68` | `30`, `31` | `$0b` |
| [Rambi Rumble](Rambi-Rumble--Technical.md) | `$22` | `10:4315` | `18:50ad` | `38`, `39` | `$0e` |
| [King Zing Sting](King-Zing-Sting--Technical.md) | `$29` | `10:43a1` | `17:5f80` | - | `$23` |

## Notes

- The map is 27 tiles (216 pixels) high. The scroll byte is `$10` for the nodes in the
  lower part and 0 for the upper four.
- The last node is King Zing Sting, type `$69` = level `$29` with bit 6 set. Beating it
  sets bit 0 of the flag byte of world 3, which opens the way to node 3 (Gloomy Gulch)
  on the main map.
- The entrance on the main map is node 2 at (65, 178), type `$85`.

<!-- category Technical articles -->
<!-- category Worlds -->
