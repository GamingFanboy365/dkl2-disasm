# Star Barrel/Technical

<!-- infobox Object type=`$19`; Init=`03:5864`; Update=`03:5895`; Contact class=0; Sprite set=`$6e`, 8 frames; Spawn records=`10:5f40`, `10:5fe8` -->

How the Star Barrel works in the USA/Europe version. For a general description see
[Star Barrel](Star-Barrel.md).

## Touch

`UpdateStarBarrel` sets the slot state to 1, plays a sound, starts `BarrelBreakAnim` and
stores:

| Variable | Value |
|---|---|
| `hContinueLevel` | `hLevel` |
| `hContinueLetters` | `wKongLetters` |
| `hContinueCharacter` (`$ffa9`) | `wPlayerCharacter` |

The third is written here and cleared in bank `05`, but no code that reads it was found. The
restart uses the leading Kong.

## Restart

When a level is entered and `hContinueLevel` equals it, `RunLevel` loads the letters and
uses start position 1 of the level header. The position therefore does not come from the
barrel object. The barrel recognises the case by `wSpawningInitial`, which is set while the
objects around the start are created:

- `wFreezeTimer` is set to 35, so the player waits.
- `StarBarrelLaunchAnim` (`03:58d6`) shakes the barrel, plays a sound and breaks it. The
  slot state is 2 meanwhile, so the barrel cannot be touched again.

`hContinueLevel` is `$ff` when there is no restart point. It gets this value at the start of
a session (`05:4090`) and when a level target is hit.

## Parameter

| Value | Record | Placed | Meaning |
|--:|---|--:|---|
| 0 | `10:5f40` | 36 | the facing of the player is left alone |
| 1 | `10:5fe8` | 2 | the facing is reversed at a restart |

Value 1 is used in Bramble Scramble and Hornet Hole.

<!-- category Technical articles -->
<!-- category Barrels -->
