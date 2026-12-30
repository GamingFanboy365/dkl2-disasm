# Klubba's Kiosk/Technical

<!-- infobox Routine=`02:6565` ShowKlubbasKiosk; Map node type=`$82`; Song=`$1c`; Object type=`$47`; Price=`$47` (BCD) Kremkoins -->

How Klubba's Kiosk works in the USA/Europe version. For a general description see
[Klubba's Kiosk](Klubbas-Kiosk.md).

## Routine

`ShowKlubbasKiosk` uses the shop engine described in
[Funky's Flights/Technical](Funkys-Flights--Technical.md). The engine only knows Banana
Coins, so `SwapCoinCounters` (`02:6683`) exchanges the two counters before the shop runs
and again afterwards.

Payment sets bit 4 of the flag byte of world 0. While the bit is set the free variant of
the first option is shown. Entering sets `hWorld` to 6.

If the kiosk is opened from world 6, the routine only returns the Kongs to node 5 of the
main map.

## Access

The kiosk is node 5 of the main map, connected to node 3 (Gloomy Gulch) only. `IsPathOpen`
(`02:75a6`) opens the path when node 3 is cleared. No map node has type `$88`, the type an
entrance of world 6 would have.

## Sources of Kremkoins

| Source | Kremkoins |
|---|--:|
| object type `$53` with parameter 1 in bonus rooms | 46 |
| `KRoolDropKremkoin` (`05:6780`), state 13 of K. Rool in level `$2d` | 1 |

K. Rool's Kremkoin is dropped only while bit 2 of the level flags is clear. Collecting it
sets that bit, because `UpdateCoin` treats a Kremkoin in a boss level differently
(`03:66ef`-`03:66fa`).

The cheat (bit 2 of `hCheats`) writes `$47` to the Kremkoin counter, exactly the price.

<!-- category Technical articles -->
<!-- category Systems -->
