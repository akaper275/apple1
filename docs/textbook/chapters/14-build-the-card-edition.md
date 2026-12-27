# 14. Build the CF-card edition

Follow [cf-card/README.md](../../../cf-card/README.md) to compile the 40x24
books, build a candidate ProDOS image from the preserved Lexar baseline, and
inspect the captured screens.

Run `K01–K04` first to walk through uppercase formatting, real CFFA1 v1.1 ROM
calls, the 6502 paged reader, and `BA1` save/restore without needing the full
128 MB baseline image. Then run a full build against the hydrated LFS image and
review the verification checks.

Explain three key hardware-driven tradeoffs: single-level ProDOS directories,
scroll-based pages with no cursor positioning, and firmware-saved `BA1` files.
Test a bad filename or oversize check alongside the happy path.

When physical hardware trials are ready, log photos and clearances using the
[build storyboard](../../hardware/build-storyboard/README.md).

[Textbook home](../README.md) · [Previous chapter](13-run-integer-basic.md) · [Physical session guide](../reference/physical-session.md)
