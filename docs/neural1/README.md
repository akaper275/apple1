# NEURAL1

NEURAL1 constrains small local language models to an Apple-1 interface: WozMon
commands, 1–4 KB of RAM (or a strict 256-byte window), and deterministic `py65`
execution. Models propose; `py65` checks what actually happened; META/1 links
results to artifact hashes.

```text
PORTAL -> COMPUTER       ordinary Apple-1, no AI needed
       -> FIELD LIBRARY  42 lessons + deterministic traces
       -> NEURAL1        virtual 6502 -> 5 families + 6-tier challenges -> META/1
```

## Experiments & benchmarks

| Track | Focus |
|---|---|
| **[6-tier 6502 challenges](challenges.md)** | `L1`–`L6` machine-code benchmarks with no solution bytes in prompts, hidden test vectors, trace feedback, `candidate_limit=256`, and two-agent RAM relay. |
| [4K MIND](experiments/4k-mind.md) | Persistent RAM across context resets, snapshots, lineage, and disturbances. |
| [1976 MULTIVERSE](experiments/1976-multiverse.md) | Period-sourced 1976 hardware genomes and schema validation. |
| [SELFHOST/1](experiments/selfhost1.md) | Multi-stage bootstrap ancestry and byte-exact rebuild checks. |
| [256-BYTE UNIVERSE](experiments/256-byte-universe.md) | Strict `$0200–$02FF` memory confinement and positive/negative controls. |
| [RAM REPUBLIC](experiments/ram-republic.md) | Isolated multi-agent coordination solely through shared RAM. |

## Guides

- **Quickstart:** [Five-minute walkthrough](getting-started.md)
- **Design:** [System overview](architecture/system-overview.md), [META/1 claim graph](meta1/claim-graph.md), [data schemas](data/schemas.md), [portal interface](interface/portal.md)
- **Pi 5 box:** [Terminal guide](operations/terminal-application.md), [Sep 10 closeout](operations/pi-closeout-2026-09-10.md), [storage layout](architecture/storage-layout.md), [recovery](operations/pi-recovery.md)
- **Research & records:** [Pilot 001](research/pilot-001/README.md), [methodology](research/methodology.md), [controls](research/experimental-controls.md), [reproducibility](research/reproducibility.md), [threats to validity](research/threats-to-validity.md), [technical report](publications/technical-report.md)
- **1976 corpus:** [Source ingestion](history/source-ingestion.md), [console corpus review](history/console-corpus-review.md)

Status and off-device safety rules: [docs/STATUS.md](../STATUS.md) and
[docs/repository/architecture.md](../repository/architecture.md).
