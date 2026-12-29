# Wrinkly Kong/Technical

<!-- infobox Object type=`$2d`; Init=`03:4ce8`; Update=`03:4cf0`; Contact class=0; Sprite set=`$68`, 9 frames; Screen=`02:6308`; Music=`$0c` -->

How Wrinkly and her screen work in the USA/Europe version. For a general description see
[Wrinkly Kong](Wrinkly-Kong.md).

## Object

`RunKongKollege` (`02:630d`) spawns her at X = `$28`, Y = `$68`. The update routine is a
single `ret`. `WrinklyAnim` (`03:4cf1`) shows frames 0 to 3 twice and then frames 4 to 8,
each for 12 steps, and starts again. All nine frames are used.

## Shop data

The header is `KollegeShop`, handled by the routines shared with Funky and Klubba.

| Data | First text |
|---|---|
| greetings | `02:6bae` |
| farewells | `02:6c59` |
| refusals | `02:6ccc` |
| options | `02:6b6a` save, `02:6b80` leave, `02:6b90` save for free |

All three lists have four different messages. Two of the farewells have no `$ff` at the end.
They still stop in the right place, because `PrintString` treats any byte below `$20` as an
end mark.

## Saving

Bit 3 of the world flags decides about the price. While it is clear the first save is free.
After a save the routine sets the bit first and then calls `SaveAndShowFile`, so the slot
already contains the used free save.

The price is 2 in BCD, taken from `hBananaCoins`. Without a purchase the screen returns
before the save code.

Another automatic save happens when an ending starts (`02:5ec1`). It does not involve
Wrinkly.

## Placement

Map nodes of type `$81`, one in each of worlds 1 to 7.

## Unused content

- **Second entry point** `ShowKongKollegeRepeat` (`02:630b`): it starts the shop with A = 1,
  which skips the greeting and restores a cursor position from the stack. Nothing calls it.
  It was probably meant for returning to the shop from another screen.

<!-- category Technical articles -->
<!-- category Characters -->
