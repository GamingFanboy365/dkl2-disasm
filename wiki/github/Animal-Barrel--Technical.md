# Animal Barrel/Technical

<!-- infobox Object type=`$1d`; Init=`03:5904`; Update=`03:5930`; Contact class=a (enter); Sprite set=`$73`, 5 frames; Spawn records=`10:5f58`, 5 -->

How the Animal Barrel works in the USA/Europe version. For a general description see
[Animal Barrel](Animal-Barrel.md).

## Parameter

The only parameter is the number of the character. The sprite frame is that number minus 2.

| Parameter | Character | Placed |
|--:|---|--:|
| 2 | Rambi | 5 |
| 3 | Squawks | 11 |
| 4 | Enguarde | 10 |
| 5 | Squitter | 9 |
| 6 | Rattly | 6 |

These 41 include three in the rooms `1A`, `20` and `2E`.

## Change

`PlayerEnterBarrel` (`05:501b`) puts the player into state `$17` and sets the slot state
to 1. Then:

1. `AnimalBarrelChangeAnim` (`03:597c`) shakes the barrel sideways with growing speeds from
   4 to 18 and sets the slot state to 3 at the end.
2. `UpdateAnimalBarrel` puts the player back into state 0 and compares the character with
   the parameter. If they are equal, it sets `hPartnerPresent` to 1.
3. For Enguarde it sets the target Y speed to -70, which cancels gravity.
4. `SetPlayerCharacterFar` (`00:04c4`) loads the new character.
5. The barrel breaks with the same script as all others.

The way back is the [No-Animal Sign](No-Animal-Sign--Technical.md), which uses the same
routine with `hLeadKong`.

<!-- category Technical articles -->
<!-- category Barrels -->
