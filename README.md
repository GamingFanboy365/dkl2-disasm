# Donkey Kong Land 2 disassembly

A work-in-progress disassembly of *Donkey Kong Land 2* (Game Boy, USA/Europe),
which rebuilds a byte-identical ROM.

<!-- progress -->
**100.00% identified** `████████████████████`

| Metric | Done | Total | % |
|---|--:|--:|--:|
| ROM bytes identified | 524,288 | 524,288 | 100.00% |
| - disassembled code | 49,233 | | 9.39% |
| - described data | 475,055 | | 90.61% |
| - of which unused content | 7,685 | | 1.47% |
| - of which leftover filler | 57,108 | | 10.89% |
| Functions named | 353 | 353 | 100.00% |
| Jump targets named | 1,868 | 1,868 | 100.00% |
| RAM variables named | 361 | | |
<!-- /progress -->

Per-bank figures are in [docs/PROGRESS.md](docs/PROGRESS.md).

## How this repository works

No ROM data is stored here. The repository holds what was *learned* about the
ROM: symbols, RAM names, data regions and documentation, plus the tools that
combine those with **your own copy** of the game to generate the full RGBDS source.

1. Install [RGBDS](https://rgbds.gbdev.io) (0.9 or later), Python 3 and `make`.
2. Copy your ROM to `baserom.gb` (SHA-1 `89cc4f01653a6105ee5c00e10fc65aa1437fd320`).
3. Run `make`. The source appears in `asm/`, the rebuilt ROM in `build/`, and the
   build fails if the result is not identical.

| Path | Contents |
|---|---|
| `config/symbols/` | names and comments for ROM addresses |
| `config/ram/` | names for WRAM, HRAM and SRAM |
| `config/regions/` | data ranges and what they are |
| `config/entries/` | code entry points only reachable through jump tables |
| `tools/disasm.py` | generates `asm/` |
| `tools/progress.py` | progress figures (`make progress`) |
| `tools/cdl.c` | headless emulator that logs how each ROM byte is used |
| `docs/` | engine, formats, unused content and [bugs](docs/bugs.md) |
| [`docs/wiki/github/`](docs/wiki/github/Home.md) | articles, one general and one technical per subject |
| `docs/wiki/mediawiki/` | the same articles as wikitext, made by `make wiki` |

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) for the config formats.
