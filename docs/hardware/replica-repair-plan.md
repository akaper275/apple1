# Replica 1 Plus repair plan

**Goal:** Restore dependable serial and standalone operation in one capped
60–90 minute bench session (~$60 parts/tools budget, no oscilloscope purchase).
Check basic power rails, try a spare 24LC256 EEPROM while keeping the original
chip untouched, allow at most one further targeted swap, and escalate to vendor
repair or board replacement if that fails.

[Issue #17](https://github.com/akaper275/apple1/issues/17) ·
[8 recovered board photos](repair-context-2026-10-28/README.md) ·
[CF acceptance #15](https://github.com/akaper275/apple1/issues/15)

## Background

Opening the FT232R USB-serial port without sending a byte corrupted the video
output on August 27 and September 2. Physical Reset restored the Monitor cursor.
The September 2 logic-analyzer trace (120 million samples at 4 MS/s) saw zero
digital transitions on `TX-O` or `RX-I`, leaving Propeller reset coupling,
supply rails, or installed firmware as the remaining candidates.

The practical aim is a working computer, not an endless electrical forensics
project. The older scope-first diagnostic path is kept below as an optional
branch.

| Asset | Current state |
|---|---|
| [Sep 2 trace packet](../captures/2026-09-02-ft232r-open-analyzer/README.md) | Frozen. TX-O and RX-I stayed digitally quiet; root cause inconclusive. |
| [Board photos](repair-context-2026-10-28/README.md#recovered-hardware-photographs) | 8 JPEGs show Revision 0, ReActiveMicro branding, and `P8X32A-D40`. |
| [Offline recovery kit](../../firmware/recovery/110REV03-2026-10-28/README.md) | `110REV03` binary/EEPROM images, OpenSpin, PropLoader, hashes, and rollback steps verified off-device. |
| [Pi 5 closeout](../neural1/operations/pi-closeout-2026-09-10.md) | Working; do not reimage the Pi for this repair. |
| [CF installation](../../cf-card/AUDIT-2026-10-28.md) | 386 files readback-verified; physical trials follow in #15. |

## 1. Pre-bench checklist (off-device)

The [staged `110REV03` package](../../firmware/recovery/110REV03-2026-10-28/README.md)
and [loading/rollback steps](../../firmware/recovery/110REV03-2026-10-28/LOADING.md)
are already built and checksum-verified. Before powering the board:

1. Match the Revision 0 / `P8X32A-D40` photos to the actual board and check the
   USB breakout's voltage selector (the [vendor guide](https://wiki.reactivemicro.com/Replica_1)
   specifies 5 V for its programming setup; the old capture logged 3.3 V; verify
   what the switch actually controls before moving it).
2. Stage a spare **24LC256 DIP-8 EEPROM** plus DIP puller and multimeter. Keep
   the original EEPROM labeled with orientation and stored safely; never
   overwrite it.
3. Confirm which chip is targeted: Propeller EEPROM, 6502 EPROM, and CFFA1
   firmware are separate parts.
4. Rediscover both `/dev/serial/by-id` and `/dev/serial/by-path` (the FT232R
   serial string is nonunique `00000000`).

If the spare or programming interface cannot be readied within the cap, go
straight to vendor support.

## 2. Power and standalone baseline checks

With serial closed and one known power source:

1. Record power setup, selector position, CFFA1 state, and display behavior.
   Change connections only while powered down.
2. Measure nominal **5 V and 3.3 V** rails with the multimeter at confirmed
   points (never pick probe points from a photo alone).
3. Confirm a clean standalone boot: expected power-on screen, physical Reset to
   Monitor, local keyboard input, a tiny RAM write/read, and BASIC.

| Observation | Action |
|---|---|
| Wrong external supply, bad cable, or wrong selector setting | Fix the external fault and recheck. |
| Abnormal rails persist (even after one unpowered CFFA1 removal check) | Stop and use vendor repair/replacement. Do not flash firmware on bad power. |
| Rails and standalone baseline look healthy | Proceed to step 3. |
| No stable standalone Monitor/keyboard baseline | Log the broader fault and escalate to vendor repair. |

Skip buying scopes, bench supplies, programmers, or speculative replacement ICs.

## 3. Temporary RAM trial and spare-EEPROM recovery

Follow [LOADING.md](../../firmware/recovery/110REV03-2026-10-28/LOADING.md)
with the display in view:

1. Start with a temporary **RAM load** if the reset/programming path permits
   it. Watch out for the reset trap: Propeller RAM clears on Propeller `RESn`,
   so if opening serial resets the chip, a subsequent test will silently boot
   the old EEPROM. Confirm which image is actually running.
2. If RAM loading works (or if reset makes RAM testing noisy), program and
   verify the **spare 24LC256 EEPROM** and test a real cold boot.
3. Log one outcome per change, including failures. Restoring the untouched
   original EEPROM in its marked orientation rolls back the hardware state.
4. If the spare EEPROM passes step 5 acceptance, stop.

## 4. At most one further swap, then stop

If power is clean and the spare EEPROM does not fix it, the budget allows at
most **one** more targeted substitution: a matching **P8X32A-D40 DIP-40**
Propeller (or a replacement USB breakout/cable if evidence points there),
preserving the original chip. If that still fails or hits the time/cost cap,
stop and hand the packet to vendor support:

- Eight board photos, markings, and rail/selector readings.
- [Sep 2 trace summary](../captures/2026-09-02-ft232r-open-analyzer/README.md),
  no-transmit symptom, physical-Reset recovery, and exact spare/swap outcomes.

## 5. Acceptance criteria

Close issue #17 only after recording:

- **3 clean cold boots** using normal Reset/Clear startup.
- **5 normal serial connection cycles** without unexpected screen corruption
  (a failure ends that attempt).
- Working local keyboard plus **both** host-to-Replica and Replica-to-host
  bytes at 9600 8N1, no flow control (`TEST` + CR at 500 ms/char per
  [serial-test-protocol.md](../serial-test-protocol.md)), followed by a tiny
  Monitor RAM write/read.
- One short read-only CFFA1 check after unpowered reinstallation, then hand off
  to [cf-card/HARDWARE-HANDOFF.md](../../cf-card/HARDWARE-HANDOFF.md) for #15.

Log before/after setup, exact image/part hashes, and results in a new dated
capture folder, then update #17, [troubleshooting.md](../troubleshooting.md),
[STATUS.md](../STATUS.md), and the [Build journal](../../wiki/Development-Journal.md).

## Optional diagnostic branch (only if needed)

If you later choose deeper electrical diagnosis or vendor support requests a
measurement, [PR #6](https://github.com/akaper275/apple1/blob/6d644d26425e8f62e48b9627b1c56430be144cbc/docs/hardware/propeller-reset-power-reference.md)
and its [session card](https://github.com/akaper275/apple1/blob/6d644d26425e8f62e48b9627b1c56430be144cbc/docs/captures/propeller-reset-power-next-session.md)
document the `U7` pin 11 / `Q1` collector (`RESn`) and `DTR -> C9 -> Q1` path
(separate from the 6502/6821 RESET button). Verify continuity and `Q1` pinout
powered down first. Reference docs:
[SparkFun analyzer grounding guide](https://www.sparkfun.com/usb-logic-analyzer-24mhz-8-channel.html)
and [Parallax P8X32A datasheet](https://tecnoedu.com/Download/Propeller-P8X32A-Datasheet-v1.4.0.pdf).
