# Emulator and host demo guide

[`tools/apple1_emulator.py`](../tools/apple1_emulator.py) is a small,
ROM-free `py65` harness for running the `$0300` RAM-only programs on a modern
machine. It models Apple-1 high-bit keyboard input (`$D010`/`$D011`), Monitor
`ECHO` (`$FFEF`), and warm return (`$FF1F`), without touching serial ports or
needing an Apple-1 ROM image.

```bash
python -m pytest tests/test_apple1_emulator.py -q
python tools/apple1_emulator.py software/ram-only/line-input-0300.hex --input $'HI\r'
```

For full Integer BASIC and CFFA1 ROM execution on the host, see
[`tools/apple1_basic.py`](../tools/apple1_basic.py) and
[`tools/cffa1_model.py`](../tools/cffa1_model.py). For 6502 LLM benchmarks,
see [NEURAL1 challenges](neural1/challenges.md).

## Text formatting for 40-column output

`tools.apple1_text.format_for_apple1` formats host text into deterministic
7-bit uppercase printable ASCII wrapped to 40 columns (substituting `?` for
unsupported glyphs). It has no serial or model dependency.

## Rehearsal checklist

When comparing an emulated run against future physical hardware, record:

- Exact program bytes and load address.
- Input transcript and screen output.
- Exit path (`JMP $FF1F` Monitor warm entry, not `RTS` after Monitor `R`).
- Any behavioral difference between host `py65` and the physical board.
