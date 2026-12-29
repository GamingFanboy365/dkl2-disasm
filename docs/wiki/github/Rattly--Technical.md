# Rattly/Technical

<!-- infobox Character=6; State table=`02:486e`; Animation table=`02:48c6`; Acceleration=`$03`, on ice `$33`; Sprite set=`$76`, 8 frames -->

How Rattly works in the USA/Europe version. For a general description see
[Rattly](Rattly.md).

## States

| State | Handler | Notes |
|--:|---|---|
| `00` | `02:495f` | stand and move, there is no walking state |
| `02` | `02:4923` | crouch for the super jump |
| `03`, `05` | `02:491e` | super jump, jump. Same handler and script |
| `04` | `02:4d25` | fall after hitting a ceiling |
| `06` | `02:49cf` | fall, A still jumps |
| `07` | `02:49e0` | land, A jumps again |

State `06` follows when state `00` finds no ground below him, for example after sliding off
a ledge. The jump script (`02:49b6`) stays in its own state until he lands, and a ceiling
leads to `04` instead of `06`. So A works in mid-air after a ledge, but there is no double
jump.

## Speeds

| Value | Use |
|---|---|
| `$0f` | on the ground |
| `$19` | on the ground with B held |
| `$23`, `$28` | in a jump, the second with B held |
| `$1e` | falling (`04`, `06`) |
| `$af` | start of a jump (-81), as for the Kongs |
| `$8c` | super jump, bounce off an enemy (-116) |
| `$82` | bounce with A held (-126) |

A normal jump is higher only because the script holds the upward speed for 14 steps instead
of 7. Heights measured in an emulator on flat ground with A held:

| Jump | Pixels |
|---|--:|
| Kongs, Rambi, Squitter | 75 |
| Rattly | 105 |
| Rattly, super jump | 175 |

In the last case only Select was used, without A. The crouch script (`02:4947`) needs 35
steps before a release of Select counts.

## Stomp

In `05:5287` Rattly's strong attack bit follows his stomp bit, which is set while he falls
fast enough, lands or slides. A stomp therefore counts as a strong attack and defeats
contact classes 5 and 6 as well. Tested with a Zinger, a Kruncha and a Spiny. On the ground
he has no attack and enemies hurt him.

## Placement

Six animal barrels (type `$1d`, parameter 6, record `10:5f78`) in five levels. The
Rattly-only sign (record `10:64e0`) stands in Animal Antics. Room `02` (Topsail Trouble) has
a sign at its start position for a Rattly who enters the bonus stage.

## Unused content

- **States `23` and `24`** (swimming) have entries that cannot be reached.
- **Script `02:49af`** lies between his turning and jumping scripts, but it shows Squitter
  walking. No table points to it.

<!-- category Technical articles -->
<!-- category Characters -->
