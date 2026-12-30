# K. Rool Duel/Technical

<!-- infobox Level id=`$2d`; Header address=`10:43f1`; Map address=`17:5f56`; Size=8 x 7 cells; Tileset=10 (dungeon); Music=`$23`; Object set=10 -->

How the level K. Rool Duel is stored in the USA/Europe version. For a general description
see [K. Rool Duel](K-Rool-Duel.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$2d`, 8 x 7 cells at `17:5f56` |
| 1-2 | tileset, object set | 10 (dungeon), 10 |
| 3 | flags | `00` none |
| 4 | song | `$23`, used by all seven boss levels |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$02`, horizontal wind, list 2 (no zones) |
| 7-8 | start | (4,5) |
| 9-10 | after the Star Barrel | (4,5), unused: no Star Barrel is placed |
| 11-16 | return from exits | none |
| 17-19 | rooms | none |

## Objects

Boss levels have a single placed object. Everything else is spawned by its script.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$43` | King K. Rool | 1 | - | (6,5) |

## Notes

- `KRoolScript` (`05:685d`) has five rounds, one hit each. Shots come from the table at
  `05:66e7` (speed, object). Row 0 is a barrel (type `$2f`). Broken in the air by a
  stomp, it leaves a cannonball in boss levels (`03:5fd7`).
- While he inhales (120 frames, `05:664e`) a cannonball that reaches him counts as the
  hit. A miss repeats the round.
- A DK Barrel drops after hit 3. Round 4 fires at different heights, round 5 uses bouncing
  cannonballs (type `$5e`).
- After hit 5 `KRoolDropKremkoin` (`05:6780`) drops a Kremkoin, unless bit 2 of the level
  flags says it was taken before.
- Header byte 6 selects wind list 2, which holds no zones (`05:4b11`). It is there so that
  the inhaling can write the wind speeds.

<!-- category Technical articles -->
<!-- category Levels -->
