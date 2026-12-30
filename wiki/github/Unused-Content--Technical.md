# Unused Content/Technical

<!-- infobox Version=USA/Europe; Rooms=11 of 65; Spawn records=154 of 368; Songs=1 of 28; Sound effects=29 of 41, 9 more without an id; Sprite frames=39; Filler=57,108 bytes -->

Everything in the USA/Europe version that the game does not use, with addresses and
evidence. For a general description see [Unused Content](Unused-Content.md).

## How it was checked

- **Code:** all calls, jumps, tables and pointers in banks `00`-`05` were searched for
  references to each routine and table.
- **Objects:** the maps of all 46 levels and the 54 used rooms were decoded and followed
  to their spawn records.
- **Sprites:** all animation scripts were walked, all code that writes set or frame
  numbers was read, and the frames read in 265 emulator runs were logged.
- **Sound:** all writes to the request bytes, all calls of `PlayMusic` and byte 4 of all
  111 headers were read.

## Rooms

| Room | Header | Map | Contents |
|---|---|---|---|
| `24` | `10:4637` | `17:54f7`, 51 x 12 | finished "collect the stars" stage: 25 seconds, 20 of 26 stars, 4 Flitters |
| `04` | `10:44b7` | `17:41be`, 9 x 7 | placeholder, warp, rigging |
| `09` | `10:44f3` | `17:41be` | placeholder, warp, ship deck |
| `0e` | `10:452f` | `17:41be` | placeholder, warp, ice |
| `13` | `10:456b` | `17:41be` | placeholder, token, 20 seconds, mine |
| `18` | `10:45a7` | `17:41be` | placeholder, warp, forest |
| `1d` | `10:45e3` | `17:41be` | placeholder, warp, bramble |
| `21` | `10:4613` | `17:41be` | placeholder, token, 20 seconds, jungle |
| `22` | `10:461f` | `17:41be` | placeholder, warp, jungle |
| `27` | `10:465b` | `17:41be` | placeholder, warp, roller coaster |
| `2c` | `10:4697` | `17:41be` | placeholder, warp, volcano |

No level header names these rooms in bytes 17-19. Room `24` has the roller coaster tileset
and object set and lies between rooms `23` and `25` of Target Terror. With exit 0 changed
to `24` it loads, shows its title card and runs.

The placeholders exist because room numbers come in groups of five, one group per object
set. They share the map of warp `05`. Only `09` belongs to the world that map was drawn
for, the others are garbled. In `1d`, `21` and `22` one object id lies beyond the end of
the room's object set.

## Sprites

### Whole sets

| Set | Address | Contents |
|---|---|---|
| `$39` | `0b:6200`, tiles `0b:6240`-`0b:6400` | spinning coin, 8 frames |
| `$7c` | `06:7ec0`, tiles `06:7ee0`-`06:7fe0` | 4 frames of 16 x 16: two clouds of specks, two flat smudges |
| `$6f` | `06:6980`, tiles `06:69a0`-`06:6a60` | doorway, a dark hole of one frame |
| `$04`, `$05` | `06:4920` | same data as set `$06` |
| `$09` | `1e:6ea0` | same data as set `$10` |

The tiles of the doorway are loaded in the three warp rooms, but its object is always created
in mode 0. That mode keeps bit 5 of slot byte `$17` set and `DrawObject` skips the sprite
(`00:1df7`).

A coin shows set `$36` plus its parameter, so parameter 3 selects set `$39`. Four records
are ready for it, but none is placed.

| Record | Object |
|---|---|
| `10:5ea8` | coin, type `$09` |
| `10:5ed0` | bonus prize, type `$53` |
| `10:6410`, `10:6418` | chest (type `$39`) with this coin inside |

### Frames of used sets

