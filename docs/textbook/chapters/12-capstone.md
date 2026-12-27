# 12. Build a reproducible capstone exhibit

Build one small, concrete 6502 program plus a verifiable evidence package that
another engineer can predict, run, and check from a clean checkout.

## Stage 1: Write the contract

Pick a crisp task (fill 5 bytes, copy a short buffer, classify an input byte,
or print a formatted hex digit) and write down inputs, outputs, memory bounds,
clobbered registers, exit (`$FF1F`), and instruction limit.

## Stage 2: Assemble and predict

Start from `A06` in a scratch copy. List addresses and bytes, calculate any
branch offset by hand, set `CLD`/`CLC` or `SEC` cleanly, and predict final
registers plus boundary sentinel bytes before running.

## Stage 3: Execute and try to break it

Run your routine in `py65` and save the trace. Test a normal case, a minimum or
empty case, a max/boundary case, and an intentionally buggy version that your
checks catch.

## Stage 4: Add the model-proposal boundary

Start with `L04`/`F03` fixed-response or replay providers to show what the
strict WozMon parser accepts and rejects. If you also test a local Ollama
model (or one of the `L1`–`L6` challenges in `neural1/challenges.py`), save the
model digest, prompt, raw replies, and `py65` grading verdict side by side.

## Stage 5: Recover and verify a bundle

Run a snapshot restore (`F14`) or cancel/resume (`F05`), export a bundle
(`F06`), flip one byte in a temp copy, and confirm verification rejects it.

## Stage 6: Write a crisp README

Summarize the problem, your implementation, exact run command, expected output,
credits, and open limits. Include one readable capture image and a 2-minute
walkthrough (`X03`/`X04`).

## Rubric (0–2 points each)

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Task contract | Vague goal | Partial inputs/outputs | Inputs, bounds, memory, exit, and limits clear |
| Prediction | No prediction | One final value | State reasoning plus boundary prediction |
| Implementation | Won't reproduce | Runs once | Source/bytes saved and meets full contract |
| Controls | Happy path only | One negative case | Positive, negative, and boundary checks |
| Evidence | Screenshot only | Output and source | Raw output, identities, hashes, and repro steps |
| Interpretation | Overclaims | Notes one limit | Clearly separates host, virtual, native, and hardware |
| Communication | Unclear | Usable commands | A new reader can run, verify, and tweak it cleanly |

Share the score with a peer, fix the weakest row, and write down one concrete
next experiment.

[Textbook home](../README.md) · [Previous chapter](11-preservation-and-teaching.md) · [Next chapter](13-run-integer-basic.md)
