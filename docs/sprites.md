# Sprites

Addresses are `bank:address`. Set, object and state numbers are hexadecimal.

Everything that moves is a metasprite: a group of 8 x 16 hardware sprites with its own
tiles. The game has 137 metasprite sets, each holding the frames of one character or object.
The tiles are not compressed. They are copied to VRAM frame by frame, so only
the visible frame of each object is in VRAM.

## Format

`MetaspriteSets` (`06:4001`-`06:419c`) has one 3-byte pointer per set: bank, then the address in
big endian. A set is:

| Bytes | Content |
|---|---|
| 1 | number of frames N |
| N x 3 | per frame: number of sprites, tile pointer (16 bits, big endian) |
| rest | per frame, one signed Y, X pair per sprite |

- Tile pointer: bits 11-15 are the bank, the low 11 bits times `$20` are the address.
- Sprite *k* of a frame uses the *k*th block of 32 bytes (two tiles) from there.
- Y and X are steps from the previous sprite. The first step starts at the object's position,
  which is therefore the origin of the picture.
- The layouts have no pointers. Code skips the ones before the wanted frame by adding up the
  sprite counts.

Every set and every tile block starts at a multiple of 32. Tiles directly follow
their set, except where a bank was full: sets 03, 18 and 3D continue in another bank.
Frames may share tiles (0D frames 1 and 2, 4B frames 0 and 1).

## From object to screen

1. `UpdatePlayerAnim` (`00:1294`) or `UpdateObjectAnim` (`00:1a60`) writes the set and frame number to
   the player structure (`$df0b`, `$df0a`) or the object slot (offsets `$0f`, `$0e`).
2. `GetSpriteTileSet` (`00:21c5`) finds the frame. A frame number that is too high becomes the last
   frame.
3. The player's tiles are queued directly to `$8000` by `DrawPlayer` (`00:0d3e`). An object files
   a request with `RequestSpriteTiles` (`00:2190`) for its own VRAM slot. Two flag bits next to
   the frame number remember what is requested and what is loaded, and the old layout is drawn until
   the new tiles are ready.
4. `DrawMetasprite` (`00:20d0`) adds up the steps and fills the OAM buffer.

A sprite flipped to the left starts 7 pixels further left and has its X steps negated. Each
metasprite is written to the OAM buffer from its last sprite to its first, so of two overlapping sprites with the same X the
later one is in front. Sprites always use palette OBP0, `$6c`.

Exceptions: the KONG letters (set 35) are stored as one frame of eight sprites, and the object
picks two of them. They use the 16 x 16 layout at `00:1f91` instead of their own, which is all zero.

## Animation tables

