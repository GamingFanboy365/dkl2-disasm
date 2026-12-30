# DK Barrel/Technical

<!-- infobox Object type=`$1c`; Init=`03:581e`; Update=`03:5826`; Contact class=0; Sprite set=`$71`, 8 frames; Spawn record=`10:5f50` -->

How the DK Barrel works in the USA/Europe version. For a general description see
[DK Barrel](DK-Barrel.md).

## Behaviour

`UpdateDkBarrel` clears contact bit 0 when it is set. It returns if bit 0 of
`hPartnerPresent` is set, that is, if the partner is there. Otherwise it sets the slot state
to 1, plays a sound, starts `BarrelBreakAnim` (`03:60bb`), sets the partner bit and marks
the icon in the status bar for a redraw (`wPartnerIconDirty`).

The character of the player is not tested, so the barrel works for all animals and in the
skull cart.

`DkBarrelAnim` (`03:5857`) runs through the eight frames of a full turn without a stop.

The object has no parameters and a single record.

## Spawned by code

`KRoolDropBarrel` (`05:6769`), state 9 of the boss scripts, spawns the type at X `$90`, Y
`$70`. The state occurs once in the script of K. Rool Duel, after the third round, and once
in that of Krocodile Kore. No other code uses the type.

In boss levels `RunLevel` sets `hPartnerPresent` to 1 at the start, so the Kongs begin as a
pair.

## Placement

117 barrels in 39 levels, from one (Rickety Race, Dungeon Danger) to seven (Lockjaw's
Locker). None is placed in a bonus or warp room.

<!-- category Technical articles -->
<!-- category Barrels -->
