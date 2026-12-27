# 11. Preserve sources and teach clearly

Good technical documentation keeps original files intact, cites primary
sources, respects image rights, and matches its claims to what actually ran.
Those habits make any engineering repo far easier to trust and review.

## Keep evidence types distinct

A manual documents a design, a checksum identifies bytes, a transcript records
one run, and a bench photo records one physical unit. `H01–H06` and `SP01`
practice keeping timelines, replica vs. original labels, citations, and display
history straight.

## Errata and review records

The [Field Library review](../../field-library/review/README.md) tracks
structural checks across all 42 packets and flags open source questions rather
than hiding them. When the reset-vector error surfaced, it was fixed with an
explicit primary-source erratum pointing to the 1976 MOS 6500 manual while
keeping the old quote visible for transparency.

For `B05` and `F22`, host-side CF staging uses an approval manifest
(`cf-card/manifests/current.json`) and exports into a fresh folder without
touching physical media.

## Building clear demos and respecting rights

- `X03`: a 3-minute tour around one core idea, with an unpowered fallback.
- `X04`: three artifacts paired with clear limits on what each shows.
- `X05`: a small observable exercise someone else can verify.
- `F19`: validates original ASCII portal framing (`art/`). Always check reuse
  rights before copying third-party images (the PNGs in this book are rendered
  from our own lab stdout).

## Checking real understanding

Ask a learner to predict a small variation before running it, point to the
exact byte or trace line that caused the output, and name one limitation.
Continue to [Chapter 12](12-capstone.md) to assemble a full portfolio capstone.

[Textbook home](../README.md) · [Previous chapter](10-pi-operation-and-feature-reference.md) · [Next chapter](12-capstone.md)
