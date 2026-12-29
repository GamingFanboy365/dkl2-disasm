# TNT Barrel/Technical

<!-- infobox Object type=`$0e`; Init=`03:6090`; Update=`03:60aa`; Contact class=9, d when thrown; Sprite set=`$3e`, 5 frames; Spawn record=`10:5ed8` -->

How the TNT barrel works in the USA/Europe version. For a general description see
[TNT Barrel](TNT-Barrel.md).

## Same as a barrel

`UpdateTntBarrel` hands `UpdateCarriable` the same values as `UpdateBarrel` does:
`BarrelBreakAnim`, frame 0 at rest, frame 3 when lifted and the light breaking sound. The
test against other objects (`05:41eb`) has one fixed box for all thrown objects, so there is
no larger blast. The rest is on the [Barrel](Barrel--Technical.md) page.

The hit box entry of set `$3e` is larger than that of the plain barrel (`14 24` against
`11 20`). It has no effect, because the test of the player against objects skips class 9.

## Common start for others

`InitTntBarrel` doubles as the init routine of all carriable objects: barrel, rolling
barrel, crate, chest, cannonball and [Krow](Krow--Technical.md)'s egg call it and then
choose their own script.

It sets bit 0 (terrain collision) of slot byte `$16` twice in a row. The second instruction
was probably meant to set bit 1, gravity. The barrel stays where it is placed, so this does
not show, and gravity is switched on when it is thrown.

## Unused frame

Frame 4 (`0c:4c60`) shows the barrel tipped beyond its end-on view. The lifting code stops
at frame 3.

<!-- category Technical articles -->
<!-- category Barrels -->
