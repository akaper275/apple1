# 7. Understand local language models

A language model maps tokenized text to probable next tokens. It runs on the
modern host (laptop or Raspberry Pi 5); the virtual 6502 holds only the bytes
the strict parser lets through.

## The inference stack

| Layer | Role |
|---|---|
| Weights | Learned parameters (e.g., GGUF blobs) |
| Tokenizer | Converts text to model-specific token IDs |
| Runtime | Loads weights and runs generation (Ollama or `llama.cpp`) |
| Prompt | Instructions, task contract, and allowed observations |
| Parser | Strict filter accepting only valid WozMon commands |
| Evaluator | Deterministic `py65` execution and memory/output checks |
| Recording | Saved prompt/response/hash log for replay |

Run `L01` to see why token counts differ from word counts, character counts,
and Apple-1 bytes.

## Quantization and memory math

Rough weight size is `parameters * bits / 8`: `L02` computes `750 MB` for
1.5 billion 4-bit weights. Real process RAM runs higher once KV cache,
quantization scales, activations, and runtime buffers are included, and grows
with context length.

Do not identify a model by a mutable tag like `:latest`. Pin both the Ollama
manifest digest and GGUF weight digest (`L05`).

## Context vs. durable RAM

A model's conversation history can be cleared while virtual 6502 RAM stays
intact (`L03`, `F15`). Keeping each agent's private transcript isolated while
sharing one RAM space is the core mechanic behind `4K MIND` and `RAM REPUBLIC`.

## Talking to local Ollama

Ollama serves locally at `http://localhost:11434/api`: `/api/tags` returns
installed models and digests; `/api/generate` and `/api/chat` run inference
([API intro](https://docs.ollama.com/api/introduction),
[tags](https://docs.ollama.com/api/tags),
[generate](https://docs.ollama.com/api/generate)). `neural1/models.py` enforces
loopback-only URLs, timeouts, and token caps (`F21`).

For real workstation and Pi 5 runs, read [native/README.md](../native/README.md)
and run `N01` (`F16` and `L06` also read saved Pi records). Notice how `N01`
splits a tiny arithmetic health check (`2 + 2`) from the 6502 programming task:
a model can answer `4` cleanly and still fail the strict WozMon task.

## Grading proposals

`L04` shows the strict parser rejecting prose, assembly mnemonics, and shell
commands before anything touches RAM. `L08` pairs a passing positive control
with a failing negative control to verify the grader itself.

## Practice

Trace one turn from prompt to parser to `py65` execution to memory readback,
naming one failure mode at each handoff.

[Textbook home](../README.md) · [Previous chapter](06-algorithms-basic-and-creative-computing.md) · [Next chapter](08-experiments-and-controls.md)
