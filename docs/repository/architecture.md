# Repository architecture & house rules

Core design rules, evidence classes, and directory boundaries for this repo.
For everyday navigation, start at [README.md](../../README.md) or
[docs/PROJECT-MAP.md](../PROJECT-MAP.md).

## Core principles

1. **Models propose; deterministic code verifies.** Model text never substitutes
   for `py65` execution, recorded RAM bytes, or hash checks.
2. **Ordinary Apple-1 use stays independent.** No AI runtime or Raspberry Pi is
   required for the Replica 1 Plus, Field Library, or CF-card books.
3. **Staged research is separate from runtime facts.** Historical notes in
   `RESEARCH_STAGING` stay out of runtime code until reviewed and hashed;
   unknown 1976 prices stay `null` (no LLM estimates).
4. **Development and CI stay off-device.** Tests and demos never open serial
   ports, flash firmware, write CF cards, touch GPIO, or modify hardware.

## Directory layout

```text
.github/          CI workflow
art/              Original ASCII/portal art + provenance metadata
cf-card/          Host-side CF library build scripts, manifests, receipts
configs/          Campaign and model registry templates
data/             Structured historical research data (by review state)
docs/             Guides, textbook, Field Library, hardware logs, records
firmware/         Preserved vendor Spin source + offline recovery bundle
neural1/          Installable Python package (runtime, challenges, Pi console)
preservation/     Bit-exact preserved artifacts & manifests (never edited in place)
schemas/          JSON Schema contracts (Draft 2020-12)
software/         Apple-1 6502/BASIC programs and card reader source
tests/            Off-device test suite
tools/            ROM runners (BASIC, CFFA1), card builders, textbook & recovery tools
wiki/             Narrative project wiki and build journal
```

## Evidence classes

| Class | Meaning |
|---|---|
| `SOURCE` | Project-authored code, tests, schemas, lessons, and builders. |
| `AUTHORITATIVE DATA` | Records that passed source, hash, cutoff, and claim review. (The broad 1976 MULTIVERSE index currently has `0` promoted runtime rows; the Pi console uses two separately reviewed year-end-1976 CPU/RAM records.) |
| `RESEARCH STAGING` | In-progress historical research committed for review, not loaded into runtime logic. |
| `TEST FIXTURE` | Controlled synthetic inputs used to verify code behavior. |
| `GENERATED OUTPUT` | Reproducible local build/run artifacts under ignored `out/`. |
| `PRESERVED ARTIFACT` | Bit-exact external or captured files (under `preservation/` or `firmware/vendor/`); never normalize line endings or edit in place. |
| `DERIVED DOCUMENTATION` | Human summaries and guides built on top of source records. |

## Domain boundaries

- **Preservation vs. docs:** Raw bytes and manifests live under `preservation/`
  and `firmware/vendor/110REV03/`; interpretations live under `docs/`.
- **Pilot & run evidence:** Committed scientific packages (like Pilot 001)
  preserve exact run IDs, model digests, stops, and negative outcomes rather
  than treating incomplete runs as throwaway output.
- **Field Library & CF card:** Source lessons live under `docs/field-library/`.
  `tools/card_image.py`, `tools/build_cf_library.py`, and
  `tools/export_cf_card_sources.py` build and stage card outputs on the host
  without writing physical media.
- **Configuration:** `pyproject.toml` is the canonical CI and editable-install
  config (`requirements-dev.txt` adds `pyserial` for hardware diagnostic tools).
- **Wiki:** `wiki/` is the narrative entry layer pointing into `docs/` and code.

## Art and heritage references

Original project ASCII art and metadata live in `art/`. External references
(such as David Schmenk's `Apple1-Slideshow`, tracked in `docs/reference/`)
stay link-only unless redistribution rights are confirmed; `external/` is
gitignored.

## Validation checks

Every PR runs off-device checks in `.github/workflows/ci.yml`:

1. Editable install (`pip install -e '.[dev]'`)
2. `ruff check neural1 tools tests docs/textbook/examples`
3. `mypy neural1 tools`
4. Full `pytest` suite (including schema, challenge, emulator, and card checks)
5. `python tools/neural1_validate.py .` (schemas, staging guards, art, all relative markdown links)
6. `python tools/replica_recovery.py verify` and offline `rebuild` byte-match
7. `python -m tools.textbook verify docs/textbook/captures --rerun`
8. Deterministic demo asserting `serial_opened is False` and clean `git diff`
