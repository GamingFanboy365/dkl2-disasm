# Invincibility Barrel/Technical

<!-- infobox Object type=`$1b`; Init=`03:57ea`; Update=`03:57f2`; Contact class=0; Sprite set=`$70`, frame 4; Spawn record=`10:5f48` -->

How the Invincibility Barrel works in the USA/Europe version. For a general description see
[Invincibility Barrel](Invincibility-Barrel.md).

## Effect

On contact the barrel breaks and `UpdateInvincibilityBarrel` writes two values:

- `wInvincibleTimer` (`$df30`) becomes `$ff`. It drops by one every second frame, which
  makes about 510 frames.
- Bit 6 of `wPlayerFlags` (`$df12`) is set, the strong attack that Rambi also uses. Contact
  classes 1 to 7 and e then do no harm, and the enemies that are touched get the strong
  attack bit.

An ordinary hit sets the same timer to `$4b` and leaves bit 6 alone. At timer value 1 bit 6
is cleared (`05:527c`).

## Where the timer is tested

| Routine | Effect while it runs |
|---|---|
| player hit (`05:50f4`) | returns at once |
| `UpdateRisingLiquid` (`05:4597`) | the liquid does not rise |
| `HandlePlayerContact` (`05:4e7c`) | touching the liquid is ignored |

The effect on the liquid also follows an ordinary hit, for about 150 frames.

## Sprite

The barrel shares set `$70` with four other barrels that carry a symbol.

| Frame | Symbol | Object |
|--:|---|---|
| 0, 1 | cross, check mark | [Track Switch](Track-Switch.md) |
| 2 | minus sign | **unused** |
| 3 | light rays | [Light Barrel](Light-Barrel--Technical.md) |
| 4 | exclamation mark | this barrel |
| 5 | Krockhead face | [Krockhead Barrel](Krockhead-Barrel--Technical.md) |

## The unused minus barrel

Frame 2 (`0f:7b00`) is a finished drawing, but no animation script selects it, and no object
handler fits it. Its purpose is unknown.

<!-- category Technical articles -->
<!-- category Barrels -->
