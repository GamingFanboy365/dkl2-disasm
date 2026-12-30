# Arctic Abyss/Technical

<!-- infobox Level id=`$06`; Header address=`10:40e5`; Map address=`19:59d4`; Size=71 x 40 cells; Tileset=2 (ice); Music=`$1e`; Object set=2 -->

How the level Arctic Abyss is stored in the USA/Europe version. For a general description
see [Arctic Abyss](Arctic-Abyss.md). Cells are 32 x 32 pixels, written (column,row).

## Header

| Byte | Field | Value |
|--:|---|---|
| 0 | map | `$06`, 71 x 40 cells at `19:59d4` |
| 1-2 | tileset, object set | 2 (ice), 2 |
| 3 | flags | `01` bit 0 ice physics |
| 4 | song | `$1e`, shared with Clapper's Cavern and Black Ice Battle |
| 5 | liquid row | 5 |
| 6 | wind | `$ff`, no wind |
| 7-8 | start | (3,26) |
| 9-10 | after the Star Barrel | (27,3) |
| 11-16 | return from exits | 0: (42,18), 1: (66,10) |
| 17-19 | rooms | 0: `0a`, 1: `0b` |

## Objects

Parameters are the bytes of the spawn record that matter, then their meaning. Speeds are
in 1/16 pixel per frame, ranges are counted from the marker.

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$04` | Spiny | 3 | `01 03` turns where the flat floor ends | - |
| `$08` | KONG letter | 1 | `00` K | (14,25) |
| `$08` | KONG letter | 1 | `01` O | (25,8) |
| `$08` | KONG letter | 1 | `02` N | (53,23) |
| `$08` | KONG letter | 1 | `03` G | (55,17) |
| `$09` | Banana Coin | 2 | - | (28,7), (55,37) |
| `$0a` | DK Coin | 1 | `02` | (47,1) |
| `$0b` | Banana bunch | 3 | - | (27,18), (52,23), (54,23) |
| `$11` | Level target | 1 | - | (53,4) |
| `$12` | Klampon | 1 | `01 03` turns where the flat floor ends | - |
| `$16` | Flotsam | 12 | `01 01 fe 02` fixed line, -2 to +2 cells | - |
| `$16` | Flotsam | 4 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$18` | Bonus barrel | 1 | `00 80` exit 0, invisible | (23,12) |
| `$18` | Bonus barrel | 1 | `01 00` exit 1, visible | (55,11) |
| `$19` | Star barrel | 1 | - | (27,3) |
| `$1c` | DK Barrel | 3 | - | (16,36), (40,9), (69,21) |
| `$1d` | Animal barrel | 3 | `04` Enguarde | (6,32), (40,7), (46,9) |
| `$1e` | No-animal sign | 1 | `00 0c 00 00` reward Red Balloon, animal any | (5,6) |
| `$1e` | No-animal sign | 1 | `01 ff 00 00` reward none, animal any | (65,6) |
| `$32` | Lockjaw | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$33` | Shuri | 8 | - | - |
| `$35` | Puftup (horizontal) | 6 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$36` | Puftup (vertical) | 5 | `01 00 fc 01 f8 00` rises 4 cells and stays, speed 8 | - |
| `$36` | Puftup (vertical) | 5 | `01 00 ff 01 f8 08` -1 to +1 cells, speed 8 up, 8 down | - |
| `$37` | Puftup (still) | 6 | `00 00` inflates and deflates on the spot | - |
| - | Single bananas | 77 | - | - |

## Rooms

| Room | Header | Stage | Seconds | Goal | Map | Size | Flags | Entrance | Returns to | Prize |
|---|---|---|--:|--:|---|---|---|---|---|---|
| `0a` | `10:44ff` | Find the Token | 15 | - | `17:434a` | 11 x 16 | `00` | invisible, (23,12) | (42,18) | Kremkoin |
| `0b` | `10:450b` | Collect the Stars | 20 | 24 | `17:43d6` | 17 x 13 | `00` | visible, (55,11) | (66,10) | Kremkoin |

Objects in room `0a`, start (2,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$16` | Flotsam | 3 | `01 01 ff 01` fixed line, -1 to +1 cells | - |
| `$33` | Shuri | 3 | - | - |
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (8,13) |

Objects in room `0b`, start (8,3):

| Type | Object | Count | Parameters | Cells |
|---|---|--:|---|---|
| `$53` | Bonus Kremkoin | 1 | `01` Kremkoin | (8,10) |
| - | Stars | 24 | - | - |

## Notes

- Water surface at row 5. The start position (3,26) is below it, so the level begins under
  water.
- Flag bit 0 selects the ice table `SlopeSpeedTable.ice` (`00:0926`) and the second
  acceleration pair (`00:1271`) for the parts above water.
- Five vertical Puftups have speed down 0: they rise four cells and stay there.

<!-- category Technical articles -->
<!-- category Levels -->
