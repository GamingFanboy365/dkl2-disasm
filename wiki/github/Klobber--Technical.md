# Klobber/Technical

<!-- infobox Object type=`$24`; Init=`03:4f28`; Update=`03:4f56`; Contact class=9 or 7 as a barrel, e running; Sprite sets=`$6a` barrel, `$0b`, 9 frames, `$0c`, 6 frames; Spawn record=`10:5bc0`, 1 -->

How the Klobber works in the USA/Europe version. For a general description see
[Klobber](Klobber.md).

The object has no parameters. Its mode is byte 0 of the extra data (`wObjectExtra`).

| Mode | Class | Behaviour |
|--:|---|---|
| 0 | 9, or 7 | barrel, sprite set `$6a` like the real one |
| 1 | 0 | wakes, 36 frames, `KlobberWakeAnim` (`03:50cf`) |
| 3 | e | runs, `KlobberWalkAnim` (`03:50c1`) |
| 2 | 0 | hides, 30 frames, `KlobberHideAnim` (`03:50e1`) |

`SetKlobberBarrelClass` (`03:50af`) picks class 9 (can be picked up) for the Kongs and 7 for
animals.

## As a barrel

It wakes when the slot timer is 0 and the player is less than 90 pixels away horizontally.
The height is not checked. In the hands or in flight `UpdateCarriable` (`03:7153`) does the
work and the timer is held at 80. After it was hit the timer also starts at 80, which lasts
160 frames. A strong attack on the barrel breaks it (`BarrelBreakAnim`). A thrown Klobber
counts as defeated.

## Running

`KlobberChase` (`03:4fe9`) changes the target X speed by 1 per frame towards the player, by
2 while it still points the other way, up to 35. Only a Klobber on the ground is steered. At
a wall the target speed is 0. Contact is handled in this order:

- **Strong attack or stomp:** mode 2.
- **Anything else, rolls included:** the Klobber recoils with X speed 30 and Y speed -40,
  and class e knocks the player back without damage.

## Details

- `InitKlobber` stores 5 in extra byte 1, after three `inc a` that the next load overwrites.
  `UpdateKlobber` does not read this byte.
- At `03:5043` the wall test reads the contact byte instead of the terrain byte while the
  player is in state `16` (knocked back). The bit tested there means "stomped".

## Placement

67 in 12 levels, all from the single record.

<!-- category Technical articles -->
<!-- category Enemies -->
