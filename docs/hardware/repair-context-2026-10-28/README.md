# Replica 1 Plus board photographs & hardware reference

Reference photographs, reconciled bench timeline, and manufacturer links for
the Revision 0 Replica 1 Plus. For active bench steps, see
[replica-repair-plan.md](../replica-repair-plan.md) and
[issue #17](https://github.com/akaper275/apple1/issues/17).

The offline [`110REV03` recovery kit](../../../firmware/recovery/110REV03-2026-10-28/README.md)
is built and byte-verified off-device; physical bench recovery and compatibility
checks remain open.

## Recovered hardware photographs

Eight board photos cataloged with exact byte counts and SHA-256 digests in
[photo-manifest.json](photo-manifest.json):

| Photograph | Visible details |
|---|---|
| [Board overview](photos/board-overview.jpg) | Revision 0 silkscreen, ReActiveMicro branding, reset/clear switches, and installed USB module |
| [Propeller close-up](photos/propeller-closeup.jpg) | `P8X32A-D40` markings, orientation, and adjacent EEPROM |
| [Powered board](photos/powered-board.jpg) | Powered top view showing `Q1`/`C9`/`R10` area |
| [CFFA1 and CF](photos/cffa1-card.jpg) | CFFA1 marked `22` with inserted Lexar CF card |
| [Alternate top view](photos/board-alternate.jpg) | Component layout and connector arrangement |
| [Rear connectors](photos/rear-connectors.jpg) | Composite video and PS/2 connector profile |
| [USB module side](photos/usb-module-side.jpg) | USB module mounting height and interconnect side view |
| [Board underside](photos/board-underside.jpg) | Solder joints and ReActiveMicro 2026 sticker |

![Revision 0 Replica 1 Plus board overview](photos/board-overview.jpg)

## Hardware timeline

| Date | Record |
|---|---|
| Aug 27, 2026 | Opening the FT232R port with no payload garbled the display; physical Reset restored the Monitor prompt. |
| Sep 2, 2026 | Logic-analyzer capture (120M samples at 4 MS/s) reproduced the corruption while `TX-O` and `RX-I` stayed digitally flat (`INCONCLUSIVE`; [packet](../../captures/2026-09-02-ft232r-open-analyzer/README.md)). |
| Sep 10, 2026 | Raspberry Pi 5 companion box commissioned with local `phi4-mini`, UUID-checked SSD, and automatic startup ([closeout](../../neural1/operations/pi-closeout-2026-09-10.md)). |
| Sep 11, 2026 | Logic analyzer (`0925:3881`, `fx2lafw`, D0–D7, 4 MS/s) enumerated cleanly on Pi after swapping USB cable; capture tooling staged in [PR #6](https://github.com/akaper275/apple1/pull/6). |
| Sep 12–13, 2026 | Pivoted from an open-ended scope hunt to a capped 60–90 min bench repair: rail checks, spare 24LC256 EEPROM trial (preserving the original chip), at most one further swap, then vendor support. |
| Oct 28, 2026 | 386-file CF card loaded and readback-verified ([audit](../../../cf-card/AUDIT-2026-10-28.md); physical trials in [#15](https://github.com/akaper275/apple1/issues/15)) and offline `110REV03` recovery kit built. |

## Technical references

- **Local records:** [troubleshooting.md](../../troubleshooting.md),
  [Sep 2 trace packet](../../captures/2026-09-02-ft232r-open-analyzer/README.md),
  [serial-test-protocol.md](../../serial-test-protocol.md),
  [firmware-baseline.md](../../firmware-baseline.md),
  [firmware-static-audit.md](../../firmware-static-audit.md),
  [recovery-evidence-ledger.md](../../recovery-evidence-ledger.md).
- **ReActiveMicro wiki:** [Replica 1 documentation](https://wiki.reactivemicro.com/Replica_1).
- **Revision 0 schematic (Mar 29, 2014):** [r1plus schematics PDF](http://retro.hansotten.nl/uploads/apple1/r1plus%20schematics.pdf)
  (SHA-256 `dbd707582e00d98be685e69e6c7640ae28edc1e32074778976de98f496860dbe`;
  shows `DTR -> C9 -> Q1 -> RST`, verify continuity powered down on the actual
  board).
- **Parallax P8X32A datasheet v1.4:** [D40 pinout PDF](https://tecnoedu.com/Download/Propeller-P8X32A-Datasheet-v1.4.0.pdf)
  (SHA-256 `c160519a8012990485803a4af8f2be8dde8c155725478f152f7e658121638550`).
- **Logic analyzer reference:** [SparkFun TOL-18627 grounding guide](https://www.sparkfun.com/usb-logic-analyzer-24mhz-8-channel.html).
