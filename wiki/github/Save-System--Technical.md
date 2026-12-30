# Save System/Technical

<!-- infobox Slots=`$a000`, `$a050`, `$a0a0`; Slot size=80 bytes; Save=`02:61b3` SaveCurrentGame; Load=`02:6245` LoadSelectedSlot; Boot check=`02:6282` VerifySaves -->

How saved games work in the USA/Europe version. For a general description see
[Save System](Save-System.md).

## Memory layout

| Address | Contents |
|---|---|
| `$a000`, `$a050`, `$a0a0` | slots 1-3 |
| `$a100`, `$a150`, `$a1a0` | first backup of each slot |
| `$a200`, `$a250`, `$a2a0` | second backup of each slot |
| `$a300` | working save of the running game, same layout |

The rest of the 8 KiB holds level data while a level runs. `hSaveSlot` is the offset of
the slot in use: `$00`, `$50` or `$a0`.

## Slot

| Offset | Size | Contents |
|---|--:|---|
| `$00` | 2 | checksum, big endian: 16-bit sum of the other 78 bytes |
| `$02` | 1 | leading Kong, 0 Diddy, 1 Dixie |
| `$03` | 1 | 1 = partner present |
| `$04`, `$05` | 2 | world, map node |
| `$06` | 3 | play time: hours (at most 99), minutes, seconds, BCD |
| `$09`, `$0a`, `$0b` | 3 | Banana Coins, Kremkoins, DK Coins, BCD |
| `$0c` | 1 | no use found |
| `$0d` | 8 | world flags, indexed by `hWorld` |
| `$15` | 50 | level flags, 46 used |
| `$47` | 9 | not used |

Offsets `$02`-`$0c` are a copy of `$ffac`-`$ffb6`.

## Flags

| Bit | Level flags | World flags |
|--:|---|---|
| 0 | cleared | last level cleared |
| 1 | DK Coin found | all DK Coins found |
| 2 | Kremkoin of a boss taken (K. Rool Duel only) | Funky's Flights paid |
| 3 | bonus stage 1 won | free save at Kong Kollege used |
| 4 | bonus stage 2 won | Klubba paid (world 0 only) |
| 5 | bonus stage 3 won, no level has one | - |
| 6 | all bonus stages won, also set when a level without any is cleared | all bonus stages won |
| 7 | first cleared with Dixie in the lead | tested by the map but never set |

`UpdateWorldFlags` (`02:7750`) recomputes bits 1 and 6 of the world flags when a map is
loaded.

## Saving and loading

1. `SaveCurrentGame` copies the working save and the progress variables to the slot,
   computes the checksum and writes the slot three times. It is called from Kong Kollege
   and from `AutoSaveAfterEnding` (`02:5ec1`).
2. At boot `VerifySaves` checks the slots. If all three copies of a slot are bad, the main
   copy is cleared.
3. `LoadSelectedSlot` copies the slot back. If the saved world is not 0 it sets `hWorld`
   to 0 and the node to the entrance of that world.
4. `StartSession` (`05:4090`) sets 5 lives, 0 bananas and 0 Banana Coins, then
   `ApplyCheats` (`05:412c`) runs.

`LevelFailed` (`00:0363`) stores the level flags before it takes the life, so bonus wins
and DK Coins survive a lost life.

## File select

`FileSelectScreen` (`02:5ee2`) reads the main copies only and does not check them again.
`DrawFilePercent` (`02:60e8`) returns A = 1 for a slot with a count of 0, which is then
shown as empty. `ConfirmErase` (`05:64d3`) erases only if Start is pressed alone.

## Errors and unused data

- **Backups are not restored.** `CopySaveSlot` (`02:62cc`) begins with `pop bc` and
  `push bc`. This replaces the destination by its own return address, so the copy goes to
  ROM. In a test a damaged slot with two good backups stayed damaged.
- **Banana Coins** are loaded and then cleared at `05:4097`.
- **The map node** is loaded and then replaced. It is kept only for world 0, the state
  written by the automatic save.
- **Unused space:** 9 bytes at the end of each slot and four level flag bytes beyond level
  `$2d`.
- **Test routine:** see `DebugUnlockSlot1` in
  [Unused Content/Technical](Unused-Content--Technical.md).

<!-- category Technical articles -->
<!-- category Systems -->
