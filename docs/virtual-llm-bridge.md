# Virtual Apple-1 LLM bridge

[`tools/virtual_bridge.py`](../tools/virtual_bridge.py) rehearsals an end-to-end
Apple-1 terminal loop entirely in software: it runs a `$0300` RAM program in
`tools/apple1_emulator.py`, sends the prompt to either a fixed demo reply or a
local Ollama model, wraps the reply into 40-column uppercase ASCII, and logs an
optional JSONL transcript. It has no serial-port code path (`serial_opened` is
always `false`).

## Deterministic demo (no model needed)

```bash
python tools/virtual_bridge.py \
  --program software/ram-only/line-input-0300.hex \
  --input $'ASK\r' \
  --reply "The virtual terminal is ready." \
  --transcript out/virtual-demo.jsonl
```

## Local Ollama run

Requires a local Ollama installation and pulled model:

```bash
python tools/virtual_bridge.py \
  --program software/ram-only/line-input-0300.hex \
  --input $'WHAT IS A TRANSISTOR?\r' \
  --ollama phi4-mini
```

For the main multi-turn WozMon experiment runtime and 6502 challenges, use
[`neural1`](neural1/README.md).
