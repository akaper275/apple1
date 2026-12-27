# Apple-1 / Replica 1 Plus / NEURAL1

An Apple-1 Replica 1 Plus build log, a primary-source hardware history and
hands-on 6502 textbook, and **NEURAL1**: a Python lab testing what small local
language models can build inside a 4 KB RAM, 256-byte Monitor computer.

By [Alex Kaper](https://github.com/akaper275).

[Build journal](wiki/Development-Journal.md) ·
[Worked textbook](docs/textbook/README.md) ·
[6502 challenges](docs/neural1/challenges.md) ·
[CF-card library](wiki/CF-Card-Library.md) ·
[Project highlights](wiki/Project-Highlights.md) ·
[Status](docs/STATUS.md)

---

## Engineering at a glance

- **Real preserved ROM execution on `py65`:** Host runners execute the original
  Apple-1 Integer BASIC ROM ([`tools/apple1_basic.py`](tools/apple1_basic.py),
  pacing input at `$E003` so break-key checks do not swallow scripted lines) and
  the CFFA1 v1.1 firmware against a sparse copy-on-write ATA/ProDOS model
  ([`tools/cffa1_model.py`](tools/cffa1_model.py)).
- **Hand-written 6502 flash-card reader:** A 55-line NMOS 6502 doubly-linked
  paged reader ([`cf-card/reader.s`](cf-card/reader.s)) compiled into a
  checksum-verified 386-file CF card alongside the six untouched original card
  programs ([Oct 28 audit](cf-card/AUDIT-2026-10-28.md)).
- **Reproducible Propeller firmware recovery:** Offline `SOURCE_DATE_EPOCH`
  rebuilds of OpenSpin, PropLoader, and `110REV03` firmware with byte-exact
  GCC/Clang comparison and P1 header/checksum validation
  ([`tools/replica_recovery.py`](tools/replica_recovery.py)).
- **Fail-closed Raspberry Pi 5 runtime:** UUID-verified SSD checks (`findmnt`),
  atomic checkpoint/transcript recovery, thermal and `vcgencmd` throttle guards,
  and local Ollama inference ([`neural1/deployment.py`](neural1/deployment.py),
  [`neural1/campaign.py`](neural1/campaign.py), [`neural1/application.py`](neural1/application.py)).
- **6-tier 6502 LLM benchmark ladder:** Progressive tasks (`L1` through `L6`)
  with zero solution bytes in prompts, hidden test vectors, trace-driven
  debugging, a strict 256-byte window, and isolated two-agent RAM coordination
  ([`neural1/challenges.py`](neural1/challenges.py)).
- **Tested and typed:** 521 off-device tests, zero `ruff` warnings across the
  entire tree, and clean `mypy` checks across both `neural1` and `tools`.

---

## Hardware & build journal

Restoring and housing a Replica 1 Plus with a 1979 Sanyo VM-4209 monitor, a
386-file CF card, and a Raspberry Pi 5 companion box.

- **Serial glitch & repair plan:** Opening the FT232R port without transmitting
  corrupted the screen while 120M logic-analyzer samples at 4 MS/s stayed
  digitally flat. Eight board photos and a 60–90 minute spare-EEPROM recovery
  plan are staged ([repair plan](docs/hardware/replica-repair-plan.md),
  [issue #17](https://github.com/akaper275/apple1/issues/17)).
- **Wooden enclosure:** [R04 design reference](docs/hardware/enclosure/README.md)
  with a 12.09° sloped keyboard deck, flat rear shelf for the Sanyo VM-4209, and
  16 mm conservative clearance above the CFFA1+CF stack.
- **Read the full bench log:** [wiki/Development-Journal.md](wiki/Development-Journal.md)

![Replica 1 Plus board overview](docs/hardware/repair-context-2026-10-28/photos/board-overview.jpg)

## Apple-1 history & hands-on 6502 textbook

Primary-source 1976 hardware research paired with an executable 6502 course.

- **Worked textbook:** [15 chapters and 110 runnable labs](docs/textbook/README.md)
  covering hex, memory maps, 6502 assembly, local models, Integer BASIC, and the
  CF-card build.
- **42 Field Library lessons:** Self-contained packets with worksheets, primary
  citations, answers, and a reset-vector erratum ([index](docs/field-library/README.md)).
- **386-file CF-card edition:** 50 core books, 6 saved BA1 BASIC programs, 319
  supplemental readers, and an exact source archive verified by full card
  readback ([guide](wiki/CF-Card-Library.md)).
- **Display & Sanyo monitor history:** Primary-source research separating what
  Apple actually documented in 1976 (Motorola, Ball, or a TV + RF modulator)
  from how the Sanyo VM-4209 became an auction icon
  ([displays](docs/peripherals/displays/README.md)).

![CFFA1 paged reader tour](docs/textbook/card-preview/reader-tour.gif)

## NEURAL1: the constrained-AI experiment

Small local models run on a laptop GPU or Raspberry Pi 5 and interact with a
virtual Apple-1 strictly through WozMon commands (`XXXX: BB BB`, `XXXX.YYYY`,
`XXXXR`). Deterministic `py65` execution grades every proposal; META/1 links
results to artifact hashes.

- **Five experiment families:** `4K MIND`, `1976 MULTIVERSE`, `SELFHOST/1`,
  `256-BYTE UNIVERSE`, and `RAM REPUBLIC` ([overview](docs/neural1/README.md)).
- **6-tier 6502 challenge ladder:** Real machine-code tasks with hidden test
  cases (multi-carry sums, unsigned max, patching a broken routine from traces,
  256-byte hex printing, and two-agent RAM relay)
  ([`docs/neural1/challenges.md`](docs/neural1/challenges.md)).
- **Honest records:** Both [Pilot 001](docs/neural1/research/pilot-001/README.md)
  (102°C thermal stop and 0/156 strict-parser acceptances) and the working
  [Pi 5 `phi4-mini` runs](docs/neural1/operations/pi-closeout-2026-09-10.md)
  stay in the repo verbatim.

![Actual Pi TRACE output summary](docs/textbook/native/evidence/pi-console/overview.png)

---

## Try it in 60 seconds

Needs **Python 3.12+**. No GPU, model download, Pi, or physical Apple-1 required.

```bash
git clone https://github.com/akaper275/apple1.git
cd apple1
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .

python -m neural1.demos --out out/my-first-demo           # deterministic demo
neural1 list-challenges                                   # 6-tier 6502 challenge ladder
python -m tools.apple1_basic software/basic/HELLO.session # real Integer BASIC on 6502
python -m tools.textbook run C01                          # worked textbook lab
```

Follow the [five-minute walkthrough](docs/neural1/getting-started.md) to read
the demo output, or run a challenge against any local Ollama model via
`neural1 run-challenge`.

---

## Repository map

| Area | Paths |
|---|---|
| **Hardware & build log** | [`wiki/Development-Journal.md`](wiki/Development-Journal.md), [`docs/hardware/`](docs/hardware/replica-repair-plan.md), [`firmware/recovery/`](firmware/recovery/110REV03-2026-10-28/README.md), [`docs/collection/`](docs/collection/sanyo-vm-4209-1979/README.md) |
| **History, textbook & CF card** | [`docs/textbook/`](docs/textbook/README.md), [`docs/field-library/`](docs/field-library/README.md), [`cf-card/`](cf-card/README.md), [`software/`](software/ram-only/README.md), [`docs/peripherals/displays/`](docs/peripherals/displays/README.md) |
| **NEURAL1 & tools** | [`neural1/`](neural1/), [`tools/`](tools/), [`tests/`](tests/), [`configs/`](configs/neural1/pilot-001/), [`schemas/`](schemas/neural1/), [`docs/neural1/`](docs/neural1/README.md) |
| **Preservation & records** | [`preservation/`](preservation/cf-card/2026-08-28/MANIFEST.md), [`docs/captures/`](docs/captures/README.md), [`docs/repository/`](docs/repository/README.md), [`docs/neural1/operations/`](docs/neural1/operations/pi-closeout-2026-09-10.md) |

Full index: [docs/PROJECT-MAP.md](docs/PROJECT-MAP.md).

---

## Safety & development checks

All commands, tests, and CI run strictly off-device against a virtual 6502: no
serial opens, firmware writes, CF-card writes, or GPIO. Hardware work follows
separate bench checklists tracked in [docs/STATUS.md](docs/STATUS.md),
[issue #17](https://github.com/akaper275/apple1/issues/17), and
[issue #15](https://github.com/akaper275/apple1/issues/15). Evidence and
archival rules live in [docs/repository/architecture.md](docs/repository/architecture.md).

```bash
python -m pip install -e '.[dev]'
ruff check neural1 tools tests docs/textbook/examples
mypy neural1 tools
python -m pytest -q
python tools/neural1_validate.py .
python tools/replica_recovery.py verify
python -m tools.textbook verify docs/textbook/captures --rerun
python -m neural1.demos --out out/neural1-demo
```

Use an editable checkout install; the standalone wheel omits lesson and emulator
resources.

## License

Original code and documentation are licensed under the
[Apache License 2.0](LICENSE) (see [NOTICE](NOTICE) for third-party preserved
artifacts and upstream tools).
