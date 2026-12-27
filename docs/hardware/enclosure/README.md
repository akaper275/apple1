# Wooden enclosure design (R04)

**Current revision: R04**, locked by Alex on October 5, 2026
([drawing PDF](Apple1_Wooden_Enclosure_R04.pdf)). Replaces earlier R01–R03
drawings and chat sketches. Update this page and the PDF together on any future
revision.

The keyboard deck **slopes upward away from the user and meets a flat rear
monitor shelf flush at the same height**. The Sanyo VM-4209 sits directly on
the level rear shelf.

## Dimensions (millimetres)

| Feature | R04 spec |
|---|---|
| Overall footprint | 460 wide x 560 deep |
| Front keyboard deck, horizontal run | 210 |
| Flat rear shelf depth | 350 |
| Front deck height (from bottom) | 135 |
| Deck/shelf transition | 210 from front; 180 high |
| Rear shelf height | 180, level to rear edge |
| Keyboard deck rise / angle | 45 over 210 (~12.09°) |
| Side walls and shelf thickness | 18 |
| Keyboard deck thickness (normal) | 18 |
| Removable bottom thickness | 12 |
| Clear interior width | 424 |
| Optional raised side trim | +8 above deck |
| Feet | Additional to heights; TBD |
| Sanyo planning footprint | 230 wide x 285 deep (within depth 235–520) |
| Keyboard PCB reference | 298.45 x 139.7 (confirm against actual unit) |

Mount the keyboard parallel to the front incline. Since the woodworker has the
physical keyboard in hand, transfer the exact cutout, brackets, and keycap
clearance straight from that assembly. Wood species, finish, and joinery are
still open. Join the 18 mm sloped deck and flat shelf undersides cleanly so the
interior stays clear, and place structural shelf supports outside the CFFA1
card zone.

## CFFA1 and CompactFlash clearance

Keep the upright CFFA1 board plus inserted CF card beneath the **flat rear
shelf** (depth 430–540 from the front). Keep the motherboard horizontal with at
most 10 mm of mounting rise, including any baseplate.

| Stack item | Allocated height (mm) |
|---|---:|
| Motherboard mounts / baseplate | 10 |
| Motherboard PCB | 2 |
| Card-edge slot connector | 20 |
| Entire CFFA1 PCB (scaled estimate, padded) | 65 |
| Entire CF card length above adapter | 37 |
| **Conservative stack total** | **134** |
| Interior height (180 shelf - 18 top - 12 bottom) | **150** |
| **Remaining clearance** | **16** |

This stack intentionally double-counts vertical overlap (counting the full
adapter above the full connector, and the full CF card above the adapter) for
extra margin. Keep rails, screws, cables, and supports out of this zone; every
millimetre of extra mounting height eats directly into the 16 mm margin.

- **CFFA1 PCB height:** Estimated from a manufacturer Rev D photo (~18 px per
  3.9624 mm contact pitch, ~242 px PCB height = ~53.3 mm), rounded up to 65 mm.
- **CompactFlash card:** Spec length is 36.40 ± 0.15 mm, rounded up to 37 mm.
- **Connector:** 20 mm budget (EDAC 305/355 housing is 11.94 mm).

**CF card access:** Power down, lift off the Sanyo, unscrew the rear shelf
(use screws into threaded inserts), and pull the card out through the open top
bay. The 16 mm gap under the closed shelf is for clearance only, not card removal.

## Interior layout & open fitting work

Width planning zones across the 424 mm clear interior: 230 mm motherboard/card,
20 mm gap, 160 mm NEURAL1 area, 14 mm spare.

Still to finalize before fabrication:

- Exact keyboard cutout and mounting brackets from the physical unit.
- Motherboard placement and mounting holes inside the marked card zone.
- Revised NEURAL1 tray (the earlier 160 x 125 Rev A tray was withdrawn).
- Rear connector cutouts, shelf support bracing, and ventilation behind the
  Sanyo (museum label calls for >= 50.8 mm behind the monitor cabinet, plus
  room for the PL-259 connector and cable bend).

## Drawing identity & references

The repository PDF holds pages 1–3 of the approved four-page R04 brief (side
profile, plan view, and clearance math). Page 4's external reference photos are
omitted under the [heritage-art rules](../../repository/architecture.md#art-and-heritage-references).

- Repository PDF (3 pages, 28,823 bytes) SHA-256: `0f46b092bb7d466e223e3eca33bb9596932c3db1e8ecaf8da7099c17d486b2cb`
- Full four-page R04 brief SHA-256: `d54884b1abc9acbb5f018c876ce40ba13bc5bca13d2f29b1ed372efa84d46410`

Primary references:

- [R&D Automation CFFA1 Rev D product page](https://dreher.net/?s=projects/CFforApple1&c=projects/CFforApple1/main.php)
- [CFFA1 Manual 1.1 (installed geometry)](https://dreher.net/projects/CFforApple1/downloads/CFFA1_Manual_1.1.pdf)
- [Apple-1 expansion doc (44-pin, 0.156 in pitch)](https://apple1notes.com/wp-content/uploads/2020/07/Apple-1-Expansion-Documentation.pdf)
- [EDAC 305/355 card-edge dimensions](https://edac.net/products/card-edge-connectors/110)
- [SanDisk CompactFlash manual rev 10.1, table 2-5](https://retrocmp.de/hardware/cf-dom/sandisk.pdf)
- [Schlaepfer Datanetics PCB dimensions](https://github.com/schlae/replica-datanetics)
- [Datanetics bracket reference](https://www.willegal.net/appleii/apple1-datanetics.htm)
- [Henry Ford Sanyo VM-4209 specimen (228.6 x 260.35 x 266.7 mm)](https://www.thehenryford.org/collections/explore/artifact/400080)
- [Archived Sanyo VM-4209 service manual (220 V / 50 Hz, ~220 x 285 x 255 mm)](https://archive.org/details/manual_VM4209_SM_SANYO_EN)
