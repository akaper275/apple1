# 9. Make runs recoverable and results verifiable

A run is much more useful when you can stop it mid-flight, resume without
duplicating turns, and prove later that exported artifacts were not altered.

## Manifests, transcripts, snapshots, and checkpoints

- **Manifest:** canonical inputs and model identity.
- **Transcript:** append-only JSONL of prompts, replies, parsed commands, and outputs.
- **Snapshot:** content-addressed (SHA-256) copy of virtual RAM (`F14`).
- **Checkpoint:** atomic JSON record pointing to the latest verified snapshot
  and transcript hash.
- **Bundle:** self-contained export directory with a SHA-256 manifest.

## Cancel and resume without duplicating work

`F05` cancels a run after turn 1 and resumes it through `CampaignEngine`,
confirming the committed turn stays intact and the final transcript has 3 turns
(not 4). On the Pi console, `RUNS`, `STATUS`, `SHOW <id>`, and
`TRANSCRIPT <id> [page]` inspect progress; `STOP <id>` cancels cleanly and
`RESUME <id>` reuses the saved effective model registry.

## Verify exports

`F06` exports a bundle, flips one byte in a temp copy, and confirms
`verify_bundle` catches the tamper. Use `EXPORT <id>` / `OPEN <path>` in the Pi
console or `neural1 export-bundle` / `neural1 verify-bundle` on the host.

## Tracking claims in META/1

`F07` writes a claim, links supporting evidence, queries claim history, and
tests rule-based tribunal thresholds in SQLite (`neural1/meta_store.py`). Browse
stored claims via `META` / `META CLAIM` / `META HISTORY` / `META QUEUE` or the
standalone `neural1-meta` CLI.

## SELFHOST archives

`F23` builds a Stage 1 `SelfHostArchive`, replays its bytes, and verifies an
export bundle. Stages 2–4 require passing parent artifacts, exact repeat
reconstruction, and behavioral controls via `SELFHOST QUALIFY`.

## Practice

Give a friend your command, raw output, and bundle manifest; have them verify
it, then alter one byte in a copy and watch verification fail.

[Textbook home](../README.md) · [Previous chapter](08-experiments-and-controls.md) · [Next chapter](10-pi-operation-and-feature-reference.md)
