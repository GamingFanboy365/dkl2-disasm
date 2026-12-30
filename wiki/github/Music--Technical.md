# Music/Technical

<!-- infobox Driver=bank `01`; Start a song=`00:39b5` PlayMusic; Update=`00:39a4` UpdateSound; Tempos=`01:4d71`; Song table=`01:4d97`, 38 entries; Second block=`1f:754e`, copied to `$d000` -->

How music and sound effects work in the USA/Europe version. For a general description see
[Music](Music.md).

## Songs

Times are in seconds. Songs without a loop value play once.

| Id | Used for | Tempo | Intro | Loop |
|---|---|---|--:|--:|
| `$02` | ranking, race won, captured Donkey Kong | `$85` | 8.9 | - |
| `$04` | world maps | `$86` | 2.3 | 28.7 |
| `$05` | title | `$e0` | 36.7 | - |
| `$06` | Kong lost, race lost | `$ff` | 3.0 | - |
| `$07` | levels `$00-$02`, `$04`, `$05`, `$24-$26` | `$e0` | 2.6 | 44.1 |
| `$08` | staff credits | `$b0` | 0.7 | 23.4 |
| `$09` | level `$03` | `$80` | 17.7 | 36.4 |
| `$0b` | levels `$0c-$0e`, `$1b-$1d` | `$85` | 8.2 | 49.5 |
| `$0c` | Kong Kollege | `$69` | 5.2 | 47.0 |
| `$0d` | Funky's Flights, flying | `$85` | 0.5 | 41.2 |
| `$0e` | levels `$21-$23` | `$b0` | 3.1 | 71.7 |
| `$10` | levels `$09-$0b`, `$18-$1a` | `$85` | 4.1 | 99.0 |
| `$11` | race against Screech (`03:4295`) | `$90` | 0.5 | 22.9 |
| `$12` | boss beaten, isle sinking | `$75` | 2.3 | - |
| `$13` | all rooms and their title card | `$70` | 2.9 | 22.0 |
| `$14` | bonus lost, Donkey Kong pulled away (`05:74de`) | `$60` | 2.3 | - |
| `$15` | bonus won | `$70` | 2.3 | - |
| `$16` | levels `$0f-$14` | `$77` | 4.6 | 110.6 |
| `$18` | levels `$15-$17` | `$98` | 3.6 | 101.1 |
| `$19` | **unused** | `$e0` | 1.1 | 31.2 |
| `$1a` | file select | `$87` | 6.1 | 36.6 |
| `$1b` | levels `$1e-$20` | `$85` | 4.3 | 103.1 |
| `$1c` | Klubba's Kiosk | `$e0` | 0.9 | 27.6 |
| `$1e` | levels `$06-$08` | `$90` | 3.8 | 72.4 |
| `$1f` | Lost World map | `$85` | 2.1 | 41.2 |
| `$23` | boss levels `$27-$2d` | `$90` | 1.0 | 51.4 |
| `$24` | cast | `$a5` | 3.3 | 53.2 |
| `$25` | game over | `$40` | 13.9 | - |

The ten empty ids are `$00`, `$01`, `$03`, `$0a`, `$0f`, `$17`, `$1d` and `$20`-`$22`. All
tracks of these point at a single end command (`01:47e2`). Song `$00` is used for silence.

A level or room takes its song from byte 4 of its header, read at `00:3096`. All other
calls of `PlayMusic` load a constant.

## Driver

`UpdateSound` runs once per frame in the main loops, not in an interrupt, so music slows
down when the game drops frames. `wSndTempo` is added to an 8-bit clock each frame and a
carry is one tick, which gives 59.73 * tempo / 256 ticks per second.

Each channel has one page of state: `$db00` pulse 1, `$dc00` pulse 2, `$dd00` wave,
`$de00` noise. A track is a stream of notes (`$80`-`$ff`) and commands (`$00`-`$51`, table
at `01:480a`). The nine waveforms are at `01:46f2`. Songs `$08`, `$13`, `$19`, `$1c` and
`$24` are stored in bank `1f`. `LoadMusicData` (`00:3747`) copies them to WRAM before they
are needed.

## Sound effects

`SoundEffects` (`01:48ae`) has 41 entries, ids `$01`-`$29`. A request is a write of the id
to `$df56` (pulse 1), `$df57` (pulse 2), `$df58` (wave) or `$df59` (noise). There are no
priorities. An effect replaces the one before it, and the song continues silently on that
channel until the effect is over.

| Id | Main uses |
|---|---|
| `$03`, `$04` | explosions, hits, a shop that is too expensive |
| `$05` | light barrel, Krockhead barrel |
| `$06` | a Kong knocked back |
| `$07`, `$08` | banana, KONG letter |
| `$09` | coins, pause |
| `$0e` | Kong swap, extra life, cheat accepted |
| `$12` | DK Barrel, invincibility barrel, red balloon |
| `$1a` | bounces, rolls, animal attacks |
| `$21` | eggs of Krow and Kreepy Krow |
| `$27` | splash |

The other 29 effects, song `$19` and several driver commands are not used. They are listed
in [Unused Content/Technical](Unused-Content--Technical.md).

<!-- category Technical articles -->
<!-- category Systems -->
