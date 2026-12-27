# What is NEURAL1?

NEURAL1 tests what small local language models can do when their entire
interface is an Apple-1 Monitor (no shell, no Python, no external libraries).
Models run on modern hardware (a laptop GPU or Raspberry Pi 5) and send WozMon
commands to a virtual 6502. Execution decides what worked; model prose does not.

## A small example

If a model proposes bytes to write `42` into memory, the virtual Apple-1 runs
those bytes and checks RAM directly (`0300: 2A`). If the model claims success
while memory disagrees, the execution record wins. The
[five-minute walkthrough](../docs/neural1/getting-started.md) reproduces this
deterministically with zero model downloads.

## Vocabulary

- **Run / Campaign:** one recorded execution, or a matrix of models, seeds, and settings.
- **Transcript:** exact prompts, model replies, parsed commands, and Monitor output.
- **Snapshot / Checkpoint:** saved virtual RAM state and resume point.
- **Provider:** real local model, deterministic fixture, or exact fail-closed replay.
- **META/1 / Bundle:** claim-to-evidence graph and hash-verified export package.

## Current state

The runtime, five experiment families, Pi 5 console, and
[6-tier 6502 challenge ladder](../docs/neural1/challenges.md) all run today.
The [Pi closeout](../docs/neural1/operations/pi-closeout-2026-09-10.md) logs
working local inference and recovery; the
[experiment guide](Experiments-and-Discoveries.md) summarizes actual outcomes.

[Wiki home](Home.md) · [Next: Architecture](Architecture.md) · [NEURAL1 overview](../docs/neural1/README.md)
