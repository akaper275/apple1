# CF-card library

The Lexar CompactFlash card holds the October 28 combined edition: **386 files**
combining 50 core books, six saved BASIC programs, 319 supplemental readers,
an exact host source archive, and all six original card programs untouched.
Full readback matches the verified build ([audit](../cf-card/AUDIT-2026-10-28.md)).

## Reading the main books on hardware

On a working Replica 1 Plus with CFFA1:

1. From Monitor, enter `9000R` to open the CFFA1 menu.
2. Press `P` with an empty name for root, then `P` with `EDUCATION`.
3. Press `L` to load `READER` at `$0800`.
4. Press `Q` to return to Monitor, then run `0800R`.
5. Start at book **00**. Controls: **N** next, **P** back, **A** answers,
   **M** + **00–49** to jump to a book, **Q** quit.

The 50 books cover all 42 lesson readings, activities, worksheets, and answers,
six lab guides, the index, and the 39-plate board atlas. See
[core page sources](../cf-card/education/pages/) and the
[reader contract](../software/card-reader/README.md).

## Card folders & online mirrors

| Contents | Card folder | Repo path |
|---|---|---|
| 15 textbook chapters & course guides | `TEXTBOOK` | [Textbook](../docs/textbook/README.md) |
| 42 worked lesson companions | `WORKED` | [Field Library](../docs/field-library/README.md) |
| Feature labs & captured outputs | `FEATURES`, `RUNS` | [All 110 examples](../docs/textbook/coverage.md) |
| Teacher guides, worksheets, tours, annotations | `TEACHERS` | [Teacher material](../docs/field-library/teacher-materials/README.md) |
| Source notes, citations, glossary | `NOTES`, `REFERENCE` | [Review records](../docs/field-library/review/README.md) |
| ASCII art & portal | `ART` | [Artwork](../art/README.md) |
| Line-input RAM demos | `RAMDEMOS` | [Program guide](../software/ram-only/README.md) |
| Exact host source archive | `HOSTSRC` | [Built releases](../cf-card/releases/README.md) |

To open a supplemental reader (or root `START.HERE`): from `9000R`, set root
with an empty `P`, enter the folder with `P`, load `INDEX` with `L` at
**`$1000`**, quit with `Q`, and run **`1000R`**. Controls: **Space** next,
**B** back, **Q** exit.

`SOURCE.ZIP` and `BUILD.JSON` under `HOSTSRC` are host-side files (extract on a
modern computer with CiderPress) preserving exact case-sensitive source, links,
and PNG/GIF figures. Full rebuild instructions: [cf-card/DEPLOYMENT.md](../cf-card/DEPLOYMENT.md).

## Saved BASIC programs & original files

- **`BASICLABS`:** `HELLO`, `CONVERT`, `SUM`, `SORT`, `QUIZ`, and `PATTERN`
  saved as CFFA1 `BA1` files. Load via **BASICGUIDE** or
  [docs/textbook/reference/basic.md](../docs/textbook/reference/basic.md)
  (warm-start BASIC after loading; cold-starting clears RAM, and launching the
  book reader overwrites the same RAM region).
- **Six untouched originals:** `UTILITIES` (BASIC + CFFA ROM/flasher/updater)
  and `GAMES` (Lunar, Star Trek) are preserved verbatim
  ([hashes & downloads](../cf-card/original/README.md)). Full original disk
  image stays in Git LFS.

## Verification summary

- All **3,374 pages** (1,468 core + 1,906 supplemental) built and verified.
- Real CFFA1 v1.1 ROM loaded all 321 supplemental binaries on the virtual card
  with zero card writes; all six saved BASIC programs restored and ran cleanly.
- Physical Lexar card was backed up, updated, flushed, reopened, and read back
  byte-for-byte with original files and blocks outside volume 1 untouched.

Physical display, keyboard, and serial trials on the Replica 1 Plus stay
tracked in [issue #15](https://github.com/akaper275/apple1/issues/15)
([handoff](../cf-card/HARDWARE-HANDOFF.md)) and
[issue #17](https://github.com/akaper275/apple1/issues/17)
([repair plan](../docs/hardware/replica-repair-plan.md)).

[Wiki home](Home.md) · [Builder guide](For-Builders.md) · [Oct 28 audit](../cf-card/AUDIT-2026-10-28.md)
