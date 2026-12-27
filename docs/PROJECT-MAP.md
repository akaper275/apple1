# Project map

Directory of guides, code, and preserved records, mirroring the structure in
[README.md](../README.md). See [STATUS.md](STATUS.md) for current progress and
open bench items.

## Hardware & build log

| Topic | Path |
|---|---|
| Chronological build story | [Build journal](../wiki/Development-Journal.md) |
| Replica 1 Plus serial repair | [Repair plan](hardware/replica-repair-plan.md), [8 board photos](hardware/repair-context-2026-10-28/README.md), [troubleshooting](troubleshooting.md) |
| Propeller recovery kit | [Staged `110REV03` package](../firmware/recovery/110REV03-2026-10-28/README.md), [vendor baseline](firmware-baseline.md), [recovery ledger](recovery-evidence-ledger.md) |
| Wooden enclosure | [R04 design](hardware/enclosure/README.md) and [drawing](hardware/enclosure/Apple1_Wooden_Enclosure_R04.pdf) |
| Physical build photos & checklist | [Build storyboard](hardware/build-storyboard/README.md) |
| Sanyo VM-4209 & display research | [Display history](peripherals/displays/README.md), [VM-4209 arrival record](collection/sanyo-vm-4209-1979/README.md), [preservation dossier](preservation-dossier.md) |
| Serial & analyzer tooling | [Serial test protocol](serial-test-protocol.md), [capture index](captures/README.md), [Sep 2 packet](captures/2026-09-02-ft232r-open-analyzer/README.md), [trace validation](logic-trace-validation.md), [support bundle](host-support-bundle.md) |
| Earlier plans | [Plan index](plans/README.md) |

## Apple-1 history, textbook & CF-card edition

| Topic | Path |
|---|---|
| Worked course | [15-chapter textbook](textbook/README.md), [coverage register](textbook/coverage.md), [native walkthrough](textbook/native/README.md) |
| 42 lesson packets | [Field Library index](field-library/README.md), [SP01](field-library/SP01-two-boards-one-computer/README.md), [curriculum](apple1-learning-library-curriculum.md) |
| Teaching extras | [Annotations](field-library/program-annotations/README.md), [teacher materials](field-library/teacher-materials/README.md), [visitor mode](field-library/visitor-mode/README.md), [emulator runs](field-library/EMULATOR-RUNS.md) |
| Flash-card edition | [CF-card guide](../wiki/CF-Card-Library.md), [loading/building](../cf-card/DEPLOYMENT.md), [Oct 28 audit](../cf-card/AUDIT-2026-10-28.md), [original files](../cf-card/original/README.md), [releases](../cf-card/releases/README.md) |
| Host emulators & demos | [RAM-only software](apple1-software-library.md), [emulator guide](emulator-demo-guide.md), [virtual LLM bridge](virtual-llm-bridge.md) |
| Firmware pre-change models | [Behavior model](firmware-behavior-model.md), [static audit](firmware-static-audit.md) |

## NEURAL1: constrained-AI experiment

| Topic | Path |
|---|---|
| Getting started | [Five-minute walkthrough](neural1/getting-started.md), [NEURAL1 overview](neural1/README.md) |
| 6-tier 6502 challenges | [Challenge ladder (`L1`–`L6`)](neural1/challenges.md) |
| Five experiment families | [4K MIND](neural1/experiments/4k-mind.md), [1976 MULTIVERSE](neural1/experiments/1976-multiverse.md), [SELFHOST/1](neural1/experiments/selfhost1.md), [256-BYTE UNIVERSE](neural1/experiments/256-byte-universe.md), [RAM REPUBLIC](neural1/experiments/ram-republic.md) |
| Evidence layer (META/1) | [META/1 architecture](neural1/architecture/meta1-architecture.md), [claim graph](neural1/meta1/claim-graph.md) |
| Architecture & contracts | [System overview](neural1/architecture/system-overview.md), [data schemas](neural1/data/schemas.md), [portal](neural1/interface/portal.md), [COMPUTER mode](neural1/interface/computer-mode.md) |
| Research & negative results | [Pilot 001](neural1/research/pilot-001/README.md), [agenda](neural1/research/research-agenda.md), [methodology](neural1/research/methodology.md), [controls](neural1/research/experimental-controls.md), [reproducibility](neural1/research/reproducibility.md), [threats](neural1/research/threats-to-validity.md), [technical report](neural1/publications/technical-report.md), [phase-2 snapshot](neural1/phase-2-status.md) |
| 1976 historical corpus | [Source ingestion](neural1/history/source-ingestion.md), [console corpus review](neural1/history/console-corpus-review.md), [tranche status](neural1/research/1976-multiverse-research-tranche-status-v1.md), [source ledger](neural1/research/1976-multiverse-source-ledger.md) |
| Pi 5 operations & storage | [Terminal guide](neural1/operations/terminal-application.md), [Pi closeout](neural1/operations/pi-closeout-2026-09-10.md), [storage lifecycle](neural1/architecture/storage-lifecycle.md), [SSD layout](neural1/architecture/storage-layout.md), [Pi image baseline](neural1/operations/pi-image-baseline.md), [archaeology](neural1/preservation/pi-image-archaeology-2026-08-30.md), [Pi recovery](neural1/operations/pi-recovery.md), [SSD commissioning](neural1/operations/ssd-commissioning.md) |

## Archive, art & code layout

- **Artwork:** [`art/`](../art/README.md), [visual system](visual-system/design-language.md), [heritage art rules](visual-system/heritage-art.md), [Apple1-Slideshow reference](reference/apple1-slideshow.md).
- **House rules & archive:** [repository index](repository/README.md), [architecture & evidence rules](repository/architecture.md), [collection archive](collection-archive.md).
- **Top-level folders:** `neural1/` (runtime & challenges), `tools/` (emulators, builders, validators), `tests/` (off-device suite), `docs/` (guides & records), `wiki/` (narrative pages), `cf-card/` & `preservation/` (card build & originals), `firmware/` (vendor source & recovery kit), `software/` (6502/BASIC sources), `configs/`, `schemas/`, `data/`, `art/`.
