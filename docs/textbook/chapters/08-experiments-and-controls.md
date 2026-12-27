# 8. Ask questions an evaluator can answer

A good experiment starts with a concrete pass/fail check, fixed controls, and a
failing case that proves your grader can actually say no.

## The five families (plus the 6-tier challenge ladder)

| Family | Starting fixture check | Lab |
|---|---|---|
| `4K MIND` | Execute and independently check a routine in 4 KB RAM | [F08](../features/F08.md) |
| `SELFHOST/1` | Verify a Stage 1 raw machine-code artifact | [F09](../features/F09.md) |
| `256-BYTE UNIVERSE` | Execute a candidate strictly inside `$0200–$02FF` | [F10](../features/F10.md) |
| `RAM REPUBLIC` | Two isolated agents interact through shared RAM | [F11](../features/F11.md) |
| `1976 MULTIVERSE` | Validate a machine genome against sourced 1976 parts | [F12](../features/F12.md) |

`L08` pairs positive and negative controls for the 256-byte evaluator. To go
beyond these starter fixtures into real hidden-test 6502 benchmarks, see
[docs/neural1/challenges.md](../../neural1/challenges.md) (`L1`–`L6`).

## Freeze the grading rule before running

If the task requires printing `'A'` and stopping at `$FF1F`, printing `'B'` or
writing past `$02FF` fails, no matter how convincing the model's explanation
sounds. Fix model digest, seed, token cap, prompt, and parser version up front;
`L07` walks through how models x families x seeds x generations multiply into a
campaign matrix.

## Reading Pilot 001 honestly

Pilot 001 logged 156 turns across 6 of 45 planned cells before a 102°C laptop
thermal stop, with **0 strict-parser acceptances**
([limitations](../../neural1/research/pilot-001/limitations.md)). That shows
those specific prompts/settings failed, without proving those models can never
write 6502 code. Later Pi 5 runs (`F16`) used different prompts and hardware
and stand beside Pilot 001 rather than erasing it.

## Historical data discipline

The broad March-1976 index stays in `RESEARCH_STAGING` (`F26`), separate from
the Pi console's two reviewed year-end-1976 CPU/RAM records. Unknown prices
stay `null`; never let an LLM fill in missing historical numbers.

## Practice

Draft a one-page experiment card: question, fixed factors, varied factor,
positive control, negative control, stopping rule, and what you cannot claim if
the run stops early. Deeper references:
[methodology](../../neural1/research/methodology.md) and
[controls](../../neural1/research/experimental-controls.md).

[Textbook home](../README.md) · [Previous chapter](07-local-models.md) · [Next chapter](09-campaigns-evidence-and-recovery.md)