| Set | Frames | Tiles | Picture |
|---|---|---|---|
| `$25` Dixie, helicopter | 1 | `0a:4500` | hair stretched backwards |
| `$26` Dixie, jump | 0, 1, 12 | `0a:4aa0`, `0a:53c0` | standing, starting to crouch, falling |
| `$27` Dixie, turn | 0, 2 | `0a:5740`, `0a:5860` | side view, front view |
| `$29` Dixie, turn on a rope | 1 | `0a:5f40` | middle step |
| `$2a` Dixie, roll | 0, 3 | `0a:6160`, `0a:6360` | standing, wind-up |
| `$45` Dixie, hook | 0 | `0c:6e00` | hanging |
| `$4a` Diddy, turn on a rope | 1 | `0d:48a0` | middle step |
| `$4b` Diddy, cartwheel | 0 | `0d:4aa0` | a fragment, its tiles belong to frame 1 |
| `$4c` Diddy, hook | 0 | `0d:53e0` | upside down, tail not raised |
| `$4d` Diddy, pick up | 1, 3 | `0d:5740`, `0d:58c0` | steps in between |
| `$4f` Diddy, throw | 1, 4, 7 | `0d:6160`, `0d:6380`, `0d:65c0` | steps in between |
| `$58` Diddy, turn | 1 | `0e:6bc0` | front view |
| `$59` Diddy, run | 8 | `0e:7280` | a step after the loop of eight |
| `$53` Rambi, run | 13 | `0e:5740` | turned halfway to the viewer |
| `$61` Enguarde | 14 | `0f:63c0` | side view |
| `$3e` TNT barrel | 4 | `0c:4c60` | tipped beyond the end-on view. The carrying code stops at frame 3 |
| `$6a` barrel | 4 | `1e:43c0` | the same |
| `$70` symbol barrels | 2 | `0f:7b00` | minus sign |
| `$75` cannon and balls | 2, 3 | `06:7900` | ball with short and with longer spikes |

## Backgrounds

### Replaced tiles

These tiles are unpacked with their tileset, but the first frame of the tile animation
overwrites them while the screen is still black. None of them matches an animation frame.

| Tileset | VRAM | Remark |
|---|---|---|
| ice | `$8de0`-`$8dff` | a water surface |
| ship hold | `$8de0`-`$8dff` | a different water surface |
| roller coaster | `$8e00`-`$8e1f` | |
| dungeon | `$8d70`-`$8d8f` | |

### Metatiles on no map

Counted over all used levels and rooms. Code that changes a map while playing was not
checked.

| Tileset | Metatiles |
|---|---|
| rigging | `1b` `2e` `2f` `30` `31` `32` `41`, with a rope end (`2f`) and a mast with rings (`31`) |
| ship deck | `1f` `30` `38` `44` `65` `66` `67` |
| mine | `07` `0f` `17` `1f` `36` |
| forest | `1a` `22` `38` `39` `3a` `3b` `41` `42` `43`, with a wide hollow object (`38`-`3b`) and a slope (`41`-`43`) |
| bramble | `2e` `2f` `30` `31`, a bush |
| jungle | `04` `19` `1a` `22` `23` `24` `25` `3f`, with a slope (`22`-`24`) |
| roller coaster | `1b` `26` `3a` `4d` |
| volcano | `0d` `0e` `15` `19` `1a` `1b` `1c` `1d` `1f` `20` `28` `4d` `4e` `4f` |
| marsh | `14` `32` |
| dungeon | `04` |
| beehive | `07` `0f` `17` `1e` `1f` `24` `25` `26` `27` `2d` `2e` `34` `36` `38` `45` `48` `50` `58` `6b` |
| ship hold | `24` `2c` |

## Objects

### Special records

| Records | What they would do |
|---|---|
| `10:6360`-`10:63a0` | nine doorways (type `$1a`), modes 0-2 for exits 0-2 |
| `10:5ea0` | Kremkoin in the open (type `$09`, parameter 1) |
| `10:6400`, `10:6408` | chest with a Kremkoin |
| `10:6460` | chest with a hook |
| `10:6468` | chest with a DK Coin |
| `10:64a0` | No-Animal Sign with a DK Coin as reward |
| `10:64c8`, `10:64d0` | No-Animal Sign for Squawks, for Enguarde |
| `10:5f20`, `10:5f38`, `10:6480` | Bonus Barrel, invisible Bonus Barrel and Bonus Cannon for exit 2 |
| `10:63c0` | Krockhead that bobs (parameter 1) |
| `10:5c50`, `10:5c68` | Klinger in vertical mode 1, which should follow a rope. The mode does not work, see [Bugs/Technical](Bugs--Technical.md) |
| `10:6160`-`10:6198` | eight invisible barrel cannons (mode bit 7) |
| `10:6540`, `10:6560` | light barrel for 10 and 30 units of 64 frames |

The doorway code is complete. Mode 0 is an open entrance, mode 1 a wall that a strong
attack breaks (`03:5778`), and mode 2 a picture that appears after the wall was opened.
Broken walls are remembered in `wOpenedWalls` (`$c5af`), one byte per exit. The only
placed record is the way out of the warp rooms, mode 0 with exit 3.

