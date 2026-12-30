# Zinger/Technical

<!-- infobox Object types=`$14` vertical, `$15` horizontal, `$38` circling, `$59` King Zing's; Init=`03:6b3d`, `03:6b4a`, `03:6b5f`, `03:45cb`; Update=`03:6b6c`, `03:6b77`, `03:6b85`, `03:45d8`; Contact class=5; Sprite set=`$1e`, 11 frames; Spawn records=`10:5cb0`, 22 -->

How the Zinger works in the USA/Europe version. For a general description see
[Zinger](Zinger.md).

All four types have contact class 5: every touch hurts, and `CheckDefeated` accepts only a
strong attack (bit 3 of slot byte `$17`). The hit box is small, 4 pixels in each direction.
The wings use frames 0-7, the turn frame 8, `ZingerDefeatAnim` (`03:6ba2`) frames 9 and 10.

## Vertical and horizontal

Type `$14` uses `InitVerticalPatrol` with speeds of 8 up and down. With no range and speed 0
it hovers. Type `$15` uses `InitWalker` without gravity and flies at speed 10.

## Circling

`InitCircularMotion` (`03:7637`) reads five parameters:

| Parameter | Meaning | Values in the ROM |
|--:|---|---|
| 0 | facing | 1 |
| 1 | start angle, `$00` = right, `$40` = below, `$80` = left | `$00`, `$40` |
| 2 | end angle, same as the start for a full circle | `$00`, `$80`, `$c0` |
| 3 | how often the table value is halved: 2 gives a radius of 64 pixels, 3 gives 32 | 2, 3 |
| 4 | angle step per frame | 1, -1 |

The start position is a point on the circle, not its centre. `UpdateCircularMotion`
(`03:76ec`) adds the step, calls `GetSinCos` (`00:0617`) and reverses the step at the end
angles. A full circle takes 256 frames, a half circle 128 each way.

## King Zing's Zingers

`UpdateKingZing` (`05:72a9`) creates one at his position on every 128th frame of
`wFrameCounter` once his script has switched this on. `KingZingZingerAnim` (`03:45e1`) shows
a puff for 12 frames, the Zinger for 192, a puff for 24, and removes the object. It does not
move. The class is 5 from the first frame of the puff on.

## Placement

| Type | Setting | Placed |
|--:|---|--:|
| `$14` | hovers | 291 |
| `$14` | one cell up and down | 153 |
| `$14` | two cells up and down | 19 |
| `$15` | one cell to each side | 112 |
| `$15` | two cells to each side | 6 |
| `$38` | full circle, radius 32 | 4 |
| `$38` | half circle on the left (step 1), radius 32 | 1 |
| `$38` | half circle on the right (step -1), radius 32 | 2 |

588 in total: 530 in 32 levels and 58 in 15 rooms. The hovering ones have three records that
differ in the height inside the cell: `10:5cb0`, `10:5d50` and `10:5d58`.

## Unused settings

- Nine of the 12 circling records, among them all with the larger radius and all half
  circles from `$00` to `$80`.
- `10:5cd8`, `10:5ce0` and `10:5ce8` of the horizontal type.

<!-- category Technical articles -->
<!-- category Enemies -->
