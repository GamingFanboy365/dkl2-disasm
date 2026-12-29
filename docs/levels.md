# Levels, rooms and maps

All level data hangs off bank `10`. Its first bytes are eight big-endian pointers
(`10:4001`), and each leads to a table. "Far pointer" means bank, address high, address low.

| Pointer | Table | Entries | Contents |
|---|---|--:|---|
| `10:4001` | `10:4011` | 46 | pointers to 20-byte level headers |
| `10:4003` | `10:4793` | 111 | far pointers to maps (banks `16`-`1A`) |
| `10:4005` | `10:48E0` | 13 | far pointers to tileset tiles (banks `12`-`14`, Huffman) |
| `10:4007` | `10:4907` | 13 | metatile and collision pointers of a tileset |
| `10:4009` | `10:4955` | 39 | far pointers to object record lists |
| `10:400B` | `10:49CA` | 13 | far pointers to object sets for levels |
| `10:400D` | `10:4405` | 65 | pointers to 12-byte room headers |
| `10:400F` | `10:49F1` | 13 | far pointers to object sets for rooms |

A *room* is a bonus game or a warp. `LoadLevel` (`00:2FED`) loads both kinds: bit 7 of
its argument selects the room tables. `tools/extractors/maps.py` implements this page
and draws every map.

## Headers

| Level | Room | Meaning |
|--:|--:|---|
| 0 | 0 | map number |
| 1 | 1 | tileset, 0-12 |
| 2 | 2 | object set, 0-12 |
| 3 | 3 | flags, below |
| 4 | 4 | song; every room uses `13`, every boss `23` |
| 5 | 5 | map row of the liquid surface, `FF` = no liquid |
| 6 | 6 | flag bit 6 clear: wind zone list, bit 7 = vertical wind, `FF` = none. Bit 6 set: list that moves the liquid, `FF` = still |
| | 7 | 0 find the token, 1 collect the stars, 2 destroy them all, 3 warp |
| | 8 | seconds, BCD |
| | 9 | stars to collect or enemies to defeat, BCD |
| 7-8 | 10-11 | start position |
| 9-10 | | position after the halfway barrel |
| 11-16 | | where the player returns from exits 0, 1 and 2 |
| 17-19 | | room behind exits 0, 1 and 2, `FF` = none. Bit 7 marks a warp, which does not count towards the bonus total |

Positions are map column, then row. Bytes 7 and up of a level header are copied to
`wStartPositions` (`00:3104`). The surface height is `row * 32 + 8` pixels (`05:4CE5`).

Flags (`wLevelHeaderFlags`, `$DF62`):

