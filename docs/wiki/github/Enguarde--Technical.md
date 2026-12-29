# Enguarde/Technical

<!-- infobox Character=4; State table=`02:4246`; Animation table=`02:429e`; Acceleration=`$15`, under water `$05`; Sprite set=`$61`, 16 frames -->

How Enguarde works in the USA/Europe version. For a general description see
[Enguarde](Enguarde.md).

## States

| State | Handler | Notes |
|--:|---|---|
| `00` | `02:4337` | swim |
| `01` | `02:440d` | turn |
| `02` | `02:4430` | stab, X speed 35 |
| `03` | `02:42f6` | charge up while Select is held |
| `04` | `02:4430` | dash, X speed 63 |
| `16`, `2b` | `02:440d` | knocked back, partner lost |

He has no states for jumping, falling or landing, and states `23` and `24` are empty.

## Movement

The forward target is `$1e` (30). `EnguardeVerticalMove` (`02:4399`) eases the vertical
target by one unit per frame towards 30 up or 30 down. It also works during a stab or a
dash. Without a direction the target is `$ba`, which cancels gravity.

## Attacks

- **Stab:** A, or an enemy in front. `FindAttackTarget` (`02:5b16`) looks for an object with
  contact class 2 to 7, e or f, less than 40 pixels ahead and less than 16 above or below,
  and starts state `02` by itself. An emulator run with a Flotsam showed the stab starting
  without a button.
- **Dash:** the charge-up script (`02:4312`) needs 36 steps before the loop counter
  becomes 1. Select is only accepted while no direction is held. Released later, it starts
  state `04`, which lasts 57 steps.

`05:52c4` sets the strong attack bit (bit 6 of `wPlayerFlags`) only in states `02` and `04`.
In all other states he has neither the stomp nor the roll bit, so any contact with class 2
to 5 hurts.

## Transformation

`UpdateAnimalBarrel` (`03:5930`) treats character 4 separately: it sets his target Y speed
to `$ba` so that he hovers instead of sinking out of the broken barrel.

## Placement

Ten animal barrels (type `$1d`, parameter 4, record `10:5f68`) in the four water levels. Of
their nine signs, three give a banana bunch and one a Red Balloon. Room `3d` (Lava Lagoon)
has a sign near its start for an Enguarde who enters the bonus stage.

## Unused content

- **Frame 14 of set `$61`** (`0f:63c0`), a side view, is shown by no script.
- **Sign for Enguarde only** (record `10:64d0`, type `$1e` with animal 4) is never placed.

<!-- category Technical articles -->
<!-- category Characters -->
