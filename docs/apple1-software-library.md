# Apple-1 RAM-only software library

Small **RAM-only** 6502 Monitor programs for host emulation and future live
keyboard testing. None of these touch ROM, CFFA1, Propeller RAM, or EEPROM.

## Included programs

| File | Load address | Behavior |
|---|---:|---|
| [`software/ram-only/line-input-0300.hex`](../software/ram-only/line-input-0300.hex) | `$0300` | Reads and echoes one keyboard line into `$0400`, then returns to Monitor (`$FF1F`). |
| [`software/ram-only/line-input-echo-0300.hex`](../software/ram-only/line-input-echo-0300.hex) | `$0300` | Reads one keyboard line into `$0400`, then echoes the full buffer back out. |
| [`software/ram-only/README.md`](../software/ram-only/README.md) | — | Hand-entry notes, expected output, and recovery steps. |

Run them on the host first with `tools/apple1_emulator.py`
([emulator guide](emulator-demo-guide.md)).

## Live hardware checklist (when the Replica is ready)

1. Photograph the Monitor prompt and note power/USB setup.
2. Verify no host process has the FT232R serial port open.
3. Load one program at a time and test only its documented keyboard/display
   flow.
4. On unexpected output, press physical Reset, log `STOP`, and halt.
5. Verify host-side receipt independently rather than inferring serial health
   from local screen echo.
