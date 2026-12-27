# Flash-card reading edition

Host-built ProDOS CompactFlash library combining **50 core books**, an NMOS
6502 RAM reader, **six saved CFFA1 Integer BASIC programs**, **319 supplemental
readers**, and an exact host source archive (**386 files**, **3,374 displayed
pages**). Loaded onto the physical Lexar CF card on October 28, 2026 and
verified by full readback with all six original files untouched
([audit](AUDIT-2026-10-28.md)).

[Core page sources](education/pages/) ·
[Card manifest](education/manifest.json) ·
[6502 reader source](../software/card-reader/README.md) ·
[BASIC labs](../software/basic/README.md) ·
[Combined guide](../wiki/CF-Card-Library.md) ·
[Loading & rebuilding](DEPLOYMENT.md) ·
[Built releases](releases/README.md) ·
[Original 6 files](original/README.md)

## Core image layout

| ProDOS path | Contents | Role |
|---|---|---|
| `EDUCATION/READFIRST` | Book index & controls | Book 00 entry point |
| `EDUCATION/READER` | BIN (`$06`), entry `$0800` | Core paged book reader |
| `EDUCATION/S01` … | All 42 Field Library lessons | Readings, activities, worksheets, answers |
| `EDUCATION/MODELS`, `FEATURES`, `CPULABS`, `NATIVE` | Lab guides | Summaries of host/Pi labs |
| `EDUCATION/BASICGUIDE`, `CARDGUIDE` | `U01–U06`, `K01–K04` | BASIC and card-build walkthroughs |
| `EDUCATION/BOARDATLAS` | 39 SP01 board plates | Display-safe 40-column atlas |
| `BASICLABS` | `HELLO`, `CONVERT`, `SUM`, `SORT`, `QUIZ`, `PATTERN` | Tokenized CFFA1 `BA1` files (`$F1`) |
| `UTILITIES`, `GAMES` | Original Lexar files | Preserved byte-for-byte |

The full 386-file combined edition adds `TEXTBOOK`, `WORKED`, `FEATURES`,
`RUNS`, `TEACHERS`, `NOTES`, `REFERENCE`, `ART`, `RAMDEMOS`, and `HOSTSRC`
(`SOURCE.ZIP` + `BUILD.JSON` for extracting exact case-sensitive code and
images on a modern computer).

## Rehearse without a CF card

```bash
python -m tools.textbook run U01
python -m tools.textbook run K01
python -m tools.card_image rehearse
python -m tools.card_book --out out/my-card-books
```

`card_book` compiles the 40x24 page sources, `A1BK` binary books, 6502 reader,
and manifest into a fresh output directory. `card_image rehearse` runs the real
reader and preserved CFFA1 v1.1 ROM against a virtual ProDOS card. Because
Apple-1 display text is uppercase (`$20–$5F`), lowercase ASCII examples are
spelled out (e.g., `LOWERCASE A`) and exact case-sensitive code stays on the
host / inside `HOSTSRC/SOURCE.ZIP`.

## Rebuild a candidate disk image

Hydrate the Git LFS baseline image (`128,974,848` bytes, SHA-256
`5c98a3bb8c77e4155167a1c8df353ae07697f57c939de9196b838ecf097ad836`), then run:

```bash
python -m tools.card_image build \
  --baseline preservation/cf-card/2026-08-28/apple1-cf-card-lexar-disk2-128974848.img \
  --out out/my-card-image
python -m tools.card_image inspect out/my-card-image/education-candidate.img
python -m tools.card_preview --build out/my-card-image --out out/my-card-preview
```

`card_preview` needs `pip install -e '.[textbook]'` and builds an offline HTML
browser (`out/my-card-preview/index.html`) of every recorded screen.

Every build automatically verifies:

- Baseline size and SHA-256 match the preservation manifest.
- Real CFFA1 v1.1 firmware creates the ProDOS directories/files against modeled
  ATA, cross-checked by a separate read-only ProDOS parser.
- All six original files, metadata, allocated blocks, and bytes past volume 1
  are untouched.
- Every book loads and pages cleanly through the 6502 reader with **zero card
  writes**.
- Every `BA1` program is written via `SaveBASICFile`, reloaded into cleared RAM
  via `LoadBASICFile`, and produces identical output to a cold source run.

## Running on the Replica 1 Plus (pending #15)

See [HARDWARE-HANDOFF.md](HARDWARE-HANDOFF.md) for the physical test checklist.

| Step | Keystrokes | Result |
|---|---|---|
| Open CFFA1 menu | `9000R` | CFFA1 menu |
| Select core books | `P`, `EDUCATION`, Return | Prefix set |
| Load & run reader | `L`, `READER`, Return, `Q`, `800R` | Book 00 (`READFIRST`) |
| Navigate | `N` next, `P` back, `A` answers, `M` + `00–49`, `Q` exit | Returns to `$FF1F` |

For saved BASIC programs: cold-start Integer BASIC (`E000R`), return to Monitor
via Reset, enter CFFA1 (`9003R`), set prefix `BASICLABS`, load a program with
`L`, press `Q` to warm-enter BASIC (`$E2B3`), and type `RUN`. Do not run
`E000R` after loading or it will clear RAM.

## Format constraints

- **ProDOS limits:** <= 15-char filenames, single subdirectory depth, 51 root
  entries max; volume 1 has 62,720 blocks.
- **Display & memory:** Uppercase `$20–$5F` character set (`!` borders instead
  of `|`), automatic 40-column wrap without bottom-right scroll overflow, and
  custom `A1BK` binary page records with separate regions for reader, book
  buffer, CFFA1 workspace, and ROM ([reader contract](../software/card-reader/README.md)).
- **Source exporter:** `tools.export_cf_card_sources` stages host files from
  [manifests/current.json](manifests/current.json), refuses existing output
  folders, blocks symlink/path escapes, and records SHA-256s.
