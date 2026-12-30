# Funky Kong/Technical

<!-- infobox Object type=`$2c`; Init=`03:4d10`; Update=`03:4d18`; Contact class=0; Sprite set=`$69`, 7 frames; Screen=`02:643b`; Music=`$0d` -->

How Funky and his screen work in the USA/Europe version. For a general description see
[Funky Kong](Funky-Kong.md).

## Object

`ShowFunkysFlights` (`02:643b`) spawns him at X = `$50`, Y = `$32`. The update routine is a
single `ret`. `FunkyShopAnim` (`03:4d19`) shows frames 0 to 6 in a loop, 9 steps each. All
frames are used. The first figure of the cast screen (object `$3d`) also starts with set
`$69`.

## Shop data

The header is `FunkyShop` (`02:6936`). The shop routine shared with Wrinkly and Klubba is
`UpdateShop` (`02:6796`).

| Data | Address |
|---|---|
| greetings | `02:697f` |
| farewells | `02:6a14` |
| refusals | `02:6a8f` |
| options | `02:6943`, `02:6959` if free, `02:696f` leave |

Each list has four pointers, chosen by the low two bits of the frame counter. The fourth
greeting points to the same text as the first.

## Payment and flight

- Bit 2 of the world flags (`sWorldFlags`) makes the flight free and selects the free option
  text. The bit is set when a flight is taken.
- Otherwise 2 is subtracted from `hBananaCoins` in BCD. Too few coins lead to
  `ShopTooExpensive` (`02:684f`), which plays a sound and shows a refusal.
- To fly, the routine sets `hMapNode` to `hWorld` - 1 and `hWorld` to 0 and returns 1. The
  Kongs therefore appear on the main map at the entrance of the world they left. There is no
  choice of destination in the shop.

Leaving, also possible with Left or Right, returns 0 and changes nothing.

## Placement

Map nodes of type `$80` in worlds 1 to 5 and 7. World 6 (Lost World) has none.

## Unused content

- **Third kind of option:** the shop code can sell a message for its own price (`02:67fe`).
  No shop has such an option.

<!-- category Technical articles -->
<!-- category Characters -->
