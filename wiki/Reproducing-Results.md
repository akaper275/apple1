# Reproducing results

Pick the level that matches what you want to check:

## 1. Software demo and 6502 challenges (no model required)

```bash
python -m neural1.demos --out out/my-first-demo
neural1 list-challenges
python -m pytest tests/test_neural1_challenges.py -v
```

`out/my-first-demo/summary.json` records `serial_opened: false` using fixed
fixture replies. Use a new `--out` directory for each demo you want to keep.

## 2. Verify a saved evidence bundle

```bash
neural1 verify-bundle BUNDLE_PATH
```

Checks file hashes and bundle structure without rerunning a model. Private Pi
logs and model weights stay off GitHub.

## 3. Repeat a real-model run

Preserve the model digest, generation settings, seed, prompt/protocol, runtime
revision, and snapshots. See the
[reproducibility guide](../docs/neural1/research/reproducibility.md) and
[Pilot 001 reproduction notes](../docs/neural1/research/pilot-001/reproducibility.md).
Exact replay fails closed on any unrecorded `(prompt, agent_id, seed)` tuple.

Run a challenge against a local model registry:

```bash
neural1 run-challenge L2-ram-sum --registry /path/to/registry.json --model MODEL_ID --output out/l2.json
```

[Wiki home](Home.md) · [Previous: Experiments](Experiments-and-Discoveries.md) · [Next: For researchers](For-Researchers.md)
