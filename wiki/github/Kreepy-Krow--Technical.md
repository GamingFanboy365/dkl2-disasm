# Kreepy Krow/Technical

<!-- infobox Level id=`$2a`; Header address=`10:43b5`; Map address=`17:63e0`; Size=6 x 22 cells; Tileset=0 (rigging); Music=`$23`; Object set=0 -->

How the level Kreepy Krow is stored in the USA/Europe version. For a general description
see [Kreepy Krow](Kreepy-Krow.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$2a`, 6 x 22 cells at `17:63e0` |
| 1-2 | tileset, object set | 0 (rigging), 0 |
| 3 | flags | `00` none |
| 4 | song | `$23`, used by all seven boss levels |
| 5 | liquid row | `$ff`, none |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (2,20) |
| 9-10 | after the Star Barrel | (5,20), unused: no Star Barrel is placed |
| 11-16 | return from exits | none |
| 17-19 | rooms | none |

## Objects

Boss levels have a single placed object. Everything else is spawned by its script.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$0d` | Barrel cannon | 1 | `00 03 00 00 00 00` still, fires up by itself | - |
| `$44` | Krow | 1 | - | (5,18) |

Byte 1 of a barrel cannon is the row of `LaunchTable` (`03:6519`), see
[Barrel Cannon/Technical](Barrel-Cannon--Technical.md).

## Notes

- `InitKrow` (`05:6a4f`) picks the ghost version because `hWorld` is not 1. The script is
  at `05:6f22`, the state table at `05:6d0a`. Krow takes four hits.
- Each round sends four Mini-Neckies (type `$5a`) from alternating sides, spaced 60, 50,
  40 and 30, then one egg (`$4e`). Once stomped or at rest it becomes a throwable egg
  (`$50`).
- After the second hit two hooks (`$0f`) are spawned (`05:6e43`) and Krow drops eggs of
  type `$4f`. The barrel cannon at (2,6) leads to the upper arena, where rounds 3 and 4
  use a faster swoop.
- On defeat (`05:6ee2`) `BossDefeatedReward` (`05:6c64`) spawns a Banana Coin.

<!-- category Technical articles -->
<!-- category Levels -->
