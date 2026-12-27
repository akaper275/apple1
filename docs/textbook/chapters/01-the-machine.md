# 1. Build a mental model of the machine

A computer is state plus rules for changing it: the CPU fetches an instruction
from memory, decodes its opcode and operands, updates registers or RAM, and
moves to the next instruction.

## Four separate things

- **Original Apple-1:** A 1976 bare circuit board.
- **Replica 1 Plus:** A modern reproduction board implementing the same
  interface with different supporting chips.
- **NEURAL1:** Python software running on a laptop or Raspberry Pi 5.
- **Virtual 6502 world:** The `py65` execution sandbox where models test code.

Read [S01](../../field-library/S01-what-is-an-apple-1/WORKED.md) and
[SP01's board atlas](../../field-library/SP01-two-boards-one-computer/README.md)
for the chip-level comparison between original and replica designs.

## Addresses, bytes, and RAM windows

A 16-bit address space has 65,536 addresses (`$0000` through `$FFFF`), divided
into RAM, ROM, and memory-mapped I/O. The NEURAL1 world exposes a 1–4 KB RAM
window (usually starting at `$0200`).

Memory stores raw bytes. Whether a byte at `$0300` means an opcode, an ASCII
letter, or a number depends purely on what reads it. Variable names exist only
in source code; the running CPU sees numeric addresses. See
[C02](../../field-library/C02-memory-is-a-map/WORKED.md).

## The 6502 registers you will trace

| Register | Role |
|---|---|
| `A` | Accumulator for loads, stores, math, comparisons, and `ECHO` |
| `X`, `Y` | Index registers for counters and table offsets |
| `PC` | Address of the next instruction |
| `SP` | Current offset inside the `$0100–$01FF` hardware stack |
| `P` | Processor status flags (`N`, `V`, `B`, `D`, `I`, `Z`, `C`) |

## Memory-mapped I/O

Keyboard and display registers live at `$D010–$D013`. Programs talk to those
addresses rather than caring what physical circuitry sits behind them. Our host
RAM harness models keyboard reads plus Monitor `ECHO` (`$FFEF`) and warm entry
(`$FF1F`).

## Reset vectors vs. warm entry

The NMOS 6502 hardware vectors sit at the top of memory:

- `NMI`: `$FFFA/$FFFB`
- `RESET`: `$FFFC/$FFFD`
- `IRQ/BRK`: `$FFFE/$FFFF`

`JMP $FF1F` transfers to Monitor warm entry; it is not a CPU reset. This
corrects an earlier note in the Field Library source pool; see the
[erratum](../../field-library/SOURCES.md#reset-vector-correction-october-27-2026)
and MOS Technology's [6500 Programming Manual, section 9.12, p. 146](https://www.bitsavers.org/components/mosTechnology/6500-50A_MCS6500pgmManJan76.pdf).

## Practice

Sketch the path from a keypress to a stored buffer byte to a displayed letter,
and mark which steps `S02`'s harness models on the host.

[Textbook home](../README.md) · [Previous chapter](00-how-to-use-this-book.md) · [Next chapter](02-numbers-and-characters.md)
