# Kong Kollege/Technical

<!-- infobox Routine=`02:6308` ShowKongKollege, `02:630d` RunKongKollege; Map node type=`$81`; Song=`$0c`; Object type=`$2d` -->

How Kong Kollege works in the USA/Europe version. For a general description see
[Kong Kollege](Kong-Kollege.md).

## Routine

`RunKongKollege` is entered with the starting value of `wShopState` in A, normally 0 for
the greeting. It uses the shop engine described in
[Funky's Flights/Technical](Funkys-Flights--Technical.md).

| Item | Value |
|---|---|
| Price | 2 Banana Coins (BCD) |
| First save | free while bit 3 of the world's flag byte is clear. The bit is set by the save and is part of the save data |
| Service | `SaveAndShowFile` (`02:5ed5`) |

`SaveAndShowFile` calls `SaveCurrentGame` (`02:61b3`) for the slot in `hSaveSlot`, then
opens the file select screen with A = 1. That mode shows only the saved file with a
caption. The screen also calls `CheckCheatInput`, but the codes have no effect there,
because `ApplyCheats` runs only at the start of a session.

## Text

Two of the strings (near `02:6c72`) have no `$ff` at the end. They still work, because
`PrintString` (`00:0552`) also stops at any byte below `$20`, and the line count of the
next message is such a byte.

## Unused content

`ShowKongKollegeRepeat` (`02:630b`) is a second entry in front of `RunKongKollege` that
loads A = 1. This would skip the greeting and take two saved registers from the stack that
no caller has put there. Nothing calls it.

<!-- category Technical articles -->
<!-- category Systems -->
