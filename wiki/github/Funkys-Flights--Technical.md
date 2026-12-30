# Funky's Flights/Technical

<!-- infobox Routine=`02:643b` ShowFunkysFlights; Shop header=`02:6936`; Map node type=`$80`; Song=`$0d`; Object type=`$2c` -->

How Funky's Flights works in the USA/Europe version. For a general description see
[Funky's Flights](Funkys-Flights.md).

## Routine

`ShowFunkysFlights` runs when the player selects a node of type `$80`. It returns 1 when
the plane was hired. The game then sets `hWorld` to 0 and shows the map through
`ShowWorldMapPlane` (`02:6ff1`).

| Item | Value |
|---|---|
| Price | 2 Banana Coins (BCD) |
| Free flights | bit 2 of the world's flag byte, set after the first payment |
| Super Game Boy | palette packet `$0d`, colour areas 0 |
| Options | hire the plane, leave the airport |

Worlds 1-5 and 7 have a node of this type. World 6 and the main map have none.

## Shop engine

All three shops use `UpdateShop` (`02:6796`) and a header with the same layout.

| Offset | Contents |
|--:|---|
| 0, 2, 4 | pointers to the greeting, farewell and refusal lists, four messages each |
| 6 | number of options |
| 7 | pointers to the options, then to the free variant of option 1 |

The low two bits of `wFrameCounter` choose the message. It stays for `$b4` ticks, one
every second frame, or until A or B is pressed. `SelectShopOption` (`02:67e7`) handles the
choice. If there are too few coins, `ShopTooExpensive` (`02:684f`) shows a refusal and
plays effect `$04`.

## Flying mode

`wShopState` = 1 marks the flight on the map. It runs the movement code an extra time per
frame, swaps the tiles of the Kongs for the plane and selects song `$0d`. The test for
open paths is not changed. See [World Map/Technical](World-Map--Technical.md).

## Unused content

- One of Funky's four greetings is a repeat, so there are only three different ones.
- `SelectShopOption` supports a third kind of option, a price followed by a pointer to a
  message. It would sell a piece of text. No shop has such an option.

<!-- category Technical articles -->
<!-- category Systems -->
