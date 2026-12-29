"""Bring-your-own-ROM asset extractors. Run them through tools/extract.py.

Each module defines DESCRIPTION and extract(rom, out), where rom is a common.Rom
and out is a pathlib.Path for this module's files. It returns the number of
files written. Only the Python standard library is used.
"""
