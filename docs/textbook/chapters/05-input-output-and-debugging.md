# 5. Connect input, memory, and screen output

The 26-byte line-input program (`software/ram-only/line-input-0300.hex`) is
small enough to trace instruction by instruction: it polls keyboard status,
stores high-bit characters into `$0400,Y`, echoes them via `$FFEF`, and exits
to `$FF1F` on Return.

## The loop

1. Clear `Y` (buffer index).
2. Poll keyboard status (`$D011`) until bit 7 is set.
3. Read the character from `$D010`.
4. Store it at `$0400,Y`.
5. Call Monitor `ECHO` (`$FFEF`).
6. Compare against high-bit Return (`$8D`): exit to `$FF1F` if equal, otherwise
   increment `Y` and loop while `BPL`.

See [A05's activity](../../field-library/A05-keyboard-to-screen/ACTIVITY.md)
and [program annotations](../../field-library/program-annotations/README.md).

## Tracing `HI` + Return

Run `M03` with `HI\r`: both `screen_text` and `buffer_text` record `"HI\r"`,
`returned_to_monitor` is `True`, and the harness executes **30 instructions**.
The Return byte lands in the buffer because the store happens before the exit
comparison. An empty line (`\r` alone) is still a real 1-byte input (`A05`).

## Exact instruction count and the 128-byte boundary

Run [T11](../features/T11.md). Each normal character takes 10 instructions in
the harness (status load, branch, data load, store, `JSR`, stub `RTS`, compare,
branch, `INY`, loop branch); Return takes 8, plus 1 setup and 1 final `JMP`:

```text
instructions = 1 + 10*n + 8 + 1 = 10*(n + 1), for 0 <= n <= 127
```

- **127 chars + Return:** All 128 bytes fit (`1,280` instructions).
- **128 chars + Return:** After the 128th store, `INY` moves `Y` to `$80`
  (negative), so `BPL` exits *before* reading Return (`1,282` instructions, no
  `$8D` terminator in `$0400–$047F`).

Never assume a buffer has a terminator past its 128-byte limit, and add
sentinel bytes (as in `T02`) whenever you write new buffer code.

## Screen log vs. terminal emulator

The harness records emitted bytes as plain text in `screen_text` (no cursor
motion or screen editing) and reads `$0400–$047F` into `buffer_text`. Keep the
separate echo-twice variant (`line-input-echo-0300.hex`) distinct rather than
altering it in place.

## Writing a clean bug report

Include input bytes, hex/source file, load address, expected vs. actual output,
stop reason, instruction count, and a failing boundary case. A clean exit to
`$FF1F` never guarantees the right bytes landed at the right addresses.

## Practice

Predict `"A\r"`, run a scratch tweak of `M03`, and explain why the instruction
count changed by 10. For two more output patterns, try `R01` (40-column banner)
and `R02` (state-transition animation).

[Textbook home](../README.md) · [Previous chapter](04-assembly-and-control-flow.md) · [Next chapter](06-algorithms-basic-and-creative-computing.md)
