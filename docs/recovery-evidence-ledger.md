# Firmware recovery evidence ledger

**Current status:** Offline `110REV03` recovery kit built and verified;
physical bench test pending. The original EEPROM is
**not eligible for EEPROM programming** under this plan; it stays labeled and
untouched while a spare 24LC256 DIP-8 chip serves as the trial target.

## Active spare-EEPROM route (Oct 28 plan)

Tracked in [issue #17](https://github.com/akaper275/apple1/issues/17) and
[docs/hardware/replica-repair-plan.md](hardware/replica-repair-plan.md):

| Check | Status / next action |
|---|---|
| Board identity | [8 board photos](hardware/repair-context-2026-10-28/README.md) show Revision 0, ReActiveMicro branding, and `P8X32A-D40`. Confirm live setup and voltage selector on the bench. |
| Vendor candidate | `firmware/vendor/110REV03/provenance.json` hashes the vendor Spin source. |
| Electrical baseline | Measure 5 V and 3.3 V rails and verify standalone Monitor/keyboard boot before loading anything. |
| Recovery kit | [110REV03-2026-10-28](../firmware/recovery/110REV03-2026-10-28/README.md): pinned OpenSpin and PropLoader, 6,992-byte binary, 32 KB EEPROM image, byte-identical GCC/Clang rebuilds, hashes, and [LOADING.md](../firmware/recovery/110REV03-2026-10-28/LOADING.md). |
| Original EEPROM | Pull powered down, label orientation, store safely. Program only the spare 24LC256. |
| Active-image check | Log RAM vs. EEPROM boot so a Propeller reset cannot mask a failed RAM load behind the old EEPROM. |
| Acceptance | Pending: 3 cold boots, 5 serial cycles, keyboard + bidirectional serial, and a short CFFA1 read. |

Restoring the untouched original EEPROM rolls back the hardware state. If the
spare-EEPROM trial and at most one further targeted swap fail, escalate to
vendor support.

## Historical original-EEPROM overwrite gates (superseded)

Kept for reference only. The stricter original-chip overwrite path stays
disabled; the spare-EEPROM route above replaces the requirement to complete an
oscilloscope/reset root-cause campaign before trying recovery.

| Gate | Required evidence | State | Path |
|---|---|---|---|
| Board identity | Revision, labels, photos | Partial | `docs/hardware/plus-io-map.md` |
| Candidate hashes | Source URL, archive, SHA-256s | Present | `firmware/vendor/110REV03/provenance.json` |
| Installed-image readback | EEPROM dump or vendor confirmation | Missing | None |
| Recovery package | Verified binary, tools, hashes | Built for spare route | `firmware/recovery/110REV03-2026-10-28/` |
| Reset/open cause | Measured control/board path | Inconclusive at STOP | `docs/troubleshooting.md` |
| Overwrite approval | Explicit user approval for original chip | Disabled | None |

## Logging rules

- Append new evidence rows rather than overwriting prior results.
- Keep two independently hashed copies of any recovery binary before flashing a
  spare chip.
