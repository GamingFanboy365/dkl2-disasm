# Donkey Kong Land 2 disassembly
RGBASM  ?= rgbasm
RGBLINK ?= rgblink
PYTHON  ?= python3
ROM     := build/dkl2.gb
CONFIG  := $(wildcard config/*.txt config/*/*.txt config/macros.inc)
SHA1    := 89cc4f01653a6105ee5c00e10fc65aa1437fd320

.PHONY: all check progress wiki test clean
all: check

baserom.gb:
	@echo "Place your own USA/Europe ROM here as baserom.gb (SHA-1 $(SHA1))"; exit 1

asm/main.asm: baserom.gb $(CONFIG) tools/disasm.py tools/sm83.py
	@echo "$(SHA1)  baserom.gb" | sha1sum -c --quiet
	$(PYTHON) tools/disasm.py --check

build/main.o: asm/main.asm
	@mkdir -p build
	$(RGBASM) -I asm/ -o $@ $<

$(ROM): build/main.o
	$(RGBLINK) -p 0xff -m build/dkl2.map -n build/dkl2.sym -o $@ $<

check: $(ROM)
	@echo "$(SHA1)  $(ROM)" | sha1sum -c

wiki:
	$(PYTHON) tools/md2wiki.py

progress: baserom.gb
	$(PYTHON) tools/progress.py --write

build/cdl: tools/cdl.c
	@mkdir -p build
	$(CC) -O2 -o $@ $<

clean:
	rm -rf asm build
