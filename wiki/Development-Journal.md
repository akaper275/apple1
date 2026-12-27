# Build journal

Chronological log of putting together a Replica 1 Plus, a 1979 Sanyo monitor, a
386-file CF card, and a Raspberry Pi 5 companion box, including the detours and
failed runs. See [docs/STATUS.md](../docs/STATUS.md) for what is still open.

---

## Aug 27 – Sep 2, 2026: First bench runs and the FT232R glitch

Opening the Replica 1 Plus USB-serial port without sending a single byte
corrupted the video output. Pressing physical Reset brought the Monitor prompt
back. Rather than guess, we hooked up a logic analyzer and captured 120 million
samples at 4 MS/s on `TX-O` and `RX-I`. Both channels stayed digitally flat
across the entire glitch, ruling out obvious host TX garbage and leaving reset
coupling, power rails, or installed firmware as the remaining suspects.

Instead of buying an oscilloscope and disappearing into an open-ended hardware
hunt, we froze the capture ([packet](../docs/captures/2026-09-02-ft232r-open-analyzer/README.md)),
cataloged eight board photographs, and capped the next bench session at 60–90
minutes: verify 5 V and 3.3 V rails, test a spare 24LC256 EEPROM while keeping
the original chip untouched, and escalate to vendor repair if that does not fix
it ([repair plan](../docs/hardware/replica-repair-plan.md),
[issue #17](https://github.com/akaper275/apple1/issues/17)).

![Replica 1 Plus board overview](../docs/hardware/repair-context-2026-10-28/photos/board-overview.jpg)

## Aug 28 – 31, 2026: CF backup, Field Library, and Pilot 001

Before modifying the original Lexar CF card, we captured a bit-exact disk image
([manifest](../preservation/cf-card/2026-08-28/MANIFEST.md)) and archived the
manuals we had on hand. On the software side, we built the 42-lesson
[Field Library](../docs/field-library/README.md), the shared `py65` virtual
world, META/1 SQLite storage, and ran **Pilot 001** against three small local
models on a laptop RTX 4070.

The run hit two immediate walls: the laptop reached **102°C** and stopped
cooperatively after 6 of 45 cells, and the strict WozMon parser accepted **0 of
156 model turns** (models invented `LOAD` commands and wrote prose instead of
Monitor hex). Keeping that ugly result intact
([Pilot 001 report](../docs/neural1/research/pilot-001/README.md)) gave us a
clear baseline for every parser and prompt improvement afterward.

## Sep 10, 2026: Commissioning the Raspberry Pi 5 box

Moved local inference off the laptop onto a Raspberry Pi 5 with a dedicated 1 TB
SSD, UUID-checked mounts (`findmnt`, refusing silent fallback to the microSD
card), thermal and `vcgencmd` throttling guards, and automatic Ollama startup
when the SSD connects. A post-boot `phi4-mini` run (`N1-P-5898735E8998CC35`)
produced 3 responses and 8 accepted WozMon commands at a peak temperature of
63.9°C, alongside rejected and negative outcomes across the five experiment
families ([Pi closeout](../docs/neural1/operations/pi-closeout-2026-09-10.md)).

![Actual Pi TRACE output summary](../docs/textbook/native/evidence/pi-console/overview.png)

## Oct 5, 2026: Locking the R04 wooden enclosure

Settled on [R04](../docs/hardware/enclosure/README.md) after working through
R01–R03: a 12.09° upward-sloping keyboard deck meeting a flat rear shelf sized
for the 1979 Sanyo VM-4209 monitor, with 16 mm conservative clearance above the
upright CFFA1+CF stack
([drawing](../docs/hardware/enclosure/Apple1_Wooden_Enclosure_R04.pdf)).
As-built measurements and photos will go into the
[build storyboard](../docs/hardware/build-storyboard/README.md) once the wood
is cut and fitted.

## Oct 27 – 28, 2026: Textbook, 6502 card reader, CF card, and recovery kit

A focused off-device sprint tied the educational and hardware tooling together:

- **110-lab worked textbook:** 15 chapters connecting the 42 Field Library
  lessons, 6502 assembly, local models, and real preserved Integer BASIC and
  CFFA1 v1.1 ROM execution, plus a primary-source erratum fixing an earlier
  reset-vector note ([textbook](../docs/textbook/README.md)).
- **386-file CF-card edition:** Wrote a 55-line NMOS 6502 paged reader
  ([`cf-card/reader.s`](../cf-card/reader.s)), packed 50 core books, 6 saved BA1
  BASIC programs, 319 supplemental readers, and an exact source archive, loaded
  it onto the Lexar card, and read every byte back to verify all six original
  programs were untouched ([audit](../cf-card/AUDIT-2026-10-28.md)).
- **Offline Propeller recovery kit:** Built a byte-reproducible `110REV03`
  bundle with pinned OpenSpin, PropLoader, and verified GCC/Clang rebuilds
  ([package](../firmware/recovery/110REV03-2026-10-28/README.md)).

![CFFA1 paged reader tour](../docs/textbook/card-preview/reader-tour.gif)

---

## Next on the bench

1. Run the 60–90 min Replica 1 Plus power check and spare-EEPROM trial
   ([issue #17](https://github.com/akaper275/apple1/issues/17)).
2. Verify the CF-card reader and saved BASIC programs on physical hardware
   ([issue #15](https://github.com/akaper275/apple1/issues/15)).
3. Build, fit-check, and photograph the R04 enclosure for the
   [build storyboard](../docs/hardware/build-storyboard/README.md).
4. Benchmark local models against the
   [6-tier 6502 challenge ladder](../docs/neural1/challenges.md).

## New bench entry template

```markdown
## YYYY-MM-DD: Short title

What changed or what we tried. One paragraph on what actually happened,
including surprises or failures. Link raw logs or photos if saved.

- **Result:** worked / partial / failed / inconclusive
- **Next:** one concrete step
```

[Wiki home](Home.md) · [Builder guide](For-Builders.md) · [Project highlights](Project-Highlights.md)
