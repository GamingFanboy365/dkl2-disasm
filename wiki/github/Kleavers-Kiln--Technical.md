# Kleaver's Kiln/Technical

<!-- infobox Level id=`$28`; Header address=`10:438d`; Map address=`16:52b8`; Size=27 x 9 cells; Tileset=8 (volcano); Music=`$23`; Object set=8 -->

How the level Kleaver's Kiln is stored in the USA/Europe version. For a general
description see [Kleaver's Kiln](Kleavers-Kiln.md). Cells are 32 x 32 pixels, written
(column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$28`, 27 x 9 cells at `16:52b8` |
| 1-2 | tileset, object set | 8 (volcano), 8 |
| 3 | flags | `20` bit 5 camera holds its height in some states |
| 4 | song | `$23`, used by all seven boss levels |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,5) |
| 9-10 | after the Star Barrel | (2,5), unused: no Star Barrel is placed |
| 11-16 | return from exits | none |
| 17-19 | rooms | none |

## Objects

Only these objects are placed. Everything else is spawned by the script of the boss.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$1f` | Krockhead | 6 | `02` up while the countdown runs | - |
| `$46` | Kleaver | 1 | - | (5,5) |

## Notes

- `KleaverScript` (`05:7193`) waits for a hit in state 2 (twice) and state 7 (twice), so
  Kleaver takes four hits.
- State 5 writes `$20` to the countdown `$df6f`. All six Krockheads use parameter 2 and
  stay up for 512 frames.
- Level number `$28` is tested in the knockback code: X speed at `05:50c3` and Y speed at
  `05:50df` are halved here.
- A barrel of type `$2f` that breaks in the air leaves a cannonball (`$3a`) only in boss
  levels (`hBossLevel`, tested at `03:5fa7`).

<!-- category Technical articles -->
<!-- category Levels -->
