# Crate/Technical

<!-- infobox Object type=`$27`; Init=`03:5d01`; Update=`03:5d0a`; Contact class=9, d when thrown; Sprite set=`$6b`, 4 frames; Spawn record=`10:5f90` -->

How the crate works in the USA/Europe version. For a general description see
[Crate](Crate.md).

`InitCrate` calls `InitTntBarrel` and starts `CrateAnim` (`03:5d18`), which only selects set
`$6b`. `UpdateCrate` passes the same values to `UpdateCarriable` as a plain barrel does:
frame 0 at rest, frame 3 when lifted, the light breaking sound and `BarrelBreakAnim`.
Everything on the [Barrel](Barrel--Technical.md) page about lifting, throwing and hitting
applies without a change.

The two objects differ only in type, update index and sprite set. The crate has no frame
that is unused, because its set ends with the last step of lifting. Its broken pieces are
those of the barrels, set `$43`.

The hit box entry of set `$6b` is zero. It is never needed, as the player test skips class 9
and the test for thrown objects uses fixed distances.

All four placed crates use the only record. It has no parameters.

<!-- category Technical articles -->
<!-- category Items and objects -->
