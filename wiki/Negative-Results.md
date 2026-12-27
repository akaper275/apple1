# Negative results & lessons learned

Keeping failed runs next to working ones makes later progress measurable.

## Key negative records

| Record | What happened | Why it mattered |
|---|---|---|
| [Pilot 001 negative results](../docs/neural1/research/pilot-001/negative-results.md) | 0/156 strict-parser acceptances; laptop hit 102°C after 6/45 cells. | Showed small models invent `LOAD` commands and emit prose; drove the strict parser contract and move to the Pi 5. |
| [Pi closeout family outcomes](../docs/neural1/operations/pi-closeout-2026-09-10.md#limits-and-preserved-history) | Rejected 1976 genomes, negative RAM REPUBLIC ending, and 256-byte coverage failures. | Confirmed the evaluator rejects broken candidates instead of rubber-stamping runs. |
| [FT232R Sep 2 trace](../docs/captures/2026-09-02-ft232r-open-analyzer/README.md) | Display corrupted on port open while both UART lines stayed flat over 120M samples. | Ruled out simple host TX garbage and focused effort on the spare-EEPROM recovery plan. |

## What to log when a run fails

Save the run ID, exact config and model digest, transcript, stopping reason,
and error class (keeping provider errors, parser rejections, valid negative
outcomes, and missing data distinct). See
[docs/neural1/research/negative-results.md](../docs/neural1/research/negative-results.md).

[Wiki home](Home.md) · [Previous: For researchers](For-Researchers.md) · [Next: Build journal](Development-Journal.md)
