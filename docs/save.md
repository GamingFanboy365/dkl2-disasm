# Save format

The cartridge has 8 KiB of battery RAM. Saving uses `$A000`-`$A34F`; the rest holds level data while playing.
The code is in bank `$02`, `$6195`-`$6307`.

## Layout

| Address | Contents |
|---|---|
| `$A000`, `$A050`, `$A0A0` | Slots 1-3, 80 bytes each (`sSaveSlots`) |
| `$A100`, `$A150`, `$A1A0` | First backup of each slot |
| `$A200`, `$A250`, `$A2A0` | Second backup of each slot |
| `$A300` | Working save of the running game, same layout (`sGame`) |

`hSaveSlot` holds the offset of the slot in use: `$00`, `$50` or `$A0`.

## Slot

| Offset | Size | Contents |
|---|---|---|
| `$00` | 2 | Checksum, big endian: 16-bit sum of the 78 bytes that follow |
| `$02` | 1 | Leading Kong (0 Diddy, 1 Dixie) |
| `$03` | 1 | 1 = second Kong present |
| `$04` | 1 | World (0 = main map) |
| `$05` | 1 | Map node |
| `$06` | 3 | Play time: hours (at most 99), minutes, seconds, BCD |
| `$09` | 1 | Banana Coins, BCD |
| `$0A` | 1 | Kremkoins, BCD |
| `$0B` | 1 | DK Coins, BCD |
| `$0C` | 1 | Saved and loaded, no other use found |
| `$0D` | 8 | World flags, index = world number |
| `$15` | 50 | Level flags, index = level number; only 46 levels exist |
| `$47` | 9 | Not used |

Offsets `$02`-`$0C` are a copy of `$FFAC`-`$FFB6`. Lives and bananas are not saved: every session starts with
5 lives and 0 bananas (`StartSession`, 05:4090).

Level flags:

| Bit | Meaning |
|---|---|
| 0 | Cleared |
| 1 | DK Coin found |
| 2 | Kremkoin of the boss taken, only used in K. Rool Duel (`03:66ef`, `05:6780`) |
| 3, 4, 5 | Bonus stage 1, 2, 3 won |
| 6 | All bonus stages won. Also set when a level without any is cleared |
| 7 | First cleared with Dixie in the lead |

World flags:

| Bit | Meaning |
|---|---|
| 0 | Last level of the world cleared |
| 1 | All DK Coins of the world found |
| 2 | Funky's Flights paid once, free from now on |
| 3 | Kong Kollege used once; only the first save in a world is free |
| 4 | Klubba paid (world 0 only) |
| 6 | All bonus stages of the world won |
| 7 | Cleared by Dixie. Never set, see below |

Bits 1 and 6 are recomputed each time a map is opened (`UpdateWorldFlags`, 02:7750).

## Saving and loading

- `SaveCurrentGame` (02:61b3) copies the working save and the progress variables to the slot, computes the
  checksum and writes the slot three times. It runs in Kong Kollege and when an ending starts (02:5ec1).
- At boot `VerifySaves` (02:6282) checks the three slots.
- File select reads the main copies only and does not check them again.
- The percentage counts bits 0, 3, 4 and 5 of the level flags. 97 is shown as 100. Otherwise 1 is added from
  50 on, and 2 more from 75 on (02:60e8). A slot with a count of 0 is shown as empty.

## Bugs and unused data

- **The backups are never restored.** `CopySaveSlot` (02:62cc) starts with `pop bc` / `push bc`, which replaces
  the destination by its own return address. The copy goes to ROM addresses and has no effect. In an emulator
  test, a damaged slot 1 with two good backups stayed damaged after boot. When all three copies are bad, the
  main copy is cleared.
- **Banana Coins are saved for nothing.** `LoadSelectedSlot` (02:6245) loads them, then `StartSession` sets them
  to 0 (05:4097).
- **The map position is saved for nothing.** After loading, 02:6277-6281 replaces a world other than 0 by world 0
  and puts the Kongs on that world's node of the main map. The saved node only survives a save with world 0,
  which is what the automatic save before an ending writes. The main map has no Kong Kollege.
- **A world is never marked as cleared by Dixie.** For levels, 05:414e stores the leading Kong in bit 7. The world
  code at 05:4194-41a0 only sets bit 0. The map does check bit 7 of the world flags (02:7732), so cleared worlds
  always show the Diddy marker.
- **Debug leftover:** 02:5ea5 clears slot 1 and then writes 1 to `$A00D`-`$A03E`, which marks all worlds and the
  first 42 levels as cleared. Nothing calls it. It does not update the checksum.
