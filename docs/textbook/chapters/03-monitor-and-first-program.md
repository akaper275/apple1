# 3. Use the Monitor and run your first program

"Monitor" here means Wozniak's 256-byte resident ROM program (not the CRT
screen). It does three things: examine memory, deposit bytes, and jump to an
address to run code.

## Your first program

Store `42` (`$2A`) at `$0400`, then return to the Monitor:

```asm
LDA #$2A
STA $0400
JMP $FF1F
```

In WozMon commands:

```text
0300: A9 2A 8D 00 04 4C 1F FF
0300.0307
0300R
0400
```

Line 1 deposits the 8 bytes at `$0300`. Line 2 inspects `$0300–$0307`. Line 3
executes from `$0300`. Line 4 reads back `$0400` (`2A`). Run
[M01](../../field-library/M01-meet-the-monitor/WORKED.md) and compare your
prediction with each reply.

## Why the load origin matters

The origin sets the address of every byte and label in the program, while
absolute operands (like `STA $0400`) point to fixed addresses. A raw `.hex`
byte dump never carries its own origin, so always check the program's load
address first.

Run [M02](../../field-library/M02-addresses-and-byte-entry/WORKED.md) and trace
each opcode/operand pair (including why `00 04` means `$0400`).

## Exiting cleanly

End Monitor-launched routines with `JMP $FF1F` (Monitor warm entry), not `RTS`.
WozMon's `R` command dispatches with an indirect `JMP`, so there is no return
address on the stack for `RTS` to pop. See
[M05](../../field-library/M05-why-jmp-ff1f-matters/WORKED.md) for how `JSR
$FFEF` (`ECHO`) uses `RTS` while the top-level program exits via `JMP $FF1F`.

Note that the NEURAL1 virtual world treats `BRK` (`$00`) as a clean stop
sentinel rather than running a full IRQ handler; check `stop_reason` to see
which exit occurred.

## Debugging mismatches

Write your expected value before running. If `$0400` holds `43` instead of `42`,
check the immediate operand, the store address, and your own prediction one at
a time. [M04](../../field-library/M04-debugging-as-observation/WORKED.md) walks
through an intentional bug.

## Practice

Modify a copy to store `$5A` at `$0402`. Predict the changed bytes before
testing it with [A02](../../field-library/A02-variables-in-memory/WORKED.md).

[Textbook home](../README.md) · [Previous chapter](02-numbers-and-characters.md) · [Next chapter](04-assembly-and-control-flow.md)
