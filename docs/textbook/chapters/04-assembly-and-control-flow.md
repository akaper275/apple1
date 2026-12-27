# 4. Write 6502 assembly as state changes

By the end of this chapter you will copy a byte table with bounds checks, trace
arithmetic flags, follow subroutine calls on the hardware stack, and debug
zero-page pointers. Predict each lab before running it.

## 4.1 Start with a routine contract

Write down inputs, outputs, memory bounds, modified registers, and exit before
coding. For our first copy routine:

| Property | Contract |
|---|---|
| Input | Five bytes (`HELLO`) stored right after the code |
| Output | Five bytes copied to `$0400–$0404` |
| Bounds | Sentinels at `$03FF` and `$0405` stay `$A5` |
| Clobbered registers | `A`, `Y` (`X` untouched) |
| Exit | `JMP $FF1F` (Monitor warm entry) |

The `$A5` sentinels turn a silent off-by-one write into an immediate failure.

## 4.2 Values vs. addresses

Run [T01](../features/T01.md) and compare:

```asm
LDA #$20       ; A = literal $20
LDA $20        ; A = byte at zero-page $0020
LDA $0420      ; A = byte at absolute $0420
```

`#` makes a huge difference. Loads update `A`, `N`, and `Z` without altering
source memory; stores copy a register to RAM without changing flags.

All 56 documented NMOS 6502 mnemonics are in [reference/6502.md](../reference/6502.md).
Skip 65C02 additions (`STZ`, `BRA`, `PHX`, `PLY`), which do not exist on an
NMOS 6502.

## 4.3 Labels name addresses

The built-in lesson assembler (`neural1/assembler.py`) supports labels,
semicolon comments, and `.BYTE`, using the caller's origin (usually `$0300`):

```asm
LDY #$00
COPY: LDA DATA,Y
STA $0400,Y
INY
CPY #$05
BNE COPY
JMP $FF1F
DATA: .BYTE $48,$45,$4C,$4C,$4F
```

`COPY` and `DATA` vanish at assembly time into numeric addresses. The two-pass
assembler resolves sizes cleanly so forward labels do not shift between zero-page
and absolute addressing (tested in [T09](../features/T09.md)).

## 4.4 Trace the indexed copy

In [T02](../features/T02.md), a prelude writes `$A5` sentinels, then the loop
runs five passes:

| Pass | `Y` before | Source | Destination | `Y` after | Repeat? |
|---|---:|---|---|---:|---|
| 1 | 0 | `DATA+0` (`H`) | `$0400` | 1 | yes |
| 2 | 1 | `DATA+1` (`E`) | `$0401` | 2 | yes |
| 3 | 2 | `DATA+2` (`L`) | `$0402` | 3 | yes |
| 4 | 3 | `DATA+3` (`L`) | `$0403` | 4 | yes |
| 5 | 4 | `DATA+4` (`O`) | `$0404` | 5 | no |

`CPY #$05` sets `Z = 1` once `Y` hits 5, so `BNE` falls through. Change `#$05`
to `#$06` in a scratch copy: the program still exits cleanly, but the `$0405`
sentinel catches the overrun. Also notice that bottom-tested loops always run
at least once; add a leading zero check if `N = 0` is possible.

## 4.5 Branch offsets start from the next instruction

Run [T09](../features/T09.md). With `BNE` at `$0303`, the next `PC` is `$0305`;
jumping back to `$0302` needs `-3` (`$FD`), encoding as `D0 FD`.

Relative branches reach `-128..+127` from the following instruction (`$0300`
can branch to `$0381`, not `$0382`). For longer jumps, invert the branch over
a 3-byte `JMP`. And watch which instruction last touched the flags: inserting
`LDA` between `CPY` and `BNE` overwrites `Z`.

## 4.6 Carry (`C`) vs. overflow (`V`)

Run [T03](../features/T03.md):

