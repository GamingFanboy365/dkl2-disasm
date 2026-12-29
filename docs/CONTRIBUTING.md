# Working on the disassembly

Everything after `;` on a config line is a comment, and comments on symbols are
copied into the generated source (` | ` starts a new comment line). Every file in
a config directory is loaded, so use whichever file fits the subject.

| Directory | Line format |
|---|---|
| `symbols/` | `bank:addr Name ; what it does` |
| `ram/` | `addr Name ; meaning`, or `addr Name:size` for a variable of several bytes |
| `regions/` | `bank:start end kind [Name] ; what it is` (`end` is exclusive, `8000` for end of bank) |
| `entries/` | `bank:addr [bank]` (the bank mapped at `$4000` when bank-0 code is entered) |
| `banks/` | `00:addr bank` (corrects the mapped bank from that bank-0 instruction on) |
| `literals/` | `bank:addr [bank] ; reason` (how to print the 16-bit operand of that instruction) |

`config/macros.inc` holds the macros for script regions. It is copied next to the generated source.

Region kinds: `data farptrs ptrs ptrs_be words gfx tilemap packed text music header unused leftover`,
and the script kinds below.
`ptrs` are little endian and `ptrs_be` big endian, both relative to the same bank;
`farptrs` are 3 bytes, the bank and then a big endian address.
`leftover` marks junk such as padding or stale build remains, `unused` marks
finished content that the game never uses.

`rowsN` (for example `rows8`) is data printed N bytes per line, for tables of records.

`playeranim`, `objectanim`, `bossscript` and `path` are printed as macros, see [animation.md](animation.md).
Jump targets inside them need names like those in code, and one region can hold several scripts: give each start
a global symbol. `unused/KIND`, for example `unused/playeranim` or `unused/rows12`, counts as unused but is
printed as that kind. The disassembler warns when a command is cut off by the end of the region or when a jump
leads into the middle of a command.

A RAM size is decimal. With `de80 wCameraX:2` the address `$DE81` is printed as `wCameraX + 1`. A name of its
own inside that range wins. Leave the size out when code uses constants that only look like such an address.

An operand such as `ld hl, $fff8` can be the number -8 and not `hTileAnimation`. A line `00:2751 ; -8` in
`literals/` prints it as a number, negative and in decimal from `$FC00` up. With a bank, as in
`00:0eac 1f ; hit boxes`, the operand is an address in that bank, for code that loads a pointer before it maps the
bank. The address needs a label there. Without such a line, a pointer below `$8000` gets the label from the
bank of the instruction, if there is one.

Jump targets inside a routine get local names starting with a dot, such as
`00:0238 .placePlayer`. They belong to the nearest global label above them and only need to
be unique there. Other routines refer to them as `RunLevel.placePlayer`.

Names: `PascalCase` for ROM labels, `.camelCase` for local ones, `wName` for WRAM, `hName` for HRAM, `sName`
for SRAM. A region needs evidence (the code that reads it, or a decoder that
consumes it exactly), and unexplained bytes stay unlisted so the percentage stays honest.

Run `make` (must print `OK`) and `make progress` before committing. Never commit
ROM files, generated source, extracted graphics, music or text dumps.
