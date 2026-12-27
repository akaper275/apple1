# Experiments and discoveries

NEURAL1 groups its questions into five experiment families plus a six-tier
progressive 6502 challenge ladder.

## The five experiment families

| Family | Core question | Guide |
|---|---|---|
| **4K MIND** | What survives context resets inside a 4 KB RAM world? | [4k-mind.md](../docs/neural1/experiments/4k-mind.md) |
| **1976 MULTIVERSE** | Do proposed machine designs satisfy period-sourced constraints? | [1976-multiverse.md](../docs/neural1/experiments/1976-multiverse.md) |
| **SELFHOST/1** | Can constructed artifacts keep ancestry and rebuild byte-for-byte? | [selfhost1.md](../docs/neural1/experiments/selfhost1.md) |
| **256-BYTE UNIVERSE** | Can code pass behavioral tests inside an exact 256-byte window? | [256-byte-universe.md](../docs/neural1/experiments/256-byte-universe.md) |
| **RAM REPUBLIC** | How do isolated agents coordinate solely through shared RAM? | [ram-republic.md](../docs/neural1/experiments/ram-republic.md) |

## Beyond formatting controls: the 6-tier 6502 challenges

The early campaign presets verified the pipeline using simple few-shot WozMon
formatting tasks. The [6-tier challenge ladder](../docs/neural1/challenges.md)
(`neural1/challenges.py`) removes opcode templates completely and grades
against hidden test vectors with trace feedback:

1. `L1-echo-string`: print `"HI!"` via `$FFEF`
2. `L2-ram-sum`: 16-bit unsigned sum over `$0300` (tests `N=0` and multi-carry overflow)
3. `L3-find-max`: unsigned max and index (catches signed `BMI`/`BPL` bugs)
4. `L4-repair-broken-counter`: inspect and patch a preloaded buggy routine
5. `L5-hex-byte-printer`: print 2-digit uppercase hex inside `candidate_limit=256`
6. `L6-ram-relay`: isolated two-agent shared-RAM encoder/decoder relay

## Recorded model runs so far

| Record | What happened | Takeaway |
|---|---|---|
| [Pilot 001](../docs/neural1/research/pilot-001/README.md) | 6/45 cells completed; 102°C thermal stop; 0/156 strict-parser acceptances. | Exposed formatting/prompt gaps and verified checkpoint resume. |
| [Sep 10 Pi closeout](../docs/neural1/operations/pi-closeout-2026-09-10.md) | Exercised all 5 families natively; post-boot `phi4-mini` run logged 8 accepted commands. | Confirmed end-to-end Pi runtime, including valid rejected and negative outcomes. |

`COMPLETED` only means the runner finished. Always check the family evaluation
to see whether a candidate actually passed its task.

[Wiki home](Home.md) · [Previous: Architecture](Architecture.md) · [Next: Reproducing results](Reproducing-Results.md)
