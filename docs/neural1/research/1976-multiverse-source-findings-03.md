# 1976 MULTIVERSE Source Findings 03

**Date:** 2026-08-30  
**Scope:** Pre-March-1976 retail and vendor-book pricing that strengthens the
Apple-1 economic baseline.

## Finding 1: January 1976 *BYTE* retail covers almost all Apple-1 standard TTL

An International Electronics Unlimited (Monterey, CA) price sheet in *BYTE*
(Jan. 1976, [PDF](https://vintageapple.org/byte/pdf/197601_Byte_Magazine_Vol_00-05_Build_a_Light_Pen.pdf))
lists every standard TTL part in the Apple-1 cross-check except `74S257`:

- `7400`: $0.14
- `7402`: $0.15
- `7404`: $0.19
- `7408`: $0.18
- `7410`: $0.16
- `7427`: $0.29
- `7432`: $0.23
- `7450`: $0.17
- `74123`: $0.85
- `74154`: $1.25
- `74157`: $0.99
- `74160`: $1.39
- `74161`: $1.25
- `74166`: $1.49
- `74174`: $1.62
- `74175`: $1.39

Sourced standard-TTL retail subtotal (excluding four `74S257` chips): **$18.17**.

## Finding 2: January 1976 retail prices `8T97B`, `NE555`, and `82S129`

An S.D. Sales ad in the same January 1976 *BYTE* issue lists:

- Signetics `8T97B` tri-state hex buffer: $1.49
- `NE555` timer: $0.49
- Signetics `82S129` 256x4 bipolar PROM: $2.95

`82S129` enters as a drawing-permitted `3601`-compatible PROM alternative
(kept distinct from Apple's actual installed `3601`).

## Finding 3: Separate 4K and 8K DRAM profiles

The Operation Manual specifies 4K supplied onboard (8 x MK4096) with sockets
for 8K (16 x MK4096), whereas the modern `XS-Computer-One` BOM lists all 16
positions. Keep `APPLE1_4K_SUPPLIED` (8 DRAMs) and `APPLE1_8K_FULL` (16 DRAMs)
separate when comparing against the $666.66 base price.

## Finding 4: Q1-1975 NASA vendor-book MK4096 price ladder

NASA NTRS report [`19750020659`](https://ntrs.nasa.gov/citations/19750020659)
reports Q1-1975 Mostek MK4096 vendor-book tiers:

- 25 pieces: ~$42 ($336 for 8 chips / $672 for 16)
- 100 pieces: ~$28 ($224 for 8 / $448 for 16)
- 1,000 pieces: ~$22 ($176 for 8 / $352 for 16)

Kept as volume-regime sensitivity numbers (not Apple's confirmed buy price).

## Finding 5: `74S257` pre-cutoff availability confirmed

A January 1973 Signetics ad in *Electronic Design*
([PDF](https://www.worldradiohistory.com/Archive-Electronic-Design/1973/Electronic-Design-V21-N01-1973-0104.pdf))
lists the `74S257` quad 2-to-1 tri-state multiplexer in volume production,
confirming availability well before March 1976 (pre-cutoff retail price tracked
separately in later findings).

## Finding 6: $120 extra-4K option kept secondary

Modern Apple-1 histories commonly cite $120 for the additional 4K RAM, but no
primary 1976 Apple price sheet or invoice confirming that figure has been
located yet. Keep it tagged `SECONDARY_CORROBORATED / PRIMARY_SOURCE_OPEN`.

## Acquisition priorities

1. Primary Apple price list/invoice for the extra-4K option.
2. Pre-March-1976 prices for `3601` PROM, `74S257`, `DS0025`, and 14.31818 MHz crystal.
3. MK4096 suffix patterns on early production boards.
4. Power regulator/transformer, PCB fabrication, and assembly-cost invoices.
