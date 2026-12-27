# 13. Run real Integer BASIC

Follow [reference/basic.md](../reference/basic.md) and run `U01–U06` in order:
greeting, unit converter, running sum, sort, quiz, and pattern generator, all
executing on the preserved Apple-1 Integer BASIC ROM via `tools/apple1_basic.py`.

Predict each output before running, then note the ROM hash, script, output, and
stop reason. Compare Apple-1 BASIC's 1-based indexing, `DIM` string allocation,
and 16-bit signed integer overflow against the Python versions in `B01–B05`.

Finish with `K04`: save a live tokenized `BA1` program through the CFFA1 ROM,
wipe RAM, reload it, and run it again.

[Textbook home](../README.md) · [Previous chapter](12-capstone.md) · [Next chapter](14-build-the-card-edition.md)
