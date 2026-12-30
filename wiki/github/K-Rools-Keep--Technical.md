# K. Rool's Keep/Technical

<!-- infobox World number=5; Nodes=`02:7a57`, 9; Paths=`02:7925`; Tiles=`1c:6458`; Tilemap=`1f:6121`; SGB palette=`$14` -->

How the world map of K. Rool's Keep is stored in the USA/Europe version. For a general
description see [K. Rool's Keep](K-Rools-Keep.md).

## Map data

| Data | Found through | Address |
|---|---|---|
| tiles | `WorldMapGraphics` + 30 (`02:77cb`) | `1c:6458`, 236 tiles |
| tilemap | the same entry | `1f:6121`, 20 x 32 tiles |
| nodes | `WorldMapLayouts` + 20 (`02:77f1`) | `02:7a57`, 9 entries of 8 bytes |
| paths | the same entry | `02:7925`, shared straight list |
| SGB palette | `WorldPalettes` (`02:71de`) | `$14` |

## Nodes

X and Y are the node position in pixels. The four direction columns show the node that the
path leads to. "Walks on" is the button that `LevelExitDirections` (`02:7eeb`) presses for
the player after the level is cleared.

| Node | Type | Place | X, Y | Left | Right | Up | Down | Scroll | Walks on |
|--:|---|---|---|--:|--:|--:|--:|--:|---|
| 0 | `$06` | Arctic Abyss | 100, 240 | 2 | - | 1 | - | `$20` | - |
| 1 | `$0b` | Windy Well | 100, 205 | - | - | 3 | 0 | `$20` | up |
| 2 | `$81` | Kong Kollege | 60, 220 | - | 0 | - | - | `$20` | - |
| 3 | `$1e` | Dungeon Danger | 100, 165 | - | - | 4 | 1 | `$10` | up |
| 4 | `$07` | Clapper's Cavern | 95, 125 | - | - | 5 | 3 | `$10` | up |
| 5 | `$1f` | Chain Link Chamber | 95, 85 | - | 6 | 7 | 4 | `$00` | - |
| 6 | `$80` | Funky's Flights | 140, 95 | 5 | - | - | - | `$00` | - |
| 7 | `$20` | Toxic Tower | 95, 55 | - | - | 8 | 5 | `$00` | up |
| 8 | `$6b` | Stronghold Showdown | 95, 25 | - | - | - | 7 | `$00` | up |

## Levels

| Level | Id | Header | Map | Rooms | Song |
|---|---|---|---|---|---|
| [Arctic Abyss](Arctic-Abyss--Technical.md) | `$06` | `10:40e5` | `19:59d4` | `0a`, `0b` | `$1e` |
| [Windy Well](Windy-Well--Technical.md) | `$0b` | `10:4149` | `1a:5fd4` | `12` | `$10` |
| [Dungeon Danger](Dungeon-Danger--Technical.md) | `$1e` | `10:42c5` | `19:65f2` | `32`, `33` | `$1b` |
| [Clapper's Cavern](Clappers-Cavern--Technical.md) | `$07` | `10:40f9` | `19:60a7` | `0c` | `$1e` |
| [Chain Link Chamber](Chain-Link-Chamber--Technical.md) | `$1f` | `10:42d9` | `19:6c68` | `34`, `35` | `$1b` |
| [Toxic Tower](Toxic-Tower--Technical.md) | `$20` | `10:42ed` | `19:734d` | `36` | `$1b` |
| [Stronghold Showdown](Stronghold-Showdown--Technical.md) | `$2b` | `10:43c9` | `19:7ba8` | - | `$23` |

## Notes

- This is the only one of the four last worlds with a map of 32 rows. The screen scrolls
  with the node: the scroll byte is `$20` for the first three nodes, `$10` for the next
  two, 0 above.
- The last node is Stronghold Showdown, type `$6b` = level `$2b`. When it is over, bit 0
  of the flag byte of world 5 is set. On the main map this opens the path up from K.
  Rool's Keep to The Flying Krock (type `$89`).

<!-- category Technical articles -->
<!-- category Worlds -->
