# Lost World/Technical

<!-- infobox World number=6; Nodes=`02:7a9f`, 8; Paths=`02:7925`; Tiles=`1c:481a`; Tilemap=`1c:4fd5`; SGB palette=`$04` -->

How the world map of Lost World is stored in the USA/Europe version. For a general
description see [Lost World](Lost-World.md).

## Map data

| Data | Found through | Address |
|---|---|---|
| tiles | `WorldMapGraphics` + 36 (`02:77d1`) | `1c:481a`, 176 tiles |
| tilemap | the same entry | `1c:4fd5`, 20 x 16 tiles |
| nodes | `WorldMapLayouts` + 24 (`02:77f5`) | `02:7a9f`, 8 entries of 8 bytes |
| paths | the same entry | `02:7925`, shared straight list |
| SGB palette | `WorldPalettes` (`02:71de`) | `$04` |

## Nodes

X and Y are the node position in pixels. The four direction columns show the node that the
path leads to. "Walks on" is the button that `LevelExitDirections` (`02:7eeb`) presses for
the player after the level is cleared.

| Node | Type | Place | X, Y | Left | Right | Up | Down | Scroll | Walks on |
|--:|---|---|---|--:|--:|--:|--:|--:|---|
| 0 | `$82` | Klubba's Kiosk | 15, 130 | - | - | 1 | - | `$00` | - |
| 1 | `$12` | Jungle Jinx | 15, 70 | - | 2 | - | 0 | `$00` | - |
| 2 | `$81` | Kong Kollege | 45, 35 | 1 | 3 | - | - | `$00` | - |
| 3 | `$08` | Black Ice Battle | 85, 35 | 2 | 4 | - | - | `$00` | right |
| 4 | `$1a` | Fiery Furnace | 135, 35 | 3 | - | - | 5 | `$00` | right |
| 5 | `$13` | Klobber Karnage | 110, 80 | - | - | 4 | 6 | `$00` | down |
| 6 | `$14` | Animal Antics | 110, 130 | 7 | - | 5 | - | `$00` | left |
| 7 | `$6c` | Krocodile Kore | 65, 100 | - | 6 | - | - | `$00` | - |

## Levels

| Level | Id | Header | Map | Rooms | Song |
|---|---|---|---|---|---|
| [Jungle Jinx](Jungle-Jinx--Technical.md) | `$12` | `10:41d5` | `1a:449f` | `1e` | `$16` |
| [Black Ice Battle](Black-Ice-Battle--Technical.md) | `$08` | `10:410d` | `1a:590d` | `0d` | `$1e` |
| [Fiery Furnace](Fiery-Furnace--Technical.md) | `$1a` | `10:4275` | `1a:4001` | `2b` | `$10` |
| [Klobber Karnage](Klobber-Karnage--Technical.md) | `$13` | `10:41e9` | `1a:4915` | `1f` | `$16` |
| [Animal Antics](Animal-Antics--Technical.md) | `$14` | `10:41fd` | `1a:4db9` | `20` | `$16` |
| [Krocodile Kore](Krocodile-Kore--Technical.md) | `$2c` | `10:43dd` | `1a:5fa9` | - | `$23` |

## Notes

- **No entrance.** The entrance types run from `$83` to `$89`, but no node of the main map
  has type `$88`. The name table entry for it (`02:7b2d`) repeats the name of the Flying
  Krock.
- **Way in.** `ShowKlubbasKiosk` (`02:6565`) returns 1 when the player goes through.
  `02:71b9` then sets `hWorld` to 6 and `hMapNode` to 0. Klubba takes 47 Kremkoins once
  and remembers it in bit 4 of the flag byte of world 0 (`02:666c`). After that the
  passage is free.
- **Way out.** Node 0 is the kiosk again. With `hWorld` not 0 it leads back to node 5 of
  the main map.
- **Kremkoins.** 46 bonus stages give one each. The last one is dropped by K. Rool in
  level `$2d` (`05:6780`). The full price therefore needs K. Rool Duel.
- **Prizes.** The bonus stages of all five levels here use the prize type `$54` (DK Coin),
  and no DK Coin of type `$0a` is placed. Krocodile Kore drops one after the fight
  (`05:681f`).

<!-- category Technical articles -->
<!-- category Worlds -->
