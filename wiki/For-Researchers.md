# For researchers

NEURAL1 isolates a specific question: **what can a small local language model
accomplish through a WozMon interface when deterministic execution checks every
output?** Start by picking the control that would disprove your hypothesis.

## Reading order

| Step | Guide | Focus |
|---|---|---|
| 1 | [6-tier 6502 challenges](../docs/neural1/challenges.md) & [Experiments](Experiments-and-Discoveries.md) | Concrete tasks, hidden tests, and experiment families |
| 2 | [Methodology](../docs/neural1/research/methodology.md) & [controls](../docs/neural1/research/experimental-controls.md) | Fixed variables, ablations, and verification |
| 3 | [Statistics](../docs/neural1/research/statistics.md) & [threats to validity](../docs/neural1/research/threats-to-validity.md) | Uncertainty and justified comparisons |
| 4 | [Reproduction guide](Reproducing-Results.md) | Model digests, seeds, transcripts, and bundle checks |
| 5 | [META/1 claim graph](../docs/neural1/meta1/claim-graph.md) | Linking claims to supporting and opposing evidence |

## Baseline records to read first

- [Pilot 001](../docs/neural1/research/pilot-001/README.md)
  ([limitations](../docs/neural1/research/pilot-001/limitations.md),
  [negative results](../docs/neural1/research/pilot-001/negative-results.md)):
  incomplete matrix, 102°C stop, 0/156 strict-parser acceptances.
- [Sep 10 Pi closeout](../docs/neural1/operations/pi-closeout-2026-09-10.md):
  native Pi operation and negative results across the five families.
- Historical data stays split by review status: the broad
  [March-1976 staging index](../docs/neural1/history/source-ingestion.md) vs.
  the two reviewed [year-end-1976 records](../docs/neural1/history/console-corpus-review.md).
  Missing prices stay `null`.

Further reading: [research agenda](../docs/neural1/research/research-agenda.md)
and the earlier [technical report](../docs/neural1/publications/technical-report.md).

[Wiki home](Home.md) · [Previous: Reproducing results](Reproducing-Results.md) · [Next: Negative results](Negative-Results.md)
