# Cheat Codes/Technical

<!-- infobox Input=`05:40a6` CheckCheatInput; Codes=`05:411d`; Effect=`05:412c` ApplyCheats; Flags=`hCheats` (`$fff9`); Buffer=`wCheatBuffer` (`$d100`) -->

How the cheat codes work in the USA/Europe version. For a general description see
[Cheat Codes](Cheat-Codes.md).

## Input

`CheckCheatInput` is called once per frame from the file select loop (`02:5f77`).

1. If neither Left nor Right is held, the buffer is cleared.
2. Otherwise new presses of A, B, Select and Start (mask `$0f`) are added to
   `wCheatBuffer`, a count followed by up to 10 values. `wJoyPressed` is cleared, so the
   menu does not react.
3. After more than 10 presses the buffer is cleared.
4. The buffer is compared with the three codes. The count has to be 4, so extra presses
   before a code make it fail.
5. A match sets a bit in `hCheats` and plays effect `$0e`.

| Code (`1` = A, `2` = B) | Bit | Effect in `ApplyCheats` |
|---|--:|---|
| `1 1 2 2` | 0 | lives = `$32` (50, binary) |
| `2 2 1 1` | 1 | Banana Coins = `$40` (BCD) |
| `1 2 1 2` | 2 | Kremkoins = `$47` (BCD) |

## Effect

`hCheats` is set to 0 when the file select screen opens. `ApplyCheats` runs at the end of
`StartSession` (`05:4090`), after the save was loaded and lives and Banana Coins were
reset. It overwrites the counters.

The Kremkoin counter is part of the save slot, so the next save keeps the 47.
`DrawFilePercent` counts level flags and not Kremkoins, and bit 4 of the flags of world 0
is set only by paying Klubba. The code replaces the coins but none of these flags.

The same input check runs on the screen that confirms a save in Kong Kollege. It has no
effect there, because no session starts afterwards.

<!-- category Technical articles -->
<!-- category Systems -->
