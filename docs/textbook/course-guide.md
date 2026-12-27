# Course & study guide

Start at [Chapter 0](chapters/00-how-to-use-this-book.md). The whole core
course runs on any laptop with Python 3.12+ (no model download or physical
Apple-1 needed); real-model recordings live separately in
[native/README.md](native/README.md).

## Pick a starting route

| Background | Start here | First result |
|---|---|---|
| New to programming | Chapters 0–3, `S03`, `C01` | Program stores `42` (`$2A`) in RAM |
| Know Python, new to assembly | Chapter 4, `T01–T12`, `A01–A06` | Indexed copy of `HELLO` with sentinel checks |
| Curious about local LLMs | Chapter 7, `L01–L08`, `N01` | Compare raw model text against `py65` verification |
| Reviewing the systems code | Chapters 8–10, `F03–F16`, `F23–F25` | Checkpoint resume and tampered-bundle rejection |
| Teaching or demoing hardware | Chapters 1, 11–12, `H`/`SP`/`X` packets | Clear sourced demo with unpowered fallback |

## Twelve-session syllabus

Plan 90–120 minutes per session plus practice (treat the `B`/`R`/`H` packets as
extra seminars if covering all 42 lessons):

| Session | Reading & labs | Check-off milestone |
|---|---|---|
| 1 | Chapters 0–1; `S01–S04`; `C01` | Separate CPU, memory, replica, and model host; run `C01` |
| 2 | Chapter 2; `C02–C04`; `X01` | Convert `$C8`, decode ASCII, spot operand boundaries |
| 3 | Chapter 3; `M01–M05`; `C05` | Deposit, inspect, run, and warm-return in WozMon |
| 4 | Chapter 4.1–4.5; `T01/T02/T09`; `A01–A03` | Predict an indexed copy and calculate a branch offset |
| 5 | Chapter 4.6–4.8; `T03–T06` | Distinguish `C` vs. `V` and propagate two-byte carry |
| 6 | Chapter 4.9–4.11; `T07/T08/T10/T12`; `A04/A06` | Trace the stack, follow a zero-page pointer, catch a boundary bug |
| 7 | Chapter 5; `A05`; `T11`; `X02` | Explain empty input, 127/128-char limits, and sentinel failure |
| 8 | Chapters 6 & 13; `B01–B05`; `U01–U06`; `R` labs | Run real Integer BASIC and compare with host Python |
| 9 | Chapter 7; `L01–L08`; `N01`; native guide | Trace prompt -> parser -> `py65` -> verifier and read a failure |
| 10 | Chapters 8–9; `F03/F05/F06/F08–F15/F23` | Resume a cancelled run and catch a modified export byte |
| 11 | Chapters 10–11; `F16/F24/F25/F30`; `H03/H04/SP01` | Explain storage UUID guards, Pi release IDs, and physical limits |
| 12 | Chapter 12; `X03–X05` | Present a reproducible capstone with raw outputs and limits |

For the CF-card extension, add Chapter 14 and `K01–K04`. See
[coverage.md](coverage.md) for all 110 examples.

## Predict before running

Give learners the source and question first; have them write down expected RAM
bytes, stop reason, or a counterexample before running the command. Any
mismatch turns into a quick debugging pass: find the first state transition
that differed, change one thing, and keep both runs.

Push for concrete causal explanations ("`CPY #$05` set `Z` when `Y` reached 5,
so `BNE` fell through") instead of vague summaries ("`BNE` loops" or "the model
said it worked").

## Three quick check-in prompts

1. **Flags:** `A = $7F`, `C = 0`, `D = 0`. What does `ADC #$01` leave in `A`,
   `C`, and `V`? (`$80`, `C = 0`, `V = 1`: valid unsigned 128, signed overflow.)
2. **Bounds:** A copy writes the right five letters and returns cleanly, but
   clobbers the sentinel at `$0405`. Did it pass? (No; out-of-bounds write.)
3. **Scope:** A local model emits zero valid WozMon commands under a 192-token
   limit. What does that show? (That prompt/model/budget setup failed the task,
   nothing broader.)

Score capstones with the
[Chapter 12 rubric](chapters/12-capstone.md#rubric-02-points-each) and have a
peer reproduce the run from a fresh checkout.

[Textbook home](README.md) · [Technical review](review.md) · [Native walkthrough](native/README.md)
