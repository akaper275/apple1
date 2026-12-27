# Apple-1, Replica 1 Plus, and local models: a worked textbook

Learn how the 6502 works from the metal up, write and debug real machine code,
run preserved Apple-1 Integer BASIC and CFFA1 firmware, and see how NEURAL1
grades local-model proposals with deterministic execution. No prior assembly
experience required.

**What's inside:** 15 chapters, worked companions for all 42 Field Library
lessons, 8 local-model labs, 36 feature walkthroughs, 12 deeper CPU labs, 2
real-model evidence labs, 6 Integer BASIC labs, and 4 CF-card labs (**110
runnable examples** total, each with source, captured stdout, rendered PNG,
automated checks, and a practice variation).

[Integer BASIC reference](reference/basic.md) · [Flash-card edition](../../cf-card/README.md) · [Build storyboard](../hardware/build-storyboard/README.md) · [Course guide](course-guide.md) · [Native walkthrough](native/README.md) · [6502 desk reference](reference/6502.md) · [Technical review](review.md) · [Pi verification](validation/README.md)

[Start at Chapter 0](chapters/00-how-to-use-this-book.md) · [Coverage register](coverage.md) · [Field Library index](../field-library/README.md) · [Project home](../../README.md)

## Try two labs right now

From the repo root with your Python 3.12+ venv active:

```bash
python -m pip install -e '.[dev,textbook]'
python -m tools.textbook run C01
python -m tools.textbook run L04
```

`C01` runs a small 6502 program that stores `42` (`$2A`) in RAM. `L04` shows
which lines of a model-style reply the strict WozMon parser accepts.

## Chapters

| Chapter | What you will build or explain |
|---|---|
| [0. Predict, run, and explain](chapters/00-how-to-use-this-book.md) | Setup, the predict-run-explain loop, and evidence labels |
| [1. Build a mental model of the machine](chapters/01-the-machine.md) | CPU, memory map, I/O registers, replica vs. original, and reset vectors |
| [2. Numbers, bits, and characters](chapters/02-numbers-and-characters.md) | Hex, signed offsets, ASCII high-bit encoding, and flags |
| [3. Use the Monitor and run your first program](chapters/03-monitor-and-first-program.md) | Deposit, inspect, run, and warm-return cleanly |
| [4. Write 6502 assembly as state changes](chapters/04-assembly-and-control-flow.md) | Addressing modes, loops, carry/overflow, stack calls, and pointers |
| [5. Connect input, memory, and screen output](chapters/05-input-output-and-debugging.md) | Trace keyboard input through `$0400` to Monitor `ECHO` |
| [6. Express the same idea at different levels](chapters/06-algorithms-basic-and-creative-computing.md) | Algorithms, BASIC vs. assembly, and creative state machines |
| [7. Understand local language models](chapters/07-local-models.md) | Tokens, quantization, context vs. RAM, Ollama API, and grading |
| [8. Ask questions an evaluator can answer](chapters/08-experiments-and-controls.md) | Positive/negative controls, Pilot 001, and fair comparisons |
| [9. Make runs recoverable and results verifiable](chapters/09-campaigns-evidence-and-recovery.md) | Checkpoints, resume, export bundles, META/1, and SELFHOST |
| [10. Understand Pi deployment](chapters/10-pi-operation-and-feature-reference.md) | Pinned releases, UUID storage checks, watchdogs, and worker lifecycle |
| [11. Preserve sources and teach clearly](chapters/11-preservation-and-teaching.md) | Source checks, errata, rights, and building clear demos |
| [12. Build a reproducible capstone](chapters/12-capstone.md) | Portfolio-ready 6502 + verification exhibit and rubric |
| [13. Run real Integer BASIC](chapters/13-run-integer-basic.md) | Six live interpreter sessions, integer limits, and BA1 save/restore |
| [14. Build the CF-card edition](chapters/14-build-the-card-edition.md) | Compile 40x24 books, run real CFFA1 ROM, and verify the ProDOS image |

## Study routes

Follow each lesson's prerequisites rather than alphabetical order (for example,
`C05` builds on `C01`–`C03`):

| Route | Order |
|---|---|
| Foundations | `S01–S04`, `C01–C05` |
| Monitor & assembly | `M01–M05`, `A01–A06`, `T01–T12` |
| Algorithms & BASIC | `B01–B05`, `U01–U06`, `R01–R05` |
| History & collection | `H01–H06`, `SP01` |
| Local models & NEURAL1 | `L01–L08`, `N01–N02`, `F03/F04/F13/F15/F21/F28` |
| Capstone & card build | `X01–X05`, `K01–K04` |

## Capture and verify

```bash
python -m tools.textbook list
python -m tools.textbook capture --out out/my-textbook-captures --images
python -m tools.textbook verify out/my-textbook-captures --rerun
```

Use an unused `--out` directory (existing captures are never overwritten).
`verify --rerun` re-executes all 110 examples and confirms every output and
hash matches [captures/manifest.json](captures/manifest.json).

Everything here runs on a normal host using `py65` (including the real Integer
BASIC and CFFA1 v1.1 ROMs); physical Replica acceptance steps live in
[reference/physical-session.md](reference/physical-session.md).
