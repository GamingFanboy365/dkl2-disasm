# Super Game Boy/Technical

<!-- infobox Detection=`04:40a2` DetectSgb; Result=`hNoSGB` (`$ffa1`), 0 = Super Game Boy; Border=`04:41c7` SgbLoadBorder; Palettes=`04:4283`, 21 packets; Areas=`04:4245`, 6 packets -->

How Super Game Boy support works in the USA/Europe version. For a general description see
[Super Game Boy](Super-Game-Boy.md).

## Start

`DetectSgb` asks for two-player mode (`MLT_REQ`) and checks whether the joypad ID changes.
If it does, `hNoSGB` becomes 0, otherwise 3. It switches back to one player and sends
eight `DATA_SND` packets (`04:4001`), `ICON_EN` and `ATRC_EN`. All later senders return at
once when `hNoSGB` is not 0.

`SgbLoadBorder` freezes the picture and transfers three compressed blocks through VRAM:

| Data | Contents |
|---|---|
| `04:44e0`, `04:5235` | border tiles, 4 bits per pixel |
| `04:5d7f` | 32 x 32 tilemap and three palettes |

## Packets

A stored packet is a length byte and that many bytes. `SgbSendBytes` (`04:4118`) pads it
to 16 with zero bits.

| Routine | Sends |
|---|---|
| `SgbSetPalette` (`04:4232`) | palette packet B, a `PAL01` or `PAL23` with seven colours |
| `SgbSetAttributes` (`04:421d`) | area packet B |
| `SgbSetAttributeMap` (`04:43fd`) | six `ATTR_CHR` packets with the 20 x 18 map of the title screen (`04:4486`) |

`SetBgPalette` (`00:38d7`) inverts the Game Boy palette on a Super Game Boy, so the colour
packets are stored from dark to light.

## Palette packets

| Packet | Use |
|--:|---|
| 0 | **unused** |
| 1, 2 | title screen. Packet 1 is also used for the staff credits |
| 3 | logo screen |
| 4 | file select, Kong Kollege, Klubba's Kiosk and other screens, maps of Gloomy Gulch and the Lost World |
| 5 | palettes 2 and 3 in all levels |
| 6-18 | tileset *n* uses packet *n* + 6 |
| 12 | also the map of the Flying Krock |
| 13 | also Funky's Flights |
| 17 | also the map of Krem Cauldron |
| 19 | map of Krazy Kremland |
| 20 | main map, maps of Gangplank Galleon and K. Rool's Keep. Same colours as packet 16 |

## Colour areas

| Packet | Areas |
|--:|---|
| 0 | whole screen palette 0: menus, shops, credits |
| 1 | logo screen, 12 rows palette 1 and 6 rows palette 0 |
| 2, 3 | levels: palette 1 from row 16 down, palette 2 for the 2 x 2 cells in the bottom right corner |
| 4, 5 | the same from row 15 for boss levels |

World maps use packet 2.

## Unused content

- **Palette packet 0** (`04:42ad`): white, two blues, black, two reds and yellow-orange.
  No call of `SgbSetPalette` asks for it, and it is the only `PAL01` packet that begins
  with white.
- **`04:409b`**: a `DATA_SND` packet that would write a zero to `00:1700` in the Super
  Nintendo's memory. Nothing refers to it.
- **`00:3689`**: sends palette packet 4 and area packet 0. `SetupMenuRoom` does this
  itself.

<!-- category Technical articles -->
<!-- category Systems -->
