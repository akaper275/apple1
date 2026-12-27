# Replica 1 Plus preservation dossier

Chain-of-custody checklist and inventory rules for the Replica 1 Plus setup.
**No firmware load, EEPROM write, or physical modification** is performed by
this dossier; active repair steps live in
[docs/hardware/replica-repair-plan.md](hardware/replica-repair-plan.md).

## Chain-of-custody log

Add one row before any bench change or live capture. Keep raw disk images,
traces, and original photos unmodified.

| UTC time | Operator | Activity | Power source | USB topology | Physical change | Evidence path | Result |
|---|---|---|---|---|---|---|---|
| | | | | | `none` unless stated | | PASS / STOP / INCONCLUSIVE |

## Hardware inventory checklist

Log observed markings, photos, and anything still uncertain (keep vendor source
archives separate from what is confirmed on the physical chip):

- Replica label, board revision, and serial number (if present).
- CPU, ROM, PIA, Propeller, CFFA1, FT232R, display, keyboard, Pi, and power
  supplies: maker, part number, condition, and photo filename.
- Jumper and DIP positions while powered down; photograph before and after any
  change.
- Cable make/model, USB endpoints, and current `/dev/serial/by-id` and
  `/dev/serial/by-path` targets.
- Monitor prompt, reset recovery behavior, packaging, manuals, and backup media.

## Recording rules

1. Separate direct observations from hypotheses and seller/vendor claims.
2. Record SHA-256 hashes for every copied image, capture, binary, and photo set.
3. Keep original filenames, URLs or physical origins, dates, and license notes.
4. Keep an untouched read-only copy of raw captures before annotating them.
5. Pass explicit file paths to `tools/support_bundle.py` (it never touches
   serial devices).
6. If the display glitches, an unexpected reset occurs, USB identities drift,
   or bytes mismatch, log `STOP`, recover to the Monitor prompt, and halt.

## Hardware notes

- The FT232R open-without-transmit glitch is logged in
  [troubleshooting.md](troubleshooting.md); follow the capped spare-EEPROM plan
  in [replica-repair-plan.md](hardware/replica-repair-plan.md) for the next
  bench session.
- `firmware/vendor/110REV03/` is the preserved vendor candidate archive; the
  original EEPROM stays untouched during spare-chip trials.
