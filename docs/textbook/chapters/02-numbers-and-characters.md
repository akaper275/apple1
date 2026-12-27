# 2. Numbers, bits, and characters

A single byte can mean an unsigned integer, a signed branch offset, an ASCII
letter, or part of an address. Always track which interpretation the program
expects.

## Hexadecimal

One byte is 8 bits (256 patterns), so two hex digits represent any byte cleanly
(4 bits per digit). Decimal `42` is `2 * 16 + 10`, written `$2A`. A 16-bit
address takes four hex digits. Here `$` always means hexadecimal.

Work [S03](../../field-library/S03-your-first-hex-number/WORKED.md) and
[C03](../../field-library/C03-binary-bits-and-bytes/WORKED.md), breaking each
byte into its high and low nibble by hand.

## Unsigned vs. signed bytes

- Unsigned: `$FF` is `255`.
- Signed (two's complement): `$FF` is `-1`, and `$FD` is `-3`.

Relative branch instructions (`BNE`, `BEQ`, `BCC`, `BCS`, `BPL`, `BMI`) use
signed 8-bit offsets added to the `PC` immediately *after* the two-byte branch.

8-bit addition wraps: `$FF + $01` yields `$00` with **Carry (`C`) = 1**.
**Overflow (`V`)** tracks signed overflow (such as `$7F + $01 = $80`). Never
mix up `C` and `V`.

## Flags as inputs

`ADC` computes `A + operand + C` (and uses BCD if decimal mode `D` is set).
`LDA` leaves `C` untouched, so clear `CLD` and `CLC` before fresh binary
addition instead of trusting simulator startup defaults. Run both carry cases
in [C05](../../field-library/C05-instructions-change-state/WORKED.md).

## Characters and the Apple-1 high bit

In 7-bit ASCII, `'A'` is `$41` and carriage return is `$0D`. Apple-1 keyboard
hardware sets bit 7 high (`$80`), so `'A'` arrives as `$C1` and Return as
`$8D`. `AND #$7F` strips bit 7 back to standard ASCII.

Run [C04](../../field-library/C04-characters-become-numbers/WORKED.md) and
trace why comparing `$8D` against `$0D` fails unless bit 7 is masked off first.

## Little-endian addresses

The 6502 stores 16-bit addresses low byte first: `STA $0400` encodes as
`8D 00 04`, and `JMP $FF1F` encodes as `4C 1F FF`. The opcode tells the CPU how
many following bytes are operands, so a `D0` byte inside an address is data,
not a `BNE` opcode.

## Quick checks

1. Decimal `200` in hex and binary: `$C8`, `11001000`.
2. `$FE` unsigned vs. signed: `254` and `-2`.
3. A branch at `$0303` with operand `$FD` has base `$0305` and target `$0302`.

Practice decoding a full listing in
[X01](../../field-library/X01-hex-scavenger-hunt/WORKED.md).

[Textbook home](../README.md) · [Previous chapter](01-the-machine.md) · [Next chapter](03-monitor-and-first-program.md)
