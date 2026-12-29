# Working on the disassembly

Everything after `;` on a config line is a comment, and comments on symbols are
copied into the generated source (` | ` starts a new comment line). Every file in
a config directory is loaded, so use whichever file fits the subject.

| Directory | Line format |
|---|---|
| `symbols/` | `bank:addr Name ; what it does` |
| `ram/` | `addr Name ; meaning` |
| `regions/` | `bank:start end kind [Name] ; what it is` (`end` is exclusive, `8000` for end of bank) |
| `entries/` | `bank:addr [bank]` (the bank mapped at `$4000` when bank-0 code is entered) |
| `banks/` | `00:addr bank` (corrects the mapped bank from that bank-0 instruction on) |

Region kinds: `data farptrs ptrs ptrs_be words gfx tilemap packed text music header unused leftover`.
`ptrs` are little endian and `ptrs_be` big endian, both relative to the same bank;
`farptrs` are 3 bytes, the bank and then a big endian address.
`leftover` marks junk such as padding or stale build remains, `unused` marks
finished content that the game never uses.

`rowsN` (for example `rows8`) is data printed N bytes per line, for tables of records.

Jump targets inside a routine get local names starting with a dot, such as
`00:0238 .placePlayer`. They belong to the nearest global label above them and only need to
be unique there. Other routines refer to them as `RunLevel.placePlayer`.

Names: `PascalCase` for ROM labels, `.camelCase` for local ones, `wName` for WRAM, `hName` for HRAM, `sName`
for SRAM. A region needs evidence (the code that reads it, or a decoder that
consumes it exactly), and unexplained bytes stay unlisted so the percentage stays honest.

Run `make` (must print `OK`) and `make progress` before committing. Never commit
ROM files, generated source, extracted graphics, music or text dumps.
