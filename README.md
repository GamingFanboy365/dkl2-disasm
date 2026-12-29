# Donkey Kong Land 2 disassembly

A work-in-progress disassembly of *Donkey Kong Land 2* (Game Boy, USA/Europe),
which rebuilds a byte-identical ROM.

<!-- progress -->
**76.50% identified** `███████████████░░░░░`

| Metric | Done | Total | % |
|---|--:|--:|--:|
| ROM bytes identified | 401,105 | 524,288 | 76.50% |
| - disassembled code | 49,230 | | 9.39% |
| - described data | 351,875 | | 67.11% |
| - of which unused | 36,701 | | 7.00% |
| Functions named | 353 | 353 | 100.00% |
| RAM variables named | 341 | | |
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
| `docs/` | engine, format and unused-content notes |

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) for the config formats.
