# Real local-model captures (N01 & N02)

Unlike the fixture labs in the main chapters, `N01` and `N02` re-verify saved
outputs from real local Ollama runs on both an x86_64 workstation and the
Raspberry Pi 5. Running them needs no live model server:

```bash
python -m tools.textbook run N01
python -m tools.textbook run N02
```

When `N01` passes, it means the saved model responses reproduce the recorded
verdict (including failed 6502 proposals).

## The `N01` task contract

Fill `$0400–$0404` with `$2A`, leave every other byte untouched, and jump to
Monitor warm entry (`$FF1F`). Code must live inside `$0300–$03FF` and finish
within 200 instructions. The evaluator reloads the deposited code into a fresh
`py65` world (so depositing directly into `$0400` fails) and checks:

1. Valid code deposit in `$0300–$03FF` and exactly one `0300R` run request.
2. Clean stop at `$FF1F`.
3. Five `$2A` bytes at `$0400–$0404` with `$A5` sentinels at `$03FF` and `$0405`
   unchanged.
4. Exactly one CPU write to each of `$0400–$0404` and zero writes elsewhere.

```mermaid
flowchart LR
  P[Saved prompt] --> M[Local Ollama model]
  M --> R[Raw reply + token metadata]
  R --> C[Strict WozMon parser]
  C --> W[Fresh py65 world]
  W --> V[Memory, write-set, sentinel & exit checks]
```

## Workstation captures (`qwen2.5-coder:1.5b`)

- **Setup:** Ollama 0.33.2 on x86_64, `qwen2.5-coder:1.5b` (`Q4_K_M`, manifest
  `d7372fd828518a4d38b1eb196c673c31a85f2ed302b3d1e406c4c2d1b64a0668`), ctx 2048,
  192-token cap, temp 0, seed 7, 4 threads, `keep_alive=0`.
- **Outcome:** Both `/api/generate` and `/api/chat` passed the `2 + 2` health
  control (`4`), and all four 6502 program proposals (unassisted + scaffolded
  on each API) failed by hitting the 192-token limit before finishing valid
  Monitor commands.

| API | Readable capture | Raw JSON |
|---|---|---|
| `/api/generate` | [Image](evidence/generate/summary.png) / [text](evidence/generate/summary.txt) | [receipt](evidence/generate/receipt.json), [control](evidence/generate/health-control.json), [unassisted](evidence/generate/unassisted.json), [scaffolded](evidence/generate/scaffolded.json) |
| `/api/chat` | [Image](evidence/chat/summary.png) / [text](evidence/chat/summary.txt) | [receipt](evidence/chat/receipt.json), [control](evidence/chat/health-control.json), [unassisted](evidence/chat/unassisted.json), [scaffolded](evidence/chat/scaffolded.json) |

## Raspberry Pi 5 captures (`phi4-mini`)

- **Proposal run (`N01`):** Pi 5 Model B Rev 1.1 (aarch64, Python 3.13.5,
  Ollama 0.32.14, `phi4-mini:latest`, manifest
  `78fad5d182a7c33065e153a5f8ba210754207ba9d91973f57dffa7f487363753`). Passed
  the arithmetic control (`4`), failed both strict program tasks
  ([receipt](evidence/pi-phi4/receipt.json), [text](evidence/pi-phi4/summary.txt),
  [image](evidence/pi-phi4/summary.png)). Completed in ~114 s with a 67.75°C
  peak and 4.31 GB minimum free RAM under the 2-second watchdog
  ([guard receipt](evidence/pi-resource-guard.json)).
- **Installed console tutor (`N02`):** Recorded on Pi release `4f06e6d`
  ([manifest](evidence/pi-console/manifest.json)):

| Command | Observed behavior | Evidence |
|---|---|---|
| `SOURCE A01 sources` | Returned lesson text directly (no model call) | [json](evidence/pi-console/source.json) |
| `ASK M01` | Wrongly abstained even though the fact was in M01 (exposed retrieval bug) | [png](evidence/pi-console/ask.png) / [json](evidence/pi-console/ask.json) |
| `HINT A03` | Explained the nonzero branch condition | [png](evidence/pi-console/hint.png) / [json](evidence/pi-console/hint.json) |
| `EXPLAIN C04` | Explained ASCII high-bit convention | [png](evidence/pi-console/explain.png) / [json](evidence/pi-console/explain.json) |
| `CHECK M05` | Abstained | [png](evidence/pi-console/check.png) / [json](evidence/pi-console/check.json) |
| `TRACE A01` | Executed 3 instructions to `$FF1F` and explained the trace | [png](evidence/pi-console/trace.png) / [json](evidence/pi-console/trace.json) |

![Actual Pi TRACE output summary](evidence/pi-console/overview.png)

**Tutor fix verified on Pi:** The `ASK M01` failure caught two real bugs
(over-aggressive action boosting in retrieval and an incomplete summary in
M01). A follow-up Pi run with the fixed code answered cleanly ("inspect memory,
change memory, and run a program"), captured in
[pi-tutor-current/result.json](evidence/pi-tutor-current/result.json) and
verified via fail-closed replay in `N02`.

![Revised-source Pi tutor result](evidence/pi-tutor-current/summary.png)

## Positive & negative verifier controls

`N01` also feeds the evaluator a hand-written passing 5-byte fill and a
6-byte variant that clobbers the upper sentinel, confirming the grader accepts
valid code and rejects clean-return overruns.

## Offline verification & fresh captures

Re-verify all saved captures without Ollama:

```bash
python -m tools.textbook_native verify docs/textbook/native/evidence/generate
python -m tools.textbook_native verify docs/textbook/native/evidence/chat
python -m tools.textbook_native verify docs/textbook/native/evidence/pi-phi4
```

Optional fresh run against an existing local Ollama service (never downloads
models; checks local blob and manifest digests first; 90 s per-request cap):

```bash
python -m tools.textbook_native capture \
  --model qwen2.5-coder:1.5b \
  --models-dir /absolute/path/to/ollama-models \
  --api chat \
  --out out/my-native-chat
```

Ollama API references: [generate](https://docs.ollama.com/api/generate),
[chat](https://docs.ollama.com/api/chat), [FAQ](https://docs.ollama.com/faq).

[Textbook home](../README.md) · [Chapter 7: Local models](../chapters/07-local-models.md) · [Chapter 8: Experiments](../chapters/08-experiments-and-controls.md)