### Records by type

| Object | Unplaced | Object | Unplaced |
|---|--:|---|--:|
| banana formation | 5 of 14 | Kannon | 5 of 8 |
| Neek | 2 of 9 | ghost rope | 1 of 5 |
| Klinger | 2 of 6 | Lockjaw | 1 of 4 |
| Kruncha | 4 of 8 | Mini-Necky | 3 of 6 |
| Spiny | 2 of 8 | Puftup, horizontal | 3 of 4 |
| Klomp | 3 of 8 | Puftup, vertical | 3 of 8 |
| Flitter, vertical | 1 of 3 | Puftup, still | 2 of 4 |
| Flitter, horizontal | 1 of 5 | Zinger, circling | 9 of 12 |
| coin | 2 of 3 | Zinger, horizontal | 3 of 5 |
| barrel cannon | 55 of 96 | chest | 14 of 20 |
| Klampon | 2 of 8 | Bonus Cannon | 1 of 3 |
| Flotsam | 1 of 6 | bonus prize coin | 2 of 3 |
| Kaboing | 9 of 14 | light barrel | 2 of 6 |
| Bonus Barrel | 2 of 6 | Krook, walking | 1 of 3 |
| doorway | 9 of 10 | Krockhead | 1 of 3 |
| No-Animal Sign | 3 of 11 | total | 154 of 368 |

Most of them are missing members of a series: another direction, speed or angle. Three
lists are not reached at all: 14 (one Neek, `10:5d60`), 25 (the eight invisible cannons)
and 26 (four cannons, `10:61a0`).

### Other object data

- **Type `$5d`** has an init and an update routine that only return (`05:681d`,
  `05:681e`). No record and no code uses it.
- **Object ids:** 197 of the 1358 ids in the object sets are not placed.
- **`10:5a02`-`10:5a07`:** two impossible ids at the end of the ship hold room set. One
  names list 128 of 39.
- **Krow, state 6** (`05:6aeb` `KrowReturn`, paths at `05:6b1b`): flies to column 7 or 20
  of row 9 and turns round. `KrowScript` (`05:6c8b`) does not contain this state.
- **K. Rool, state 2** (`05:664c`) only returns, and neither of his scripts contains it.
- **Kreepy Krow, states 8 and 9** are null pointers in the table at `05:6d0a`.

## Kongs and animals

- **`02:4d3d`, `02:52c5`:** 14 bytes each behind a `ret`, in front of the fall steering of
  Diddy and Dixie. With Right and B held they would keep the target speed at `$2d` or
  `$28`. The matching code in the jump handlers is active.
- **`02:49af`:** an animation script among Rattly's, but with Squitter's sprite set `$5d`
  and walking speed.
- **`02:4beb`:** a script for the skull cart that only waits for the ground.
- **States `$25`-`$2a`** are empty for every character, and Squitter's state 04 is a stub
  that returns to state 00.
- **States `$23` and `$24`** (swimming) are filled in for Rambi, Squawks, Squitter, Rattly
  and the cart. The code that starts swimming (`05:608a`) accepts only the Kongs.
- **Diddy, state 09** points to Dixie's handler and sprites. Only Dixie's jump enters this
  state.
- **`CharacterInit`** (`02:4021`): byte 3 of each entry is not read.
- **Script commands:** `$86`, `$87` and `$94` for players and `$9e` for objects have
  handlers but occur in no script. The first sets bit 0 of `wPlayerFlags2`, which nothing
  tests.
- **`ClickClackLyingAnim`** (`03:6927`) ends with a stop behind an endless loop.

## Sound

### Song `$19`

Tracks `1f:778e`-`1f:79e4`, tempo `$e0`, 56 + 1632 ticks, about 31 seconds per loop. It
uses all four channels. Neither the constants passed to `PlayMusic` nor any header contain
`$19`. The block that holds it is copied to WRAM at `$d240` with the others, so a level
header could select it. Its purpose is unknown.

### Sound effects

These 29 ids are not requested: `$01`, `$02`, `$0a`-`$0d`, `$0f`-`$11`, `$13`-`$19`,
`$1b`-`$20`, `$22`-`$26`, `$28`, `$29`. Effect `$02` (`01:4ced`) is a rest and 56
semitones upwards from C2, one tick each, which looks like a test of the note table.

