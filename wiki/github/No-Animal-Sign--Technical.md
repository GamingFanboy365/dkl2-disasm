# No-Animal Sign/Technical

<!-- infobox Object type=`$1e`; Init=`03:55e1`; Update=`03:5605`; Contact class=0; Sprite set=`$72`, 1 frame; Spawn records=`10:6490`-`10:64e0`, 11 -->

How the No-Animal Sign works in the USA/Europe version. For a general description see
[No-Animal Sign](No-Animal-Sign.md).

## Trigger

The sign does not use the contact test. In every frame `UpdateNoAnimalSign` checks:

1. The player is up to 20 pixels past the sign, to the right for facing 0 and to the left
   for facing 1.
2. The sign is no more than 20 pixels above the player. There is no limit in the other
   direction.
3. The character is 2 to 7, the animals or the skull cart, and matches parameter 3 if that
   is not 0.
4. The player is not dying (state `$14`).

Then the slot state becomes 1, which ends all further tests, the reward is spawned 32 pixels
ahead and 16 pixels higher, and `SetPlayerCharacterFar` loads `hLeadKong`. A rider of the
skull cart is first moved 30 pixels up and 20 pixels to the left (`03:5698`).

## Parameters

| Parameter | Meaning |
|--:|---|
| 0 | facing |
| 1 | type of the reward, `$ff` for none |
| 2 | parameter of the reward |
| 3 | character that is affected, 0 for all |

| Record | Facing | Reward | Character | Placed |
|---|--:|---|---|--:|
| `10:6490` | 0 | none | all | 15 |
| `10:6498` | 0 | Red Balloon | all | 2 |
| `10:64a0` | 0 | DK Coin | all | 0 |
| `10:64a8` | 0 | Banana Coin | all | 9 |
| `10:64b0` | 0 | banana bunch | all | 3 |
| `10:64b8` | 1 | none | all | 12 |
| `10:64c0` | 0 | none | Rambi | 1 |
| `10:64c8` | 0 | none | Squawks | 0 |
| `10:64d0` | 0 | none | Enguarde | 0 |
| `10:64d8` | 0 | none | Squitter | 2 |
| `10:64e0` | 0 | none | Rattly | 1 |

## Placement

39 signs are in 24 levels. Six more are in the warp room shared by Mainbrace Mayhem and
Topsail Trouble and in bonus rooms of Topsail Trouble, Bramble Blast, Barrel Bayou, Parrot
Chute Panic and Lava Lagoon.

## Unused

The sign with a DK Coin and those for Squawks and Enguarde are complete but not placed. A DK
Coin from a sign would have been stored like one in the open, as it has the same type.

<!-- category Technical articles -->
<!-- category Items and objects -->
