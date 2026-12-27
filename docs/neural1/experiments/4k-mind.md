# 4K MIND

**Core question:** What can a small local language model preserve, debug, and
build inside a 4 KB virtual Apple-1 RAM window when its conversation context is
periodically wiped?

## How it works

- Agents see only Woz Monitor (`WozMonSession`) transactions: deposit
  (`XXXX: BB BB`), examine (`XXXX.YYYY`), and run (`XXXXR`). No shell, Python,
  or host memory API.
- Virtual RAM (`$0200–$11FF`) persists across generations and context resets,
  stored as SHA-256 snapshots with lineage links in `neural1/experiments.py`
  (`FourKMind`) and `neural1/scheduling.py` (`PopulationScheduler`).
- Optional catastrophes (`FourKMind.catastrophe`) zero or XOR a target byte
  range to test whether code or conventions survive corruption.

## What runs today

- **Progressive 6502 challenges (`L1`–`L4`):** Four real tasks in
  [`neural1/challenges.py`](../../../neural1/challenges.py) with no opcode
  templates in prompts and held-out hidden test vectors:
  - `L1-echo-string`: print `"HI!"` via `$FFEF`
  - `L2-ram-sum`: 16-bit unsigned byte sum over `$0300` (with overflow and `N=0`)
  - `L3-find-max`: unsigned max and index (catches signed `BMI`/`BPL` bugs)
  - `L4-repair-broken-counter`: inspect and patch a preloaded 2-bug routine
  See [challenges.md](../challenges.md) to run them from the CLI.
- **Pi 5 baseline:** Run `N1-P-5898735E8998CC35` (`phi4-mini`, Sep 10) ran the
  starting formatting control across 3 turns (8 accepted commands, context
  reset between turns 2 and 3, matching replay).

## Open work

Run multi-generation local-model comparisons across `L1`–`L4` with controlled
context-reset intervals and memory disturbances.
