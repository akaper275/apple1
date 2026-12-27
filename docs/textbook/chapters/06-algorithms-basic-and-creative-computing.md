# 6. Express the same idea at different levels

Assembly puts every register and byte in your hands; an interpreter like
Apple-1 Integer BASIC trades that control for faster program authoring. The
`B01–B05` companions show Python analogues, while Chapter 13 and `U01–U06` run
the actual preserved Integer BASIC ROM on `py65` ([BASIC reference](../reference/basic.md)).

## Compare the exact task

Storing the constant `42` (`B01`) is a different task from multiplying two
inputs. When comparing assembly against BASIC, track code size, interpreter RAM
overhead, author time, and numeric limits (16-bit signed integers in Apple-1
BASIC vs. arbitrary-precision integers in Python). `B02` breaks a program into
input, state, computation, and output so you can port the same structure across
languages cleanly.

## Trace algorithms by hand

- **`B03`:** Turn an informal sum into an exact step-by-step accumulator trace.
- **`B04`:** Bubble sort swaps out-of-order neighbors and stops only after a
  full clean pass (remember that final pass still does comparisons).

Test any sort on empty, 1-element, sorted, reverse-sorted, and duplicate inputs
before optimizing.

## Creative programs are still state + rules

- **`R01`:** Fixed 40-column banner with printable ASCII validation.
- **`R02`:** Animation modeled as position and direction state updates.
- **`R03`:** Rule-generated triangle comparing code size against stored art.
- **`R04`:** Room/exit/inventory state machine with defined invalid-move handling.
- **`R05`:** Rhythm bits mapped to beat/rest slots.

Each of these makes a clean future 6502 project once you pin down memory layout,
input handling, and exit conditions.

## Practice

Design a two-room text adventure, sketch its transition graph (including one
blocked exit), trace three moves, and write an assembly memory/exit spec
starting from `A06` and `R04`.

[Textbook home](../README.md) · [Previous chapter](05-input-output-and-debugging.md) · [Next chapter](07-local-models.md)
