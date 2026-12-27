# RAM REPUBLIC

**Core question:** When two or more isolated local-model agents share one
Apple-1 RAM space with zero chat channel, can they inspect memory and coordinate
working code?

## How it works

- Each agent keeps a strictly private transcript (`neural1/scheduling.py`,
  `neural1/campaign.py`, `neural1/challenges.py`).
- No host-side agent-to-agent messages exist; the only shared channel is
  Apple-1 RAM read and written through WozMon commands.

## What runs today

- **Tier 6 challenge (`L6-ram-relay`):** `AGENT-A` installs an encoder at
  `$0200` (reads `$02F0`, writes `byte XOR $20` to `$0300` and ready marker
  `$A5` to `$0301`, jumps to `$0280`); `AGENT-B` examines RAM via WozMon and
  installs a consumer at `$0280` that checks `$0301 == $A5`, decodes `$0300`,
  prints the character via `$FFEF`, and jumps to `$FF1F`. Graded across 1
  public and 3 hidden inputs ([challenges.md](../challenges.md)).
- **Pi 5 baseline (`N1-P-7BCE70401CD99FD1`):** Two isolated agents ran 6 turns
  (31 accepted commands, matching replay), ending in `BRK` (a valid negative
  outcome kept on record).

## Open work

Test unseeded protocol emergence (where neither agent is told the mailbox
address or marker byte in advance) and recovery under noisy or adversarial
agents.
