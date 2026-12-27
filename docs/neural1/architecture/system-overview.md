# System overview

NEURAL1 is an installable Python 3.12+ package (`neural1/`) paired with
host-side Apple-1 hardware, ROM, and textbook utilities (`tools/`). All code
runs off-device on `py65` unless an operator explicitly runs a separate hardware
procedure.

## `neural1/` package

| Module(s) | Responsibility |
|---|---|
| `world.py` | 64 KiB `VirtualApple1World` backed by `py65`, `WozMonSession` (examine/deposit/run), and `_ExecutionMemory` for strict `candidate_limit=256` confinement. |
| `challenges.py` | Six-tier 6502/WozMon benchmark ladder (`L1`–`L6`) with hidden test vectors, public-only trace feedback, and isolated two-agent shared-RAM execution. |
| `experiments.py`, `family_runner.py`, `scheduling.py`, `lineage.py` | Five experiment families (`4k-mind`, `1976-multiverse`, `selfhost1`, `256-byte-universe`, `ram-republic`), population scheduling, and SHA-256 lineage graphs. |
| `models.py`, `provider_factory.py`, `registry.py`, `qualification.py` | Local HTTP Ollama, `llama.cpp`, `FakeProvider`, `RecordingProvider`, fail-closed `ReplayProvider`, and model digest registry. |
| `runtime.py`, `campaign.py`, `storage.py`, `bundle.py` | Content-addressed snapshots, atomic `fsync` checkpoints, crash-safe transcript tail recovery, and hash-verified export bundles. |
| `meta.py`, `meta_store.py`, `meta_console.py` | SQLite META/1 claim graph, causal levels, proof capsules, and research queue. |
| `application.py`, `deployment.py`, `storage_commissioning.py`, `console_ui.py`, `cli.py` | Interactive Pi 5 console, `systemd-run` worker lifecycle, `findmnt` UUID storage guards, thermal/`vcgencmd` watchdogs, and developer CLI (`neural1`). |
| `assembler.py`, `field_library.py`, `history.py`, `demos.py` | Two-pass 6502 lesson assembler, source-grounded lesson retrieval, 1976 corpus loaders, and deterministic demo runner. |

## `tools/` utilities

| Module(s) | Responsibility |
|---|---|
| `apple1_basic.py`, `cffa1_model.py`, `prodos.py` | Execute preserved Apple-1 Integer BASIC and CFFA1 v1.1 ROMs on `py65` against in-memory sparse ATA/ProDOS images. |
| `card_book.py`, `card_image.py`, `card_preview.py`, `build_cf_library.py`, `cf_card_audit.py` | Compile 40x24 books and the 55-line 6502 reader into verified ProDOS CF-card images and offline HTML previews. |
| `textbook.py`, `textbook_native.py` | Run, capture, and hash-verify all 110 worked textbook examples. |
| `replica_recovery.py`, `serial_owner.py`, `trace_packet.py`, `neural1_validate.py` | Reproducible `SOURCE_DATE_EPOCH` Propeller `110REV03` builds, exclusive USB-serial locking, logic-trace validation, and repo-wide schema/link checks. |

See [ADR-0001](../decisions/ADR-0001-shared-virtual-runtime.md) for why all
experiment families share one virtual world.
