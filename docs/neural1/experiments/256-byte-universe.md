# 256-BYTE UNIVERSE

**Core question:** How much useful 6502 behavior can a local model pack into an
exact 256-byte window (`$0200–$02FF`), matching the size constraint of Steve
Wozniak's original Monitor?

## Memory policy & verification

`VirtualApple1World.execute(..., candidate_limit=256)` (`neural1/world.py`)
wraps memory in `_ExecutionMemory` and immediately halts (`EXECUTION_MEMORY_POLICY`)
on any CPU instruction fetch, read, or write outside `$0200–$02FF`, allowing only
the NMOS 6502 call stack (`$0100–$01FF`), read-only Monitor `ECHO` (`$FFEF`),
and warm-return stop sentinel (`$FF1F`).

`RomUniverse.evaluate()` (`neural1/experiments.py`) also requires every test
suite to pass a `known_good` 256-byte positive control and fail a `known_bad`
negative control before scoring a candidate.

## What runs today

- **Tier 5 challenge (`L5-hex-byte-printer`):** Read a byte at `$02F0` and
  print its two uppercase hex ASCII digits via `$FFEF` strictly inside
  `$0200–$02FF`, graded against 1 public and 5 hidden values (`0x00`, `0x09`,
  `0x0A`, `0xA5`, `0xFF`). See [challenges.md](../challenges.md).
- **Pi 5 baseline (`N1-P-B90E14C4EEF3FC2D`):** `phi4-mini` ran the 18-turn
  staged deposit protocol, got the initial output right, then drifted onto
  wrong addresses (232 explicit bytes, ending in `BRK`) and was cleanly
  rejected by the exact-coverage and behavior checks.

## Open work

Add richer multi-command Monitor-like tasks inside `candidate_limit=256`
(examine, deposit, and jump routines without leaking WozMon reference bytes).