| Binary add (`C=0`, `D=0`) | Byte | `C` | `Z` | `N` | `V` |
|---|---|---:|---:|---:|---:|
| `$FF + $01` | `$00` | 1 | 1 | 0 | 0 |
| `$7F + $01` | `$80` | 0 | 0 | 1 | 1 |
| `$80 + $80` | `$00` | 1 | 1 | 0 | 1 |

`C` tracks unsigned overflow past 255; `V` tracks signed overflow outside
`-128..+127`. Multi-byte addition ([T04](../features/T04.md)) relies on `C`:
`CLD` + `CLC`, add the low bytes, then `ADC` the high bytes *without* clearing
carry (`$00FF + $0001 -> $00 $01`, little-endian `$0100`).

## 4.7 Subtraction and comparison

`SBC` computes `A - operand - (1 - C)`, so set `SEC` before fresh subtraction.
[T05](../features/T05.md) contrasts:

- `5 - 3` with `SEC`: `2`, `C = 1`.
- `3 - 5` with `SEC`: `$FE`, `C = 0` (unsigned wrap).
- `5 - 3` with `CLC`: `1` (incoming borrow subtracts 1).

`CMP` sets `C = 1` when unsigned `A >= operand` and `Z = 1` on equality. Do not
use `BMI`/`BPL` after `CMP` for general unsigned or signed comparisons; use
`BCC`/`BCS` for unsigned values.

## 4.8 Bit masks and shifts

[T06](../features/T06.md) uses `AND #$7F` to clear bit 7, `ORA #$80` to set it,
and `EOR` to toggle bits. `ASL` shifts bit 7 into `C` and shifts `0` into bit
0; `ROL` rotates through `C` (`ASL` on `$81` gives `$02`, `C=1`; a following
`ROL` gives `$05`).

## 4.9 Subroutines and the hardware stack

Run [T07](../features/T07.md) to watch `SP` inside `$0100–$01FF`:

| Point | `SP` | Stack state |
|---|---|---|
| Before `JSR` | `$FF` | Empty stack |
| Inside `SUB` | `$FD` | 2-byte return address pushed |
| After `PHA` | `$FC` | Saved `A` on top |
| After `PLA` | `$FD` | `A` restored (`N`/`Z` updated) |
| After `RTS` | `$FF` | Return frame popped |

Keep `PHA`/`PLA` balanced before `RTS`. Because Monitor `R` jumps indirectly
without pushing a return frame, exit top-level programs with `JMP $FF1F`, not
`RTS` ([review notes](../review.md#manual-checks)).

## 4.10 Zero-page pointers

[T08](../features/T08.md) puts `$04FF` at `$20/$21` (`$20=$FF`, `$21=$04`):

- `LDA ($20),Y` (post-indexed): loads pointer `$04FF`, then adds `Y` (`Y=1`
  reads `$0500`, crossing a page).
- `LDA ($20,X)` (pre-indexed): adds `X` to `$20` in zero page first (`X=2`
  reads the pointer stored at `$22/$23`).

Avoid placing an indirect `JMP` pointer at `$xxFF` because of the classic NMOS
6502 page-wrap bug.

## 4.11 Edge cases in the original lessons

- **[A03](../../field-library/A03-counting-and-looping/WORKED.md):** `BNE` vs.
  `BPL` countdowns (`BPL` runs one extra iteration for `0`).
- **[T10](../features/T10.md):** In A06's 13-byte fill, starting with `Y=$FF`
  stores **one** byte at `$04FF` and exits with `Y=$FE` (not 256 stores).
- **[T11](../features/T11.md):** Line-input behavior at 127 vs. 128 characters.
- **[T12](../features/T12.md):** Steps raw `BRK`/`RTI` directly in `py65`
  (contrasted with NEURAL1's `BRK` stop marker).

## Practice

Finish `T01–T12`, `A01–A06`, and `X02`. Keep one broken variation next to your
working code so you can explain the exact instruction that caught it.

[Textbook home](../README.md) · [Previous chapter](03-monitor-and-first-program.md) · [Next chapter](05-input-output-and-debugging.md)