There is no table of frames per set. Byte scripts choose set, frame and duration. Bytes
below `$80` show frame `n >> 2` for `(n & 3) + 3` steps, the others are commands
(list in [player.md](player.md#animation-scripts)).

- The player's scripts are found through `CharacterTables` (`02:4001`): each of the eight characters has
  a big-endian table with one script per state. 0 means none.
- Object code starts scripts itself with `ld bc, script`, in banks 03 and 05.
- Some frames are set directly by code: skull cart frames follow the slope of the track (`03:49fb`), barrel
  cannons use their direction as the frame number, a picked-up barrel or crate steps
  through frames 0-3 (`03:7153`, `03:7399`), Krockheads rise and sink by frame.

## Sets

The names are ours, based on the picture and on the object or player state that uses it.
Sets 08 (rival's driver), 1B, 1D, 79 and 88 are identified by their object code. 79 is a figure
that falls from the keep in the ending after K. Rool Duel, and 88 is Crocodile Isle, which sinks
after Krocodile Kore.

| Set | Name | Frames | Set at | Tiles from |
|---|---|--:|---|---|
| 00 | Kaboing | 8 | `06:419c` | `06:4240` |
| 01 | Klampon | 11 | `09:40c0` | `09:4160` |
| 02 | Flitter | 10 | `06:6f40` | `06:6fe0` |
| 03 | Klomp | 10 | `09:55e0` | `09:56a0` |
| 04 | same data as 06, id unused | 12 | `06:4920` | `06:4a00` |
| 05 | same data as 06, id unused | 12 | `06:4920` | `06:4a00` |
| 06 | Krook | 12 | `06:4920` | `06:4a00` |
| 07 | Krook Throw | 11 | `06:53c0` | `06:5480` |
| 08 | Cart Kremling | 11 | `1e:68a0` | `1e:6920` |
| 09 | same data as 10, id unused | 4 | `1e:6ea0` | `1e:6f20` |
| 0a | Klinger | 8 | `07:4001` | `07:4080` |
| 0b | Klobber Walk | 9 | `07:4680` | `07:4720` |
| 0c | Klobber Barrel | 6 | `07:4f60` | `07:4fe0` |
| 0d | Kannon | 5 | `07:5560` | `07:55e0` |
| 0e | Kannon Hurt | 2 | `07:5ac0` | `07:5b00` |
| 0f | K Rool | 7 | `08:4160` | `08:43e0` |
| 10 | K Rool Blunderbuss | 4 | `1e:6ea0` | `1e:6f20` |
| 11 | Kleaver | 9 | `1d:4020` | `1d:4100` |
| 12 | King Zing | 4 | `08:4d60` | `08:4de0` |
| 13 | Krow | 6 | `1e:7520` | `1e:75e0` |
| 14 | Kongs Floating | 10 | `08:54a0` | `08:5540` |
| 15 | Kruncha Walk | 11 | `08:5d00` | `08:5dc0` |
| 16 | Kruncha Angry | 6 | `08:66a0` | `08:6720` |
| 17 | Kruncha Hurt | 1 | `08:6d40` | `08:6d60` |
| 18 | Neek | 12 | `07:7a80` | `07:7b20` |
| 19 | Puftup Swim | 10 | `08:72e0` | `08:7360` |
| 1a | Puftup Inflate | 5 | `08:6e60` | `08:6ec0` |
| 1b | Treasure Chest | 1 | `08:7ec0` | `08:7ee0` |
| 1c | Flotsam | 11 | `09:4ec0` | `09:4f60` |
| 1d | Krockhead | 8 | `06:5dc0` | `06:5e40` |
| 1e | Zinger | 11 | `0d:7580` | `0d:7640` |
| 1f | Click Clack Walk | 10 | `07:5d80` | `07:5e00` |
| 20 | Click Clack Flipped | 12 | `07:6380` | `07:6400` |
| 21 | Spiny | 12 | `09:5e20` | `09:5ee0` |
| 22 | Dixie Walk | 8 | `09:6840` | `09:68c0` |
| 23 | Dixie Run | 8 | `09:6e60` | `09:6ee0` |
| 24 | Dixie Idle | 5 | `0a:4001` | `0a:4060` |
| 25 | Dixie Helicopter | 6 | `0a:4380` | `0a:4400` |
| 26 | Dixie Jump | 16 | `0a:49a0` | `0a:4aa0` |
| 27 | Dixie Turn | 3 | `0a:5700` | `0a:5740` |
| 28 | Dixie Climb | 8 | `0a:58e0` | `0a:5960` |
| 29 | Dixie Climb Turn | 3 | `0a:5e60` | `0a:5ea0` |
| 2a | Dixie Roll | 16 | `0a:6060` | `0a:6160` |
| 2b | Dixie Hang | 8 | `0a:6cc0` | `0a:6d40` |
| 2c | Dixie Duck | 3 | `0a:71c0` | `0a:7200` |
| 2d | Dixie Swim | 8 | `0b:4460` | `0b:44e0` |
| 2e | Mini Necky | 11 | `1e:4780` | `1e:4800` |
| 2f | Lockjaw Swim | 11 | `1e:6140` | `1e:61c0` |
| 30 | Lockjaw Bite | 5 | `1e:6600` | `1e:6640` |
| 31 | Shuri | 5 | `06:6c80` | `06:6cc0` |
| 32 | Dixie Spin | 8 | `0b:4ac0` | `0b:4b40` |
| 33 | Dixie Die | 13 | `0b:4fc0` | `0b:50a0` |
| 34 | Klinger Fall | 4 | `0b:5ae0` | `0b:5b40` |
| 35 | Kong Letters | 1 | `0b:5ee0` | `0b:5f00` |
| 36 | Banana Coin | 8 | `0b:6000` | `0b:6040` |
| 37 | Kremkoin | 8 | `0b:6980` | `0b:69e0` |
| 38 | DK Coin | 8 | `0b:6400` | `0b:6480` |
| 39 | **Unused Coin** | 8 | `0b:6200` | `0b:6240` |
| 3a | Banana Bunch | 4 | `0b:6d40` | `0b:6d80` |
| 3b | Extra Life Balloon | 2 | `0b:6ec0` | `0b:6ee0` |
| 3c | Smoke Puff | 8 | `0b:7020` | `0b:7080` |
| 3d | Barrel Cannon | 16 | `0b:74e0` | `0b:7640` |
| 3e | TNT Barrel | 5 | `0c:4900` | `0c:4960` |
| 3f | Dixie Pick Up | 7 | `0c:4d20` | `0c:4d80` |
| 40 | Dixie Carry | 8 | `0c:5220` | `0c:52c0` |
| 41 | Dixie Throw | 12 | `0c:5a20` | `0c:5b00` |
| 42 | Dixie Carry Idle | 3 | `0c:6560` | `0c:65a0` |
| 43 | Explosion | 9 | `0c:6840` | `0c:68c0` |
| 44 | Hook | 1 | `0c:6d60` | `0c:6d80` |
| 45 | Dixie Hook | 4 | `0c:6dc0` | `0c:6e00` |
| 46 | Hot Air Balloon | 1 | `0c:70e0` | `0c:7100` |
| 47 | Diddy Walk | 8 | `0c:71e0` | `0c:7260` |
| 48 | Diddy Duck | 3 | `0d:4001` | `0d:4040` |
| 49 | Diddy Climb | 8 | `0d:4260` | `0d:42e0` |
| 4a | Diddy Climb Turn | 3 | `0d:47e0` | `0d:4820` |
| 4b | Diddy Cartwheel | 13 | `0d:49e0` | `0d:4aa0` |
| 4c | Diddy Hook | 3 | `0d:53a0` | `0d:53e0` |
| 4d | Diddy Pick Up | 5 | `0d:5640` | `0d:56a0` |
| 4e | Diddy Carry | 8 | `0d:5a40` | `0d:5ac0` |
| 4f | Diddy Throw | 11 | `0d:5fe0` | `0d:60a0` |
| 50 | Diddy Spin | 8 | `0d:6900` | `0d:6960` |
| 51 | Diddy Die | 11 | `0d:6d40` | `0d:6de0` |
| 52 | Diddy Swim | 8 | `0e:4001` | `0e:4080` |
| 53 | Rambi Run | 15 | `0e:46c0` | `0e:4800` |
| 54 | Rambi Idle | 6 | `0e:5900` | `0e:5980` |
| 55 | Rambi Jump | 7 | `0e:6020` | `0e:60c0` |
| 56 | Dixie Swim Turn | 2 | `0e:68a0` | `0e:68c0` |
| 57 | Diddy Swim Turn | 2 | `0e:69c0` | `0e:69e0` |
| 58 | Diddy Turn | 2 | `0e:6b00` | `0e:6b20` |
| 59 | Diddy Run | 9 | `0e:6c60` | `0e:6ce0` |
| 5a | Diddy Carry Idle | 1 | `09:4001` | `09:4020` |
| 5b | Diddy Idle | 13 | `0e:7320` | `0e:73e0` |
| 5c | Diddy Hang | 8 | `0f:6560` | `0f:65e0` |
| 5d | Squitter Run | 13 | `0a:7400` | `0a:74e0` |
| 5e | Squitter Jump | 5 | `0b:4001` | `0b:4060` |
| 5f | Squawks | 14 | `0f:4001` | `0f:40e0` |
| 60 | Diddy Jump | 13 | `0f:4bc0` | `0f:4ca0` |
| 61 | Enguarde | 16 | `0f:5660` | `0f:5780` |
| 62 | Skull Cart | 11 | `0f:6c20` | `0f:6d20` |
| 63 | Squitter Web | 4 | `0c:7860` | `0c:78a0` |
| 64 | Squawks Egg | 5 | `0c:7a20` | `0c:7a40` |
| 65 | Krook Hook | 5 | `0c:7b00` | `0c:7b40` |
| 66 | Ghost Rope | 7 | `0c:7c80` | `0c:7cc0` |
| 67 | Water Splash | 4 | `06:6a60` | `06:6aa0` |
| 68 | Wrinkly Kong | 9 | `1e:59e0` | `1e:5a80` |
| 69 | Funky Kong | 7 | `1e:4de0` | `1e:4ec0` |
| 6a | Barrel | 9 | `1e:4020` | `1e:40c0` |
| 6b | Crate | 4 | `09:7c60` | `09:7ca0` |
| 6c | Tire | 6 | `0e:7b80` | `0e:7be0` |
| 6d | Bonus Barrel | 1 | `06:7620` | `06:7640` |
| 6e | Star Barrel | 8 | `06:6300` | `06:6380` |
| 6f | Doorway | 1 | `06:6980` | `06:69a0` |
| 70 | Symbol Barrels | 6 | `0f:7920` | `0f:7980` |
| 71 | DK Barrel | 8 | `09:4840` | `09:48c0` |
| 72 | No Animal Sign | 1 | `08:7e20` | `08:7e40` |
| 73 | Animal Barrels | 5 | `08:7960` | `08:7aa0` |
| 74 | Kongs Honey Wall | 2 | `08:77c0` | `08:78a0` |
| 75 | Cannon And Cannonballs | 5 | `06:7740` | `06:77a0` |
| 76 | Rattly | 8 | `09:7500` | `09:75a0` |
| 77 | Diddy Cart | 11 | `07:6960` | `07:6a00` |
| 78 | Dixie Cart | 11 | `07:71a0` | `07:7260` |
| 79 | Falling Figure | 4 | `1d:4ca0` | `1d:4ce0` |
| 7a | Mario | 6 | `06:7ac0` | `06:7b20` |
| 7b | Yoshi | 6 | `1d:4f60` | `1d:4fc0` |
| 7c | **Unused Debris** | 4 | `06:7ec0` | `06:7ee0` |
| 7d | Klubba | 3 | `1d:5440` | `1d:54c0` |
| 7e | Big Coins | 2 | `1d:5a60` | `1d:5a80` |
| 7f | Donkey Kong | 13 | `1d:5bc0` | `1d:5cc0` |
| 80 | Chequered Flag | 1 | `1d:6a00` | `1d:6a20` |
| 81 | Krow Egg | 8 | `1d:6ae0` | `1d:6b60` |
| 82 | Krow Egg Shards | 6 | `1d:7060` | `1d:70e0` |
| 83 | Screech | 6 | `1d:76e0` | `1d:7740` |
| 84 | Track Gate | 1 | `1d:7b40` | `1d:7b60` |
| 85 | Clapper Spit | 8 | `1b:4001` | `1b:4080` |
| 86 | Clapper Wait | 9 | `1b:4600` | `1b:4900` |
| 87 | Rambi Charge | 6 | `1b:4be0` | `1b:4c60` |
| 88 | Sinking Isle | 1 | `1b:5580` | `1b:55c0` |

## Unused

How this was checked: all animation scripts were walked from their start points, all code
that writes set or frame numbers was read, the object lists of all levels and bonus rooms
were decoded, and the frames read in 265 emulator runs were logged. Everything listed here is missing
from all four.

### Whole sets

- **Set 39** (`0b:6200`, tiles `0b:6240`-`0b:6400`): a small spinning coin in the style of the
  Kremkoin, 8 frames. The coin object (types 09 and 53) shows set `$36` + its first parameter, so
  parameter 3 would select this set. The object list has finished entries for it, `10:5ea8` as a normal
  coin and `10:5ed0` as a bonus room prize, but no level or bonus room places them.
- **Set 7C** (`06:7ec0`, tiles `06:7ee0`-`06:7fe0`): four frames of 16 x 16. Two are almost
  identical clouds of tiny specks, two are flat dark smudges, probably dust or debris. The only code
  that could reach it adds the current kong number (0 or 1) to `$77` (`03:4bab`, `03:4bc0`).
- **Set 6F** (`06:6980`, tiles `06:69a0`-`06:6a60`): the doorway, a dark hole of one frame. Its tiles are
  loaded in the warp rooms, but the placed doorways are all invisible (`00:1df7` skips them). In the
  emulator runs its position data was never read. Modes 1 and 2 of the object would show it.
- **Set numbers 04, 05 and 09** point to the same data as 06 and 10 and are never used.
  Probably these enemies once had separate sets.

### Frames of used sets

| Set | Frame | Tiles | Picture |
|---|---|---|---|
| 70 symbol barrels | 2 | `0f:7b00` | barrel with a minus sign. The scripts use the cross, check mark and the others |
| 75 cannon and balls | 2, 3 | `06:7900` | ball with short, then longer spikes, between the smooth ball and the big spiked ball. Probably a growing animation |
| 3E TNT barrel | 4 | `0c:4c60` | barrel tipped beyond its end-on view. The carrying code stops at frame 3 |
| 6A barrel | 4 | `1e:43c0` | the same for the plain barrel |
| 53 Rambi running | 13 | `0e:5740` | turned halfway towards the viewer |
| 61 Enguarde | 14 | `0f:63c0` | side view |
| 25 Dixie helicopter | 1 | `0a:4500` | hair stretched backwards |
| 26 Dixie jumping | 0, 1, 12 | `0a:4aa0`, `0a:53c0` | standing, starting to crouch, and one falling pose |
| 27 Dixie turning | 0, 2 | `0a:5740`, `0a:5860` | side view and front view, only the view in between is used |
| 29 Dixie turning on a rope | 1 | `0a:5f40` | middle step |
| 2A Dixie rolling | 0, 3 | `0a:6160`, `0a:6360` | standing, and a step of the wind-up |
| 45 Dixie on a hook | 0 | `0c:6e00` | hanging, seen from behind or bent over |
| 4A Diddy turning on a rope | 1 | `0d:48a0` | middle step |
| 4B Diddy cartwheel | 0 | `0d:4aa0` | a single sprite with a fragment, its tiles belong to frame 1 |
| 4C Diddy on a hook | 0 | `0d:53e0` | upside down, without the raised tail |
| 4D Diddy picking up | 1, 3 | `0d:5740`, `0d:58c0` | steps in between |
| 4F Diddy throwing | 1, 4, 7 | `0d:6160`, `0d:6380`, `0d:65c0` | steps in between |
| 58 Diddy turning | 1 | `0e:6bc0` | front view |
| 59 Diddy running | 8 | `0e:7280` | an extra step after the loop of eight |

### Leftovers

No tile inside the sprite blocks is without a set. The gaps before the next multiple of
32 and the ends of the banks (`06`-`0f`, `1d`, `1e`, and `1b:57a0`-`1b:7000`) hold memory noise.
In a few gaps (`08:553b`, `09:569d`, `1d:4fbb`) the bytes look like fragments of hexadecimal text, probably left by the
build tools.

## Extracting

`python3 tools/extract.py metasprites` writes each frame as a transparent PNG, a sheet per set, and
JSON files with layouts, tile addresses, origins and all decoded animation scripts. Unused sets and
frames have `unused` in their file names. The composition was compared with the
emulator's OAM and VRAM: 236 pictures of 114 frames from 36 sets matched in every pixel.
