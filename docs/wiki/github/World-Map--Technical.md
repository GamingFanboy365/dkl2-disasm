# World Map/Technical

<!-- infobox Entry point=`02:6ff5` ShowWorldMap; Movement=`02:7329` UpdateMapPlayer; Layouts=`02:77dd`; Graphics table=`02:77ad`; Songs=`$04`, `$0d`, `$1f` -->

How the world maps work in the USA/Europe version. For a general description see
[World Map](World-Map.md).

## State

| Variable | Contents |
|---|---|
| `hWorld` (`$ffae`) | 0 main map, 1 Gangplank Galleon, 2 Krem Cauldron, 3 Krazy Kremland, 4 Gloomy Gulch, 5 K. Rool's Keep, 6 Lost World, 7 the Flying Krock |
| `hMapNode` (`$ffaf`) | node the Kongs stand on |
| `wShopState` (`$df7c`) | 1 = flying after a visit to Funky |

`MapLoop` (`00:0199`) calls `ShowWorldMap`, which returns with a level in `hLevel` or
stays in its own loop for shops and other worlds. `ShowWorldMapPlane` (`02:6ff1`) is the
same screen entered in flying mode.

## Nodes and paths

A node has 8 bytes: type, x, y, the paths to the left, right, up and down (`$ff` = none)
and a scroll position. A path has 6 bytes: target node, number of waypoints and two (x, y)
waypoints. Worlds with straight paths share one list in which path *n* leads to node *n*.

| Node type | Meaning |
|---|---|
| `$00`-`$2d` | level. Bit 6 is added for the last level of a world |
| `$80`, `$81`, `$82` | Funky's Flights, Kong Kollege, Klubba's Kiosk |
| `$83`-`$89` | entrance of world 1-7 |

`GetOpenDirections` (`02:7562`) puts the usable directions in bits 0-3 of `$deac`.
`IsPathOpen` (`02:75a6`) opens a path when the current node or the destination counts as
cleared. A shop always counts as cleared, with one exception: from an uncleared node the
path to a shop is open only if the shop comes earlier in the node list (`02:75fb`).

On the main map this puts Klubba's Kiosk (node 5) behind Gloomy Gulch (node 3) and the
Flying Krock (node 6) behind K. Rool's Keep (node 4). No node has type `$88`, so world 6
can only be entered through the kiosk.

## Movement

The Kongs move 1 pixel per frame from waypoint to waypoint. In flying mode
`UpdateMapPlayer` runs an extra time per frame, the Kongs use the plane tiles and song
`$0d` plays instead of the map song. The mode ends when a level or shop is entered, and
the path rules stay the same.

After a level was cleared `AutoWalkAfterLevel` (`02:7297`) presses one direction from
`LevelExitDirections` (`02:7eeb`, one byte for each of the 46 levels).

## Markers

`DrawMapNodeMarker` (`02:76f2`) picks the head. For levels, bit 0 of the level flags means
cleared and bit 7 selects Dixie. The last level of a world has a boss head until it is
cleared. `UpdateWorldFlags` (`02:7750`) recomputes bit 1 (all DK Coins) and bit 6 (all
bonus stages) for worlds 1-7 each time a map is loaded. Klubba's node on the main map
shows the flags of world 6 (`02:752c`).

| World map | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Super Game Boy palette packet | `$14` | `$14` | `$11` | `$13` | `$04` | `$14` | `$04` | `$0c` |

The palettes are listed at `02:71de`. The Lost World map plays song `$1f`, all others
`$04`.

## Unused content

- **Dixie's mark for worlds.** `02:7732` tests bit 7 of the world flags, but the code that
  marks a world as cleared (`05:4194`-`05:41a0`) sets only bit 0.
- **Select.** `GetOpenDirections` tests the Select button and then runs a single `nop`.
  The original purpose is unknown.
- **Entrance name of the Lost World.** The name table has an entry for it at `02:7b2d`
  that repeats the name of the Flying Krock. No node can show it.

<!-- category Technical articles -->
<!-- category Systems -->
