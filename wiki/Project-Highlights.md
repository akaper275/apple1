# Project highlights

The concrete engineering choices behind the hardware tooling, the 6502
textbook, and NEURAL1. Run the
[five-minute walkthrough](../docs/neural1/getting-started.md) if you want to
see the runtime execute first.

## Technical decisions you can inspect in code

| Engineering problem | Approach | Source & tests |
|---|---|---|
| Running real 1976 ROMs on a modern host | Execute preserved Apple-1 Integer BASIC and CFFA1 v1.1 binaries on `py65`, releasing BASIC input lines at `$E003` so break-key polling does not eat scripts, and emulating ATA registers with sparse copy-on-write blocks | [apple1_basic.py](../tools/apple1_basic.py), [cffa1_model.py](../tools/cffa1_model.py) |
| Reading the full course on real Apple-1 flash media | 55-line NMOS 6502 doubly-linked paged reader at `$1000` compiled into a 386-file ProDOS CF card with full readback verification | [reader.s](../cf-card/reader.s), [build_cf_library.py](../tools/build_cf_library.py) |
| Offline Propeller firmware recovery | Reproducible `SOURCE_DATE_EPOCH` builds of OpenSpin, PropLoader, and `110REV03` with P1 binary/EEPROM header and checksum verification | [replica_recovery.py](../tools/replica_recovery.py), [test_replica_recovery.py](../tests/test_replica_recovery.py) |
| Separating LLM claims from real execution | Strict WozMon parser, independent `py65` execution, and a 6-tier 6502 challenge ladder with hidden test vectors and trace feedback | [world.py](../neural1/world.py), [challenges.py](../neural1/challenges.py), [test_neural1_challenges.py](../tests/test_neural1_challenges.py) |
| Crash-safe local-model campaigns | Atomic JSON checkpoints with `fsync`, transcript tail recovery, and immutable per-run effective model registries | [campaign.py](../neural1/campaign.py), [test_neural1_resume_protocol.py](../tests/test_neural1_resume_protocol.py) |
| Pi storage loss and thermal limits | `findmnt` UUID checks (no silent microSD fallback), `flock` locks, thermal and `vcgencmd` throttle guards, and space/paren-safe `/proc/<pid>/stat` parsing | [deployment.py](../neural1/deployment.py), [application.py](../neural1/application.py), [test_neural1_application_status.py](../tests/test_neural1_application_status.py) |
| Traceable run records | SQLite META/1 claim graph, content-addressed snapshots, and hash-verified export bundles | [meta_store.py](../neural1/meta_store.py), [bundle.py](../neural1/bundle.py) |

The off-device [CI workflow](../.github/workflows/ci.yml) runs `ruff` across
`neural1`, `tools`, `tests`, and textbook examples, `mypy neural1 tools` across
all 70 modules, the 521-test `pytest` suite, markdown/schema validation,
offline firmware rebuilds, all 110 textbook capture reruns, and the demo.

## Honest outcomes & open items

- **Pi 5 inference works:** `N1-P-5898735E8998CC35` ran `phi4-mini` end-to-end
  with 8 accepted commands, matching replay, and a 63.9°C peak
  ([closeout](../docs/neural1/operations/pi-closeout-2026-09-10.md)).
- **Failures stay on record:** Pilot 001's 102°C thermal stop and 0/156
  strict-parser acceptances remain intact
  ([report](../docs/neural1/research/pilot-001/README.md)).
- **Open bench work:** Replica 1 Plus serial corruption
  ([issue #17](https://github.com/akaper275/apple1/issues/17)), physical
  CF-card trials ([issue #15](https://github.com/akaper275/apple1/issues/15)),
  and building the R04 wooden enclosure.

[Wiki home](Home.md) · [Architecture](Architecture.md) · [Build journal](Development-Journal.md)
