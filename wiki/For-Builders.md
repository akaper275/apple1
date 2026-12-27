# For builders & visitors

Physical side of the project: board, enclosure, vintage monitor, CF card, and
repair plan. For the chronological story, read the
[Build journal](Development-Journal.md).

## Hardware & collection

| Piece | Guide | Current state |
|---|---|---|
| **Replica 1 Plus & serial glitch** | [Repair plan](../docs/hardware/replica-repair-plan.md), [8 board photos](../docs/hardware/repair-context-2026-10-28/README.md), [troubleshooting](../docs/troubleshooting.md) | 60–90 min spare-EEPROM route keeps the original chip untouched ([issue #17](https://github.com/akaper275/apple1/issues/17)). |
| **Propeller recovery kit** | [`110REV03` package](../firmware/recovery/110REV03-2026-10-28/README.md) | Built and byte-verified offline with GCC/Clang rebuilds and rollback steps. |
| **CF-card edition** | [CF-card library](CF-Card-Library.md), [loading guide](../cf-card/DEPLOYMENT.md), [Oct 28 audit](../cf-card/AUDIT-2026-10-28.md) | 386 files loaded and readback-verified; 6 originals unchanged. Physical reader/BASIC tests open ([issue #15](https://github.com/akaper275/apple1/issues/15)). |
| **Wooden enclosure** | [R04 design](../docs/hardware/enclosure/README.md) and [drawing](../docs/hardware/enclosure/Apple1_Wooden_Enclosure_R04.pdf) | Design locked; build measurements and photos go in the [storyboard](../docs/hardware/build-storyboard/README.md). |
| **Displays & Sanyo VM-4209** | [Display history](../docs/peripherals/displays/README.md), [VM-4209 arrival record](../docs/collection/sanyo-vm-4209-1979/README.md) | Primary-source history separating 1976 Apple-1 manuals from later collector pairings. |
| **Preserved originals** | [Preservation dossier](../docs/preservation-dossier.md) | Inventory, hashes, and chain of custody. |
| **Showing the setup to guests** | [Visitor guide](../docs/field-library/visitor-mode/README.md) | 2-, 5-, and 15-minute unpowered tours. |

## Try the software without hardware

- [RAM-only software library](../docs/apple1-software-library.md) and
  [emulator guide](../docs/emulator-demo-guide.md)
- [Five-minute NEURAL1 walkthrough](../docs/neural1/getting-started.md)
- [Worked textbook](Textbook.md): real Integer BASIC and CFFA1 ROM execution on host

For day-to-day commands on the Raspberry Pi 5 companion box, see the
[terminal guide](../docs/neural1/operations/terminal-application.md).

[Wiki home](Home.md) · [Build journal](Development-Journal.md) · [Artwork & attribution](Artwork-and-Attribution.md)
