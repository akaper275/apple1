# 1976 MULTIVERSE

**Core question:** Given only historically sourced 1976 parts (with the Apple-1
design itself withheld), what valid microcomputer architectures can a local
model propose?

## How it works

- `HistoricalComponent` (`neural1/experiments.py`) stores part ID, category,
  manufacturer, availability date, source IDs, typed capabilities, and an
  `authoritative` flag.
- `MachineGenome` captures component lists, `SOURCE->DESTINATION` wiring,
  hexadecimal memory maps, and timing assumptions.
- `MultiverseValidator` rejects unknown parts, unsourced parts, post-cutoff
  availability dates, and invalid address spans.

## Current corpus & status

- **Broad March-1976 research index** (`data/neural1/history/1976-research-index.json`):
  kept in `RESEARCH_STAGING` with `0` promoted runtime rows until primary
  source/hash/claim reviews finish. Missing prices stay `null`; model-estimated
  prices are forbidden.
- **Console year-end-1976 corpus** (`neural1/history.py`): two reviewed
  records (`MOS6502`, `DRAM4096-BANK`) used by the Pi console to validate
  bounded CPU/RAM placement and refresh assumptions.
- **Pi 5 run (`N1-P-FA6767B745263F82`):** `phi4-mini` emitted three typed JSON
  genomes; the validator caught and rejected unsupported 64K address ranges
  against the documented 4096-byte RAM bank.

## Open work

Promote more primary-sourced 1976 parts (CPUs, ROMs, RAMs, PIAs, TTL glue) out
of staging so models face genuine architectural and cost tradeoffs rather than
a two-part check. See [source ingestion](../history/source-ingestion.md).
