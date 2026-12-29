#!/usr/bin/env python3
"""Extract assets from your own Donkey Kong Land 2 ROM.

    python3 tools/extract.py --list
    python3 tools/extract.py all
    python3 tools/extract.py metasprites maps [--rom baserom.gb] [--out extracted]

Nothing is downloaded or bundled: every file is decoded from the ROM you supply.
The output is copyrighted game content, so it is git-ignored and should not be
committed or redistributed.
"""
import argparse
import importlib
import pathlib
import pkgutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import extractors  # noqa: E402
from extractors.common import Rom  # noqa: E402


def main():
    mods = {m.name: importlib.import_module("extractors." + m.name)
            for m in pkgutil.iter_modules(extractors.__path__) if m.name != "common"}
    mods = {n: m for n, m in sorted(mods.items()) if hasattr(m, "extract")}
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", nargs="*", help="'all' or any of: " + ", ".join(mods))
    ap.add_argument("--rom", default=HERE.parent / "baserom.gb")
    ap.add_argument("--out", default=HERE.parent / "extracted", type=pathlib.Path)
    ap.add_argument("--list", action="store_true", help="list the extractors")
    a = ap.parse_args()
    if a.list or not a.what:
        for n, m in mods.items():
            print(f"{n:12} {m.DESCRIPTION}")
        return
    names = list(mods) if "all" in a.what else a.what
    bad = [n for n in names if n not in mods]
    if bad:
        ap.error("unknown extractor: " + ", ".join(bad))
    rom = Rom(a.rom)
    for n in names:
        print(f"{n}: {mods[n].extract(rom, a.out / n)} files in {a.out / n}")


if __name__ == "__main__":
    main()
