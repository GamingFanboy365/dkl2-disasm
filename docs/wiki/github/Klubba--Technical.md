# Klubba/Technical

<!-- infobox Object type=`$47`; Init=`03:4935`; Update=`03:493d`; Contact class=0; Sprite set=`$7d`, 3 frames; Screen=`02:6565`; Music=`$1c` -->

How Klubba and his screen work in the USA/Europe version. For a general description see
[Klubba](Klubba.md).

## Object

`ShowKlubbasKiosk` (`02:6565`) spawns him at X = `$14`, Y = `$5c`. The update routine is a
single `ret`. `KlubbaAnim` (`03:493e`) shows frames 0 and 1, rests on frame 2 for 48 steps,
goes back over frame 1 and starts again.

## Paying with Kremkoins

The shop routines know only Banana Coins. `SwapCoinCounters` (`02:6683`) exchanges
`hBananaCoins` and `hKremkoins` before the shop starts and again when it ends, so the
ordinary code charges Kremkoins. The price in `wMapAtNode` is `$47`, BCD for 47.

Bit 4 of the flags of world 0 stores the payment. When it is set, the first option becomes
"enter" and costs nothing.

47 is also the maximum: 46 bonus stages award a Kremkoin (object `$53` with parameter 1) and
`KRoolDropKremkoin` (`05:6780`) drops one in K. Rool Duel. The record for a Kremkoin lying
in a level (`10:5ea0`) is never placed. The cheat A B A B sets the counter to 47 directly.

## Texts

| Data | First text |
|---|---|
| greetings | `02:6ddf` |
| farewells | `02:6e92` |
| refusals | `02:6f30` |
| options | `02:6d9b` pay, `02:6db1` leave, `02:6dc1` enter |

## Placement

Map nodes of type `$82`: node 5 of the main map and node 0 of the Lost World. If `hWorld` is
not 0 the routine shows no screen. It sets `hWorld` to 0 and `hMapNode` to 5, which puts the
Kongs on the kiosk of the main map.

<!-- category Technical articles -->
<!-- category Characters -->
