# Project status

Last updated **December 2026** (reflecting the October 28 CF/recovery builds,
the 6-tier 6502 challenge suite, and documentation cleanup).

[Home](../README.md) · [Build journal](../wiki/Development-Journal.md) · [Project map](PROJECT-MAP.md)

## Overview

| Area | Current state | Next step |
|---|---|---|
| **Replica 1 Plus / FT232R** | Sep 2 trace reproduced display corruption with flat UART channels; 8 board photos and offline `110REV03` recovery kit are ready. | Run the 60–90 min bench recovery session ([issue #17](https://github.com/akaper275/apple1/issues/17)). |
| **CF-card edition** | 386-file combined edition installed and readback-verified Oct 28; 6 original files untouched ([audit](../cf-card/AUDIT-2026-10-28.md)). | Run physical reader/BASIC trials ([handoff](../cf-card/HARDWARE-HANDOFF.md), [issue #15](https://github.com/akaper275/apple1/issues/15)). |
| **Wooden enclosure** | [R04 design](hardware/enclosure/README.md) locked (replaces R01–R03). | Build, fit-check, and photograph for the [storyboard](hardware/build-storyboard/README.md). |
| **Textbook & Field Library** | 15 chapters, 42 packets (including SP01), 110 runnable labs with real BASIC & CFFA1 ROM execution and reset-vector erratum. | Add measured hardware chapter after #15 and #17 close. |
| **NEURAL1 software** | Virtual runtime, 5 experiment families, META/1, and 6-tier 6502 challenge ladder (`neural1/challenges.py`). | Benchmark local models on `L1`–`L6`. |
| **Raspberry Pi 5 box** | Sep 10 closeout verified local `phi4-mini` inference, UUID storage guards, and automatic SSD arrival startup ([closeout](neural1/operations/pi-closeout-2026-09-10.md)). | USB 2 enclosure speed and flaky mDNS remain known limits. No reinstall needed. |
| **1976 historical corpus** | Broad March-1976 index is `RESEARCH_STAGING`; console uses 2 reviewed year-end-1976 CPU/RAM records. | Expand only from reviewed primary sources; unknown prices stay `null`. |

## Deployed Pi vs. repository head

Merging code to GitHub does not redeploy the Pi. The installed Pi runs
application commit `4f06e6d10bcbffca47c0f7554800972555085c78` with late-SSD
startup wiring from `462ec40fdb41a5f09574b84b8244442ebabd9be6`. Start it from
a normal Pi login with `neural1` ([operator guide](neural1/operations/terminal-application.md)).

The Sep 10 post-boot run `N1-P-5898735E8998CC35` (20:45 PDT / Sep 11 03:45 UTC)
produced 3 model responses and 8 accepted commands. All five experiment paths
ran, with negative outcomes kept beside Pilot 001's earlier 6/45 cells, 102°C
stop, and 0/156 strict-parser acceptances.

## Hardware & Propeller recovery

The [repair plan](hardware/replica-repair-plan.md) replaces the older
scope-first diagnostic loop with a capped bench route: verify 5 V / 3.3 V rails,
test the [staged `110REV03` package](../firmware/recovery/110REV03-2026-10-28/README.md)
on a spare 24LC256 EEPROM while keeping the original chip untouched, allow at
most one further swap, and use vendor repair if needed.
[PR #6](https://github.com/akaper275/apple1/pull/6) holds optional
diagnostic capture tooling.

## Safety boundary

Development, tests, and CI run off-device only. Serial access, firmware/EEPROM
loads, CF-card writes, GPIO, and wiring changes happen strictly under the bench
procedures linked above. For archival rules and third-party rights notes
(including scanned manuals), see [docs/repository/README.md](repository/README.md).