Nine more effects have the normal format but no entry in the table: `01:4782`, `01:478d`,
`01:4796`, `01:479d`, `01:47aa`, `01:47b1`, `01:47b8`, `01:47c5` and `01:47d0`.

### Driver and data

- **Song commands:** 46 of the 82 slots at `01:480a` occur in no song, among them panning
  to one side, pitch sweep, tempo changes, two loop types and most of the 15 volume
  levels. Two slots are null.
- **Effect command `$08`** (`01:4172`, pitch sweep) occurs in no effect.
- **`InitSoundHardware`** (`01:46a1`) is reached only through the jump at `01:4007`, which
  nothing calls.
- **Sections without a call:** `01:70a3` (song `$0b`, four notes), `01:79bb` (song `$05`)
  and `1f:7f27` (song `$08`, 46 bytes of percussion).
- **Waveforms** 0, 4, 5 and 7 of the nine at `01:46f2` are not loaded by a song.

## Test functions and dead code

| Address | What it does |
|---|---|
| `02:5ea5` `DebugUnlockSlot1` | selects slot 1, clears it and writes 1 to `$a00d`-`$a03e`. All worlds and the first 42 levels count as cleared. The checksum is not updated |
| `05:4a3a` `DebugWinLevel` | sets `wExitLevel` and `wLevelComplete` to 1 |
| `02:7562` | the map tests Select and runs one `nop` |
| `02:630b` | second entry of Kong Kollege that would skip the greeting |
| `02:67e7` | third type of shop option: a price and a pointer to a message to buy |
| `00:3188` | looks up a far pointer in the table at `10:4009` and stores it at `$df74`, which nothing reads |
| `00:3689` | Super Game Boy colours for menus, done by `SetupMenuRoom` instead |
| `00:3935` | multiplication, 8 x 8 bits |
| `00:3956` | switches the LCD off after polling for line 144 |
| `00:39d7` | a single `xor a` that is not reached |
| `00:3aad` | tilemap decoder that writes a block without gaps |
| `00:3ad6` | tilemap decoder that draws from right to left with `$80` added to each tile |
| `00:3cc8` | end of another version of the nibble reader |
| `03:7185` | a single `ret` |
| `03:774c` | clears the timer of an object slot |
| `05:4497` | entry 0 of the tile animation table |

The Select test and the shop routine run in the game, but the described part has no effect
or is not reached. Nothing calls the other routines, and no tile animation asks for entry 0.

## Text, screens and saved data

- **`02:7b2d`:** the map entrance name of the Lost World repeats "The Flying Krock". No
  map node shows it.
- **Funky's greetings:** two of the four list entries are the same message.
- **`04:7f8a`-`04:7f97`:** the last 7 of the 34 input pairs of the demo in Rickety Race.
  The Kong falls after 27 pairs.
- **`04:7f98`-`04:7fa3`:** six numbers from `$27` down to `$22`, each stored twice.
  Nothing refers to them.
- **`04:42ad`:** Super Game Boy palette packet 0.
- **`04:409b`:** a `DATA_SND` packet that writes a zero to `00:1700`.
- **World flag bit 7:** "cleared by Dixie" is tested at `02:7732` but not set.
- **Save slot:** offset `$0c` (`$ffb6`) is saved and loaded without another use, 9 bytes
  from offset `$47` are free, and four of the 50 level flag bytes have no level.
- **Level flag bit 5:** a third bonus stage. No level has one.

## Leftovers of older versions

- **`16:7bef`, `17:6424`, `19:7bcf`:** the last bytes of Redhot Ride, Kreepy Krow and
  Stronghold Showdown again, shifted by 15, 3 and 16 bytes. These are the ends of slightly
  longer builds. Bank `17` has a second copy shifted by 11.
- **`03:7818`:** the first 16 bytes repeat the end of `SetObjectAnim`.
- **`08:553b`, `09:569d`, `1d:4fbb`:** bytes in gaps between sprites that look like pieces
  of hexadecimal text.

## Filler

256 regions with 57,108 bytes, 11% of the ROM, hold neither code nor data that is read.
Most are ends of banks and gaps in front of the next aligned block. They contain stretches
of mostly set or mostly clear bits at regular distances, typical of memory that was not
written. The bytes at `00:0000`-`00:003f` and `00:004b`-`00:00ff` stand where reset and
interrupt vectors would be. The game does not use those vectors.

<!-- category Technical articles -->
<!-- category Systems -->