| Bit | Effect | Evidence |
|--:|---|---|
| 0 | ice physics table | `00:0926`, `00:1271` |
| 2 | animation, palette and liquid change while the `$DF6F` countdown runs (Clapper's Cavern) | `05:44A8`, `05:4DA2` |
| 3 | the Kongs start facing left; cleared after the start position is used | `05:4020`, `00:0240` |
| 5 | the camera holds its height in some player states | `05:5F41` |
| 6 | header byte 6 is a liquid motion list, not wind. Touching the liquid hurts while the countdown `$DF6F` is 0 (`05:4e7c`) | `00:3087` |
| 7 | flickering light (Glimmer's Galleon) | `05:46A2`, `05:49F1` |

Bits 1 and 4 are never set. No reader of them was found.

## Level index

Rooms are listed in exit order; `w` marks a warp. Sizes are in cells of 32 x 32 pixels.

| ID | Level | Map | Size | Tileset | Set | Flags | Rooms |
|---|---|---|---|---|--:|---|---|
| `00` | Mainbrace Mayhem | `16:48D8` | 30 x 66 | rigging | 0 | `00` | `00` w, `01` |
| `01` | Topsail Trouble | `16:4D71` | 30 x 84 | rigging | 0 | `00` | `00` w, `02` |
| `02` | Slime Climb | `18:4000` | 30 x 121 | rigging | 0 | `40` | `03` |
| `03` | Pirate Panic | `16:534D` | 189 x 14 | ship deck | 1 | `00` | `06`, `05` w |
| `04` | Gangplank Galley | `16:56EC` | 227 x 14 | ship deck | 1 | `00` | `07`, `05` w |
| `05` | Rattle Battle | `18:466C` | 228 x 14 | ship deck | 1 | `00` | `08` |
| `06` | Arctic Abyss | `19:59D4` | 71 x 40 | ice | 2 | `01` | `0A`, `0B` |
| `07` | Clapper's Cavern | `19:60A7` | 252 x 12 | ice | 2 | `45` | `0C` |
| `08` | Black Ice Battle | `1A:590D` | 17 x 159 | ice | 2 | `01` | `0D` |
| `09` | Kannon's Klaim | `16:6C36` | 15 x 109 | mine | 3 | `08` | `0F` |
| `0A` | Squawks's Shaft | `16:6FA3` | 19 x 156 | mine | 3 | `08` | `10`, `11` |
| `0B` | Windy Well | `1A:5FD4` | 11 x 162 | mine | 3 | `00` | `12` |
| `0C` | Ghostly Grove | `19:4000` | 255 x 11 | forest | 4 | `00` | `14` |
| `0D` | Gusty Glade | `19:452A` | 255 x 11 | forest | 4 | `00` | `15`, `16` |
| `0E` | Web Woods | `19:49ED` | 255 x 11 | forest | 4 | `00` | `17` |
| `0F` | Bramble Blast | `18:6D33` | 79 x 63 | bramble | 5 | `00` | `19`, `1A` |
| `10` | Bramble Scramble | `18:745E` | 70 x 64 | bramble | 5 | `00` | `1B` |
| `11` | Screech's Sprint | `1A:5203` | 91 x 56 | bramble | 5 | `00` | `1C` |
| `12` | Jungle Jinx | `1A:449F` | 255 x 13 | jungle | 6 | `00` | `1E` |
| `13` | Klobber Karnage | `1A:4915` | 255 x 13 | jungle | 6 | `00` | `1F` |
| `14` | Animal Antics | `1A:4DB9` | 233 x 13 | jungle | 6 | `00` | `20` |
| `15` | Target Terror | `16:4001` | 255 x 9 | roller coaster | 7 | `00` | `23`, `25` |
| `16` | Rickety Race | `16:4484` | 255 x 10 | roller coaster | 7 | `00` | - |
| `17` | Krazy Koaster | `19:4EC7` | 255 x 13 | roller coaster | 7 | `00` | `26` |
| `18` | Hothead Hop | `16:7411` | 251 x 10 | volcano | 8 | `20` | `28`, `29` |
| `19` | Redhot Ride | `16:7852` | 226 x 10 | volcano | 8 | `20` | `2A` |
| `1A` | Fiery Furnace | `1A:4001` | 255 x 10 | volcano | 8 | `20` | `2B` |
| `1B` | Barrel Bayou | `17:5FC6` | 245 x 9 | marsh | 9 | `20` | `2D`, `2E` |
| `1C` | Krockhead Klamber | `18:57D9` | 222 x 9 | marsh | 9 | `20` | `2F` |
| `1D` | Mudhole Marsh | `18:5C68` | 254 x 9 | marsh | 9 | `20` | `30`, `31` |
| `1E` | Dungeon Danger | `19:65F2` | 32 x 87 | dungeon | 10 | `08` | `32`, `33` |
| `1F` | Chain Link Chamber | `19:6C68` | 16 x 171 | dungeon | 10 | `00` | `34`, `35` |
| `20` | Toxic Tower | `19:734D` | 19 x 202 | dungeon | 10 | `48` | `36` |
| `21` | Hornet Hole | `18:4ADB` | 76 x 47 | beehive | 11 | `00` | `37` |
| `22` | Rambi Rumble | `18:50AD` | 70 x 61 | beehive | 11 | `00` | `38`, `39` |
| `23` | Parrot Chute Panic | `19:53D7` | 19 x 213 | beehive | 11 | `00` | `3A`, `3B` |
| `24` | Lockjaw's Locker | `16:5AEB` | 76 x 41 | ship hold | 12 | `00` | `3C` w |
| `25` | Lava Lagoon | `16:63F6` | 147 x 23 | ship hold | 12 | `40` | `3D`, `3E` |
| `26` | Glimmer's Galleon | `18:6156` | 85 x 51 | ship hold | 12 | `88` | `3F`, `40` |
| `27` | Krow's Nest | `16:529A` | 6 x 5 | rigging | 0 | `00` | - |
| `28` | Kleaver's Kiln | `16:52B8` | 27 x 9 | volcano | 8 | `20` | - |
| `29` | King Zing Sting | `17:5F80` | 12 x 10 | beehive | 11 | `00` | - |
| `2A` | Kreepy Krow | `17:63E0` | 6 x 22 | rigging | 0 | `00` | - |
| `2B` | Stronghold Showdown | `19:7BA8` | 9 x 5 | dungeon | 10 | `00` | - |
| `2C` | Krocodile Kore | `1A:5FA9` | 8 x 7 | volcano | 8 | `00` | - |
| `2D` | K. Rool Duel | `17:5F56` | 8 x 7 | dungeon | 10 | `00` | - |

The object set always has the same number as the tileset, here and in rooms.
Pirate Panic and Gangplank Galley share warp `05`.

## Rooms

| ID | Used by | Map | Size | Type | Seconds | Goal |
|---|---|---|---|---|--:|--:|
| `00` | Mainbrace Mayhem, Topsail Trouble | `17:4000` | 8 x 6 | warp | - | - |
| `01` | Mainbrace Mayhem | `17:402E` | 16 x 13 | stars | 20 | 18 |
| `02` | Topsail Trouble | `17:40B3` | 15 x 14 | enemies | 30 | 4 |
| `03` | Slime Climb | `17:4141` | 21 x 14 | token | 25 | - |
| `04` | **unused** | `17:41BE` | 9 x 7 | warp | - | - |
| `05` | Pirate Panic, Gangplank Galley | `17:41BE` | 9 x 7 | warp | - | - |
| `06` | Pirate Panic | `17:41F9` | 20 x 13 | token | 20 | - |
| `07` | Gangplank Galley | `17:4264` | 33 x 11 | enemies | 20 | 6 |
| `08` | Rattle Battle | `17:42C0` | 16 x 17 | token | 20 | - |
| `09` | **unused** | `17:41BE` | 9 x 7 | warp | - | - |
| `0A` | Arctic Abyss | `17:434A` | 11 x 16 | token | 15 | - |
| `0B` | Arctic Abyss | `17:43D6` | 17 x 13 | stars | 20 | 24 |
| `0C` | Clapper's Cavern | `17:448B` | 29 x 7 | token | 15 | - |
| `0D` | Black Ice Battle | `17:4531` | 13 x 24 | token | 15 | - |
| `0E` | **unused** | `17:41BE` | 9 x 7 | warp | - | - |
| `0F` | Kannon's Klaim | `17:460F` | 12 x 20 | token | 20 | - |
| `10` | Squawks's Shaft | `17:46A9` | 12 x 20 | enemies | 20 | 6 |
| `11` | Squawks's Shaft | `17:473F` | 9 x 21 | enemies | 20 | 5 |
| `12` | Windy Well | `17:47C5` | 20 x 8 | stars | 30 | 27 |
| `13` | **unused** | `17:41BE` | 9 x 7 | token | 20 | - |
| `14` | Ghostly Grove | `17:4FB1` | 29 x 8 | token | 10 | - |
| `15` | Gusty Glade | `17:5066` | 21 x 7 | stars | 20 | 12 |
| `16` | Gusty Glade | `17:50CB` | 24 x 7 | enemies | 20 | 5 |
| `17` | Web Woods | `17:5138` | 20 x 7 | token | 20 | - |
| `18` | **unused** | `17:41BE` | 9 x 7 | warp | - | - |
| `19` | Bramble Blast | `17:4A1E` | 17 x 20 | token | 20 | - |
| `1A` | Bramble Blast | `17:4AF3` | 21 x 15 | enemies | 30 | 6 |
| `1B` | Bramble Scramble | `17:4B8E` | 21 x 15 | stars | 25 | 31 |
| `1C` | Screech's Sprint | `17:4C47` | 26 x 15 | token | 20 | - |
| `1D` | **unused** | `17:41BE` | 9 x 7 | warp | - | - |
| `1E` | Jungle Jinx | `17:5BB0` | 25 x 6 | token | 10 | - |
| `1F` | Klobber Karnage | `17:5C08` | 20 x 9 | stars | 20 | 10 |
| `20` | Animal Antics | `17:5C72` | 22 x 8 | stars | 40 | 23 |
| `21` | **unused** | `17:41BE` | 9 x 7 | token | 20 | - |
| `22` | **unused** | `17:41BE` | 9 x 7 | warp | - | - |
| `23` | Target Terror | `17:53E6` | 54 x 12 | token | 15 | - |
| `24` | **unused** | `17:54F7` | 51 x 12 | stars | 25 | 20 |
| `25` | Target Terror | `17:55E7` | 43 x 12 | token | 15 | - |
| `26` | Krazy Koaster | `17:56B1` | 56 x 11 | stars | 20 | 12 |
| `27` | **unused** | `17:41BE` | 9 x 7 | warp | - | - |
| `28` | Hothead Hop | `17:482D` | 18 x 9 | token | 20 | - |
| `29` | Hothead Hop | `17:4894` | 26 x 9 | enemies | 20 | 4 |
| `2A` | Redhot Ride | `17:4915` | 19 x 9 | stars | 25 | 18 |
| `2B` | Fiery Furnace | `17:4987` | 29 x 9 | token | 20 | - |
| `2C` | **unused** | `17:41BE` | 9 x 7 | warp | - | - |
| `2D` | Barrel Bayou | `17:4D02` | 10 x 8 | enemies | 20 | 3 |
| `2E` | Barrel Bayou | `17:4D41` | 16 x 8 | token | 20 | - |
| `2F` | Krockhead Klamber | `17:4DA3` | 28 x 8 | token | 20 | - |
| `30` | Mudhole Marsh | `17:4E48` | 25 x 8 | stars | 20 | 5 |
| `31` | Mudhole Marsh | `17:4ECF` | 37 x 8 | token | 20 | - |
| `32` | Dungeon Danger | `17:5CDB` | 18 x 8 | token | 20 | - |
| `33` | Dungeon Danger | `17:5D49` | 18 x 8 | stars | 20 | 18 |
| `34` | Chain Link Chamber | `17:5DB8` | 20 x 12 | stars | 20 | 16 |
| `35` | Chain Link Chamber | `17:5E46` | 25 x 9 | enemies | 15 | 4 |
| `36` | Toxic Tower | `17:5EBF` | 21 x 9 | token | 10 | - |
| `37` | Hornet Hole | `17:5191` | 17 x 16 | token | 20 | - |
| `38` | Rambi Rumble | `17:51FF` | 19 x 12 | enemies | 25 | 6 |
| `39` | Rambi Rumble | `17:526B` | 41 x 12 | stars | 20 | 10 |
| `3A` | Parrot Chute Panic | `17:52F3` | 15 x 14 | token | 20 | - |
| `3B` | Parrot Chute Panic | `17:535F` | 18 x 14 | enemies | 20 | 5 |
| `3C` | Lockjaw's Locker | `17:57C7` | 8 x 6 | warp | - | - |
| `3D` | Lava Lagoon | `17:57F7` | 21 x 15 | token | 20 | - |
| `3E` | Lava Lagoon | `17:5915` | 26 x 10 | token | 20 | - |
| `3F` | Glimmer's Galleon | `17:59CA` | 12 x 15 | stars | 25 | 40 |
| `40` | Glimmer's Galleon | `17:5A87` | 21 x 15 | token | 20 | - |

The headers of warps hold 20 seconds too, but the timer is skipped for type 3 (`05:4750`).

## Maps

A map is: width, height, an LZ stream, then a list of object ids. The LZ format is
described in [engine.md](engine.md#compression). The output has `width * height` cells,
row by row (eight maps decode to 1-3 cells more, which are not used).

- Bit 7 clear: metatile number.
- Bit 7 set: an object is here. The game takes the next id from the list after the
  stream and stores it in the cell (`00:3253`). `LoadObjectSet` then puts the metatile
  from the object set back, still with bit 7 set, so that scrolling can spot it.

So the exact length of a block is header + stream + number of marked cells. With that
rule all maps in a bank follow one another without gaps.

## Tilesets

An entry at `10:4907` is: metatile address (little endian), bank, collision bank,
collision address (big endian).

A metatile is 4 x 4 tiles. Tile *(column, row)* of metatile *n* is at
`base + n + $100 * (row * 4 + column)`. Every tileset thus occupies a narrow strip in 16
consecutive pages, and several tilesets are packed side by side into one 4 KiB block.

| # | Tileset | Metatiles | Count | Collision | Tiles |
|--:|---|---|--:|---|--:|
| 0 | rigging | `11:60AE` | 72 | `10:6588` | 224 |
| 1 | ship deck | `11:703D` | 114 | `10:66A8` | 219 |
| 2 | ice | `11:7000` | 61 | `10:6870` | 224 |
| 3 | mine | `11:4067` | 59 | `10:6968` | 202 |
| 4 | forest | `11:4000` | 103 | `10:6A54` | 223 |
| 5 | bramble | `14:6000` | 50 | `10:6BF0` | 224 |
| 6 | jungle | `11:6000` | 87 | `10:6CB8` | 206 |
| 7 | roller coaster | `11:6057` | 87 | `10:6E14` | 226 |
| 8 | volcano | `11:5070` | 114 | `10:6F70` | 221 |
| 9 | marsh | `11:70AF` | 69 | `10:7138` | 226 |
| 10 | dungeon | `14:6032` | 51 | `10:724C` | 225 |
| 11 | beehive | `11:5000` | 112 | `10:7318` | 225 |
| 12 | ship hold | `11:40A2` | 86 | `10:74D8` | 224 |

Collision data has four bytes per metatile: shape and attribute of the left half, then of
the right half (see [engine.md](engine.md#collision)). Ice has one more collision
entry than metatiles.

## Objects

An object id goes through two tables:

1. The object set of the header has three bytes per id: metatile to show, object list,
   record number. Levels and rooms have separate sets.
2. The object list has eight bytes per record (`00:2207`).

| Byte | Object | Banana group (byte 0 = 0) |
|--:|---|---|
| 0 | type, index into `1F:4001` | 0 |
| 1 | offset in the cell | number of bananas |
| 2-7 | parameters for the type | one offset for each |

An offset has X in the high and Y in the low nibble, in steps of 2 pixels. An object with
Y = 0 gets the default for its tileset (`1F:4300`); bananas do not. In "collect the stars"
rooms the bananas are drawn as stars.

`sMapMarkers` keeps a byte of flags for each marked cell, so an object or banana
that was taken does not come back when the cell scrolls into view again. Banana groups use
one bit for each banana.

| List | Address | Records | Object types |
|--:|---|--:|---|
| 0 | `10:5A08` | 8 | Neek |
| 1 | `10:5A48` | 8 | Kruncha |
| 2 | `10:5A88` | 8 | Spiny |
| 3 | `10:5AC8` | 8 | Klomp |
| 4 | `10:5B08` | 8 | Klampon |
| 5 | `10:5B48` | 1 | rival coaster car |
| 6 | `10:5B50` | 14 | Kaboing |
| 7 | `10:5BC0` | 1 | Klobber |
| 8 | `10:5BC8` | 2 | Click-Clack |
| 9 | `10:5BD8` | 8 | Kannon |
| 10 | `10:5C18` | 5 | Krook (standing), Krook (walking) |
| 11 | `10:5C40` | 6 | Klinger |
| 12 | `10:5C70` | 8 | Flitter, Flitter (horizontal) |
| 13 | `10:5CB0` | 22 | Zinger, Zinger (horizontal), Zinger (circling) |
| 14 | `10:5D60` | 1 | Neek |
| 15 | `10:5D68` | 6 | Mini-Necky |
| 16 | `10:5D98` | 6 | Flotsam |
| 17 | `10:5DC8` | 4 | Lockjaw |
| 18 | `10:5DE8` | 1 | Shuri |
| 19 | `10:5DF0` | 16 | Puftup (horizontal), Puftup (vertical), Puftup (still) |
| 20 | `10:5E70` | 4 | KONG letter |
| 21 | `10:5E90` | 9 | DK Coin, coin, race DK Coin, bonus DK Coin, bonus coin |
| 22 | `10:5ED8` | 35 | TNT barrel, hook, red balloon, banana bunch, hot-air balloon, level target, bonus barrel, star barrel, invincibility barrel, DK barrel, animal barrel, ghost rope, barrel, crate, rolling barrel, Krockhead barrel, player coaster car, track switch barrel, track gate |
| 23 | `10:5FF0` | 14 | bananas or stars |
| 24 | `10:6060` | 32 | barrel cannon |
| 25 | `10:6160` | 8 | barrel cannon |
| 26 | `10:61A0` | 4 | barrel cannon |
| 27 | `10:61C0` | 32 | barrel cannon |
| 28 | `10:62C0` | 12 | barrel cannon |
| 29 | `10:6320` | 8 | barrel cannon |
| 30 | `10:6360` | 10 | doorway |
| 31 | `10:63B0` | 4 | Krockhead, Krockhead (springy) |
| 32 | `10:63D0` | 20 | chest |
| 33 | `10:6470` | 4 | bonus cannon, cannonball |
| 34 | `10:6490` | 11 | no-animal sign |
| 35 | `10:64E8` | 6 | King K. Rool, King Zing, Kleaver, Krow, Donkey Kong, Screech |
| 36 | `10:6518` | 4 | Clapper |
| 37 | `10:6538` | 6 | light barrel |
| 38 | `10:6568` | 4 | ghost rope |

## Unused content

### Bonus room `24`

Header `10:4637`, map `17:54F7`. No level refers to it. It is a finished roller coaster
"collect the stars" game: 25 seconds, 20 of its 26 stars needed, and four Flitters over the gaps
in the track. It has the coaster tileset and object set and sits between the two
rooms of Target Terror (`23` and `25`). Forced into a coaster level in an emulator (exit 0
set to `24` and the player in the car), it loads, shows its title card and runs.

### Placeholder rooms

Rooms `04`, `09`, `0E`, `13`, `18`, `1D`, `21`, `22`, `27` and `2C` are never referenced
either. All use the map of warp `05` (`17:41BE`) but the tileset and object set
of their own world. Except for `09`, whose world it belongs to, the picture is
garbled, and the object ids mean different things. In `1D`, `21` and `22` one id lies
beyond the end of the room's object set. Most headers have the values of
a warp; `13` and `21` are set up as 20 second token games.

They exist because room numbers come in groups of five: rooms `5 * n` to `5 * n + 4`
belong to object set *n*. A world with fewer rooms has its spare numbers filled this way.

| Room | Tileset | What the seven marked cells become |
|---|---|---|
| `04` | rigging | banana group x5, Zinger, doorway |
| `09` | ship deck | banana group x5, banana bunch, doorway |
| `0E` | ice | Zinger x2, Shuri, Flotsam x3, bonus coin |
| `13` | mine | banana group x6, barrel cannon |
| `18` | forest | banana group x2, Zinger, Spiny x3, ghost rope |
| `1D` | bramble | cannonball x2, banana group x4, bonus coin |
| `21` | jungle | bonus coin x2, Flitter (horizontal), Zinger x3, bonus DK Coin |
| `22` | jungle | bonus coin x2, Flitter (horizontal), Zinger x3, bonus DK Coin |
| `27` | roller coaster | banana group x6, bonus coin |
| `2C` | volcano | Klampon x2, bonus coin x2, bonus DK Coin x3 |

### Tiles that are always replaced

These tiles are part of the packed tilesets but are overwritten by the first frame of the tile
animation while the screen is still black. None of them matches an animation frame.

| Tileset | VRAM | Remark |
|---|---|---|
| ice | `$8DE0`-`$8DFF` | original water surface |
| ship hold | `$8DE0`-`$8DFF` | original water surface, a different drawing from the ice one |
| roller coaster | `$8E00`-`$8E1F` | |
| dungeon | `$8D70`-`$8D8F` | |

### Metatiles that no map uses

Counted over all used levels and rooms, including the metatiles that object sets put under
objects. Code that changes the map at run time was not checked.

| Tileset | Metatiles |
|---|---|
| rigging | `1B` `2E` `2F` `30` `31` `32` `41` - `2F` a knotted rope end, `31` a mast with rings |
| ship deck | `1F` `30` `38` `44` `65` `66` `67` |
| mine | `07` `0F` `17` `1F` `36` - all plain background |
| forest | `1A` `22` `38` `39` `3A` `3B` `41` `42` `43` - `38`-`3B` form one wide object, probably a hollow trunk, `41`-`43` a gentle slope |
| bramble | `2E` `2F` `30` `31` - a bush in the background |
| jungle | `04` `19` `1A` `22` `23` `24` `25` `3F` - `22`-`24` form a gentle slope down, `25` is probably a bridge piece |
| roller coaster | `1B` `26` `3A` `4D` |
| volcano | `0D` `0E` `15` `19` `1A` `1B` `1C` `1D` `1F` `20` `28` `4D` `4E` `4F` |
| marsh | `14` `32` |
| dungeon | `04` |
| beehive | `07` `0F` `17` `1E` `1F` `24` `25` `26` `27` `2D` `2E` `34` `36` `38` `45` `48` `50` `58` `6B` - honeycomb and honey variants |
| ship hold | `24` `2C` |

### Object ids and records

197 of the 1358 object ids in the sets are never placed, and 154 of the 368 records are never
reached from a used map. Most are the missing members of a systematic series (another direction, speed
or angle). Complete lists that no used map reaches:

| List | Contents |
|--:|---|
| 14 | 1 x Neek, first record at `10:5D60` |
| 25 | 8 x barrel cannon, first record at `10:6160` |
| 26 | 4 x barrel cannon, first record at `10:61A0` |

Every object type that has a record is placed somewhere. The last six bytes of the ship hold
room set (`10:5A02`) are two impossible ids, one naming list 128 of 39.

### Leftovers in the ROM

- Behind the last map in banks `16`, `17` and `19` the last bytes of that map appear again,
  shifted by 15, 3 and 16 bytes (`16:7BEF`, `17:6424`, `19:7BCF`; bank `17` has a second
  copy shifted by 11). These are the ends of older, slightly longer builds of
  Redhot Ride, Kreepy Krow and Stronghold Showdown.
- All other free space in banks `10`, `11`, `14` and `16`-`1A` holds memory noise:
  stretches of mostly set and mostly clear bits that alternate at fixed distances.

## Verification

- All 46 level maps, decoded with this format, match the map area in WRAM cell for cell.
- The 59 banana positions active in 46 memory dumps match the computed ones exactly.
- The drawn maps match emulator screenshots of the same camera position, apart from
  sprites, animated tiles and, in Glimmer's Galleon, the darkness effect.
