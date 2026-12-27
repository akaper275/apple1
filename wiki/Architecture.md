# Architecture

One rule sits at the center of NEURAL1: **models propose; deterministic `py65`
execution decides.**

```text
Challenge / experiment spec + model identity + seed
                    |
                    v
          Model proposes WozMon commands
                    |
                    v
          Strict parser checks syntax
                    |
                    v
       Virtual Apple-1 executes on py65
                    |
                    v
   Independent evaluator checks public + hidden cases
                    |
                    v
  Transcripts + checkpoints + META/1 + verified bundles
```

## Module map

| Layer | Role | Source |
|---|---|---|
| Model adapters | Local Ollama, `llama.cpp`, fake, and fail-closed replay | [models.py](../neural1/models.py), [provider_factory.py](../neural1/provider_factory.py) |
| Virtual world | 64 KiB `py65` world, WozMon session, optional 256-byte confinement | [world.py](../neural1/world.py) |
| 6502 challenges | 6-tier ladder with hidden test vectors and trace feedback | [challenges.py](../neural1/challenges.py) |
| Experiment families | Five family definitions and campaign evaluators | [family_runner.py](../neural1/family_runner.py), [experiments.py](../neural1/experiments.py) |
| Runtime & campaigns | Manifests, snapshots, atomic checkpoints, tail recovery | [runtime.py](../neural1/runtime.py), [campaign.py](../neural1/campaign.py) |
| Evidence & exports | SQLite META/1 claim graph and hash-verified bundles | [meta_store.py](../neural1/meta_store.py), [bundle.py](../neural1/bundle.py) |
| Pi console & guards | Storage UUID checks, thermal/throttle watchdog, worker lifecycle | [application.py](../neural1/application.py), [deployment.py](../neural1/deployment.py) |

In `tools/`: preserved-ROM runners for Integer BASIC
([apple1_basic.py](../tools/apple1_basic.py)) and CFFA1 v1.1
([cffa1_model.py](../tools/cffa1_model.py)), the CF-card builder
([build_cf_library.py](../tools/build_cf_library.py)), textbook capture runner
([textbook.py](../tools/textbook.py)), and offline Propeller recovery tooling
([replica_recovery.py](../tools/replica_recovery.py)).

See [ADR-0001](../docs/neural1/decisions/ADR-0001-shared-virtual-runtime.md),
[system overview](../docs/neural1/architecture/system-overview.md), and
[repository architecture](../docs/repository/architecture.md) for deeper notes.

[Wiki home](Home.md) · [Previous: What is NEURAL1?](What-is-NEURAL1.md) · [Next: Experiments](Experiments-and-Discoveries.md)
