# Gloomy Gulch/Technical

<!-- infobox World number=4; Nodes=`02:79c3`, 8; Paths=`02:7a03`; Tiles=`1b:7000`; Tilemap=`15:7b65`; SGB palette=`$04` -->

How the world map of Gloomy Gulch is stored in the USA/Europe version. For a general
description see [Gloomy Gulch](Gloomy-Gulch.md).

## Map data

| Data | Found through | Address |
|---|---|---|
| tiles | `WorldMapGraphics` + 24 (`02:77c5`) | `1b:7000`, 227 tiles |
| tilemap | the same entry | `15:7b65`, 20 x 16 tiles |
| nodes | `WorldMapLayouts` + 16 (`02:77ed`) | `02:79c3`, 8 entries of 8 bytes |
| paths | the same entry | `02:7a03`, own list, 14 entries of 6 bytes |
| SGB palette | `WorldPalettes` (`02:71de`) | `$04` |

## Nodes

X and Y are the node position in pixels. The four direction columns show the node that the
path leads to. "Walks on" is the button that `LevelExitDirections` (`02:7eeb`) presses for
the player after the level is cleared.

| Node | Type | Place | X, Y | Left | Right | Up | Down | Scroll | Walks on |
|--:|---|---|---|--:|--:|--:|--:|--:|---|
| 0 | `$0c` | Ghostly Grove | 15, 100 | - | 1 | - | - | `$00` | right |
| 1 | `$17` | Krazy Koaster | 65, 100 | 0 | 2 | - | - | `$00` | right |
| 2 | `$0d` | Gusty Glade | 100, 130 | 1 | 3 | - | - | `$00` | - |
| 3 | `$81` | Kong Kollege | 140, 100 | - | - | 4 | 2 | `$00` | - |
| 4 | `$23` | Parrot Chute Panic | 135, 65 | 6 | - | 5 | 3 | `$00` | - |
| 5 | `$80` | Funky's Flights | 135, 30 | - | - | - | 4 | `$00` | - |
| 6 | `$0e` | Web Woods | 70, 55 | 7 | 4 | - | - | `$00` | left |
| 7 | `$6a` | Kreepy Krow | 25, 40 | - | 6 | - | - | `$00` | up |

## Levels

| Level | Id | Header | Map | Rooms | Song |
|---|---|---|---|---|---|
| [Ghostly Grove](Ghostly-Grove--Technical.md) | `$0c` | `10:415d` | `19:4000` | `14` | `$0b` |
| [Krazy Koaster](Krazy-Koaster--Technical.md) | `$17` | `10:4239` | `19:4ec7` | `26` | `$18` |
| [Gusty Glade](Gusty-Glade--Technical.md) | `$0d` | `10:4171` | `19:452a` | `15`, `16` | `$0b` |
| [Parrot Chute Panic](Parrot-Chute-Panic--Technical.md) | `$23` | `10:4329` | `19:53d7` | `3a`, `3b` | `$0e` |
| [Web Woods](Web-Woods--Technical.md) | `$0e` | `10:4185` | `19:49ed` | `17` | `$0b` |
| [Kreepy Krow](Kreepy-Krow--Technical.md) | `$2a` | `10:43b5` | `17:63e0` | - | `$23` |

## Notes

- The last node is Kreepy Krow, type `$6a` = level `$2a` with bit 6 set. `EnterMapLevel`
  (`02:7199`) copies that bit to `hBossLevel`. Beating it sets bit 0 of the flag byte of
  world 4, which opens the way from Gloomy Gulch to K. Rool's Keep on the main map.
- Path 3 goes from Kong Kollege to Parrot Chute Panic, path 11 back to Gusty Glade.
  Klubba's Kiosk is not on this map. It is a node of the main map, to the left of Gloomy
  Gulch.

<!-- category Technical articles -->
<!-- category Worlds -->
