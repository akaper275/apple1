# Replica 1 Plus serial troubleshooting log

## Current status

Serial-open display corruption is still unresolved (last live test: September 2,
2026). The active plan is [docs/hardware/replica-repair-plan.md](hardware/replica-repair-plan.md)
([issue #17](https://github.com/akaper275/apple1/issues/17)): check 5 V /
3.3 V rails, try the offline-verified
[`110REV03` recovery kit](../firmware/recovery/110REV03-2026-10-28/README.md)
on a spare 24LC256 EEPROM while keeping the original untouched, allow at most
one further swap, and use vendor repair if it still fails. Eight board photos
are indexed in [repair-context-2026-10-28](hardware/repair-context-2026-10-28/README.md).

[PR #6](https://github.com/akaper275/apple1/pull/6) holds optional
logic-analyzer capture automation if deeper reset measurements are ever needed.

---

## 2026-08-27: FT232R open with no transmit

- **Symptom:** Video output turned to garbage as soon as the Pi opened the
  FT232R USB-serial port, with zero bytes transmitted.
- **Test:** `serial_owner.py` verified both `/dev/serial/by-id` and `by-path`,
  requested `DTR=False` and `RTS=False` before opening, waited ~0.2 s, drained
  startup bytes, and closed
  ([`captures/2026-08-27-open-no-transmit-retry1.jsonl`](captures/2026-08-27-open-no-transmit-retry1.jsonl)).
- **Result:** Opened cleanly at `2026-08-27T16:42:20.901092+00:00`, drained 0
  bytes, and closed normally, yet the screen garbled immediately. Pressing
  physical Reset restored the Monitor prompt and flashing `@` cursor.
- **Takeaway (`STOP`):** Merely opening the USB-serial device disturbs the
  board. Stopped all transmit/firmware trials until we could measure the lines.

## 2026-09-02: Logic-analyzer capture of the open event

- **Test:** One controlled open under the same `DTR=False` / `RTS=False`
  policy (202.5 ms open, 0 bytes drained, 0 bytes sent), logged with a logic
  analyzer for 30 seconds at 4 MS/s on `TX-O` and `RX-I`
  ([evidence packet](captures/2026-09-02-ft232r-open-analyzer/README.md)).
- **Result:** Dense display corruption reproduced immediately. Across all
  120 million samples, both `TX-O` and `RX-I` stayed digitally high with zero
  threshold crossings. Physical Reset restored a live cursor over stale screen
  garbage (`CLEAR` was not pressed).
- **Takeaway (`INCONCLUSIVE`):** UART data transitions and wired DTR/RTS over
  the four-conductor interconnect do not explain the glitch. Unmeasured `RESn`
  coupling, analog supply/ground dips, CFFA1 load, or installed firmware remain
  the live candidates, which is why the Oct 28 plan pivots to a capped rail
  check plus spare-EEPROM trial instead of an open-ended scope hunt.
