# 1976 MULTIVERSE historical research status (v1)

**Status:** `RESEARCH_STAGING` (off-device historical/economic corpus for the
March 10, 1976 design cutoff; `0` rows promoted to runtime authority yet).

## What the corpus establishes

### Cutoff & capability target
- **Default blind cutoff:** March 10, 1976 (`DESIGN_1976_03_10`). Later-1976
  prices, sales records, and production notes stay in separate timelines so
  they never leak into blind design experiments.
- **Capability spec:** `apple1-capability-contract-v1.json` encodes the
  Apple-1 Operation Manual capabilities as a model-independent comparison
  target.

### Package counts (Apple Drawing `00101 Rev A`)
- Base 4K digital/terminal board: **53 IC packages**.
- Full 8K digital/terminal board: **61 IC packages**.
- Optional 6501/6800 support circuitry and known drawing-vs-production
  differences are tracked in separate ledgers (`apple1-drawing-vs-as-built-v1.md`,
  `apple1-production-variants-v1.md`).

### Pre-cutoff availability
Confirmed prior to March 10, 1976: MOS 6502, MC6820 PIA, MK4096 4K DRAM,
Signetics 2504 / 2513 / 2519, standard 74xx TTL, 74S257, DS0025, and
LM320 / LM323 / LM340 regulators. Availability and pricing are tracked
separately.

## Sourced pre-cutoff retail prices (R1 small-quantity)

- **MOS 6502:** $25 (1975 intro single-unit price)
- **MC6820 PIA:** $28 (low-quantity period record)
- **Signetics 2504 / 2513 / 2519:** $9 / $11 / $4 (Jan. 1976 retail)
- **Standard 74xx TTL set:** Jan. 1976 *BYTE* retail sheet ($18.17 excluding 74S257)
- **74S257N:** $2.40 (late-1975 retail)
- **8T97B / NE555:** $1.49 / $0.49 (Jan. 1976 retail)
- **82S129 PROM (drawing-permitted 3601 alternative):** $2.95 (Jan. 1976 retail)
- **LM323K-5 regulator:** $14 (Sep. 1975 retail), plus pre-cutoff LM320/LM340 records

**Partial digital/terminal coverage (82S129 variant):** 44 of 53 IC positions
(83.0% by package count) totaling **$168.14** (**$182.14** with LM323K-5). The
9 unpriced digital slots (8 base MK4096 DRAMs + DS0025) dominate total cost, so
this is a partial sourced subtotal, not a full Apple-1 BOM.

**DRAM sensitivity (NASA Q1-1975 vendor book):** MK4096 listed at ~$42 (qty
25), ~$28 (qty 100), and ~$22 (qty 1,000), kept in separate volume tiers
(R2/R3) rather than mixed into small-quantity retail (R1).

## Open price gaps (kept `null`, never LLM-estimated)

1. Strict R1 MK4096 market price (or Apple's actual procurement price)
2. Pre-cutoff low-quantity DS0025 price
3. Pre-cutoff Intel/MMI 3601 PROM price
4. Exact Apple `LM320MP-5`, `LM320MP-12`, and `LM340MP-12` package prices
5. Pre-March-10-1976 14.31818 MHz crystal price
6. Exact passives, sockets, connectors, per-unit PCB fabrication, and assembly labor

## Surviving Apple 1976 commercial records

Recorded in `apple1-commercial-economics-ledger-v1.md` and
`apple1-procurement-cashflow-v1.json`:

- Mar. 16, 1976: $500 to Howard Cantin (PCB layout)
- Mar. 1976: $116.97 to Ramlor, Inc. (first Apple bank statement)
- Spring 1976: Byte Shop order for 50 assembled boards at $500 ($25,000 nominal)
- Jul. 1, 1976: $673.36 to Santa Clara Circuits (production PCB context)
- Jul. 15–16, 1976: $3,430 to Kierulff Electronics, $10.52 to Elmar, $24.75 to Quement
- Jul. 1976 bank statement: $6,756.14 total debits
- Retail prices: $666.66 (4K Apple-1), $75 (Apple Cassette Interface)

## Corpus rules

- **Dated price records:** Every price includes date, seller/channel, quantity,
  package, and source.
- **Separate economic regimes:** R1 hobbyist retail, R2 low-quantity trade,
  R3 volume production, R4 documented Apple payments, R5 complete rival systems.
- **No synthetic prices:** Missing prices stay `null`; comparisons report
  partial cost alongside coverage percentage.

## High-value archive targets

1. Line-item invoices behind Apple's payments to Kierulff ($3,430), Santa Clara
   Circuits ($673.36), Ramlor ($116.97), and Cramer Electronics.
2. Original Byte Shop purchase order and Stanford Apple supplier invoices.
3. Primary Apple price sheet confirming the reported $120 4K expansion option.
4. Pre-March-1976 distributor catalogs pricing MK4096 and DS0025.

See `multiverse-challenge-001-strict-march-1976.md` for the blinded `N1-MV-C001`
experiment spec.
