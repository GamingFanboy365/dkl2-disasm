# Kruncha/Technical

<!-- infobox Object type=`$03`; Init=`03:70ab`; Update=`03:70c8`; Contact class=6 calm, 5 angry; Sprite sets=`$15`, 11 frames, `$16`, 6 frames, `$17`, 1 frame; Spawn records=`10:5a48`, 8 -->

How Kruncha works in the USA/Europe version. For a general description see
[Kruncha](Kruncha.md).

## Contact

`InitKruncha` sets up a walker with `InitWalker` (`03:7513`), clears the slot timer and
picks contact class 6. `UpdateKruncha` sets the class again in every frame: 6 while the slot
timer is 0, else 5. `CheckDefeated` accepts only a strong attack for both.

| Class | Effect on the player |
|--:|---|
| 6 | knocked back, no damage |
| 5 | damage |

Any contact while the timer is 0 starts `KrunchaAngryAnim` through `PlayAnimIfTouched`, not
only a stomp or a roll.

## The anger script

`KrunchaAngryAnim` (`03:712b`) shows set `$16` for 42 frames with speed 0, sets the slot
timer to 120 and jumps back to the walk. The timer drops every second frame, so it lasts 240
frames. During the 42 frames the class is still 6, and another touch starts the script
again.

`KrunchaAnim` (`03:7103`) reads the timer in its loop:

- **Speed.** It starts with 10 and sets 20 while the timer runs. Nothing sets 10 again when
  the timer ends. That happens only when the script restarts, which is after a turn.
- **Steps.** `anim_unless_timer` skips frames 2, 5 and 8 of the 11 while the timer runs, so
  the legs move faster.

`KrunchaDefeatAnim` (`03:7145`) shows the single frame of set `$17`.

## Placement

| Movement | Range | Placed |
|---|---|--:|
| 1, fixed line | two cells to each side | 18 |
| 2, on the floor | two cells to each side | 4 |
| 2, on the floor | one cell to each side | 2 |
| 3, turns where the flat floor ends | - | 12 |

36 in 13 levels, all facing left.

## Unused settings

Movement 1 with a range of one cell (`10:5a50`), movement 0 (`10:5a68`) and both records
that face right (`10:5a78`, `10:5a80`) are not placed.

<!-- category Technical articles -->
<!-- category Enemies -->
