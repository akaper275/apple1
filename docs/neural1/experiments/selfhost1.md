# SELFHOST/1

**Core question:** Can small models bootstrap progressively higher-level tools
inside the virtual Apple-1 while preserving verifiable build ancestry?

## Bootstrap stages

Defined in `SelfHost` (`neural1/experiments.py`) and persisted via
`SelfHostArchive` (`neural1/selfhost_workflow.py`):

1. `RAW_MACHINE_CODE`: raw 6502 bytes verified by execution.
2. `MODEL_CREATED_ASSEMBLER`: assembler built on a passing Stage 1 artifact.
3. `MODEL_CREATED_LANGUAGE`: small language built on a passing Stage 2 artifact.
4. `SELF_HOSTING`: must rebuild byte-for-byte (`rebuild() == expected`) after
   removing the earlier bootstrap tool.

Every stage enforces strict parent progression and rejects unqualified or
skipped ancestry.

## Current status

- **Pi 5 run (`N1-P-8F46A3AC87392679`):** Exercised Stage 1 ingestion, exact
  archive rebuild, dependency export, and reopening through the Pi console's
  `SELFHOST` commands.
- Stages 2 through 4 are implemented in the archive/qualification engine and
  tested with synthetic fixtures, but no model has discovered an assembler or
  compiler yet.
