# Squitter/Technical

<!-- infobox Character=5; State table=`02:472b`; Animation table=`02:4783`; Acceleration=`$03`, on ice `$33`; Sprite sets=`$5d`, `$5e`; Web=object `$22`, set `$63` -->

How Squitter works in the USA/Europe version. For a general description see
[Squitter](Squitter.md).

## States

Squitter has little code of his own. Running (`02:47db`) continues in Rambi's handler,
jumping and falling use Diddy's (`02:4ccd`, `02:4d25`), landing is shared with Rambi
(`02:46ba`). His speeds are therefore `$19` and `$23` on the ground, `$23` or `$28` in a
jump and `$1e` while falling.

`05:52a8` clears his stomp and roll bits on every frame, and he never gets the strong attack
bit without invincibility.

## Shooting

`UpdateWebShot` (`05:603a`) runs outside the state machine. A new press of B spawns object
`$22` if

- `wAttackCooldown` is 0. It is set to `$22` (34 frames) at each attempt.
- the state is below `09`, which excludes bounces, knockback and barrels.

| Web property | Value |
|---|---|
| X speed | 40, plus his own speed if he moves the same way |
| Y speed | -20 with Up, 20 with Down, else 0. Constant, no gravity |
| Life | 34 frames (slot timer `$11`) |
| Contact class | d, a strong attack |

A hit removes the web. In an emulator test it defeated a Zinger, a Kruncha, a Spiny and a
Klampon. Against a ceiling, or near the top of the map, the web loses its vertical speed.

## Platforms

While the web flies, Select changes it (`03:5263`):

1. Every open platform gets state 3 and starts to close.
2. The web gets state 1, contact class 8 (solid) and the slot timer `$96`, 300 frames. It
   moves 5 pixels down.
3. `WebOpenAnim` (`03:52d1`) shows frames 1 to 3.
4. At the end `WebCloseAnim` (`03:52da`) flickers and removes the object.

## Placement

Nine animal barrels (type `$1d`, parameter 5, record `10:5f70`): seven in six levels, one in
room `20` (Animal Antics) and one in room `2e` (Barrel Bayou). Signs that only accept
Squitter (parameter 3 = 5, record `10:64d8`) stand in Animal Antics and Toxic Tower.

## Unused content

- **State `04`** is a stub: the handler (`02:4810`) is a single `ret` and the script
  (`02:4811`) goes back to state `00`. B enters it when he stands, without a visible effect.
- **Script `02:49af`** in the middle of Rattly's scripts walks with Squitter's set `$5d` at
  speed 25. No table points to it.
- **States `23` and `24`** (swimming) cannot be reached.

<!-- category Technical articles -->
<!-- category Characters -->
