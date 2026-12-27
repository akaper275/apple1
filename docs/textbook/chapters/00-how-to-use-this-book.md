# 0. Predict, run, and explain

This book pairs the 42 Field Library packets with 110 runnable host examples.
No assembly background is needed; everything runs on an ordinary computer with
Python 3.12+.

## First session

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -e '.[dev,textbook]'
python -m tools.textbook list
python -m tools.textbook run S03
python -m tools.textbook run C01
```

The `textbook` extra installs Pillow for rendering capture PNGs. Running the
labs themselves only needs `py65` and an editable checkout install.

## The four-step loop

1. **Predict:** Write down the output or memory state you expect before running.
2. **Run:** Execute the lab command and inspect the actual stdout.
3. **Explain:** Connect each changed byte, flag, or check to its cause.
4. **Vary:** Change one input or instruction, predict again, and compare.

## Evidence labels used in the labs

| Label | What actually ran |
|---|---|
| `HOST_EXERCISE` | Pure host calculation or classification |
| `VIRTUAL_EXECUTION` | NMOS 6502 execution in the `py65` virtual world or RAM harness |
| `HOST_AND_VIRTUAL` | Host Python analogue compared beside virtual 6502 execution |
| `SYNTHETIC_SOFTWARE` | Project runtime logic using fixed test fixtures |
| `MOCK_TRANSPORT` | Real Ollama HTTP adapter with an injected mock response |
| `DIRECT_CPU_MODEL` | Direct `py65` stepping with explicit memory and CPU vectors |
| `RETAINED_NATIVE_REEVALUATION` | Re-checking saved output from a real workstation or Pi model run |
| `RETAINED_RECORD` | Reading a saved public evidence file |

Capture PNGs are crisp renders of actual lab stdout paired with raw text and
SHA-256 hashes in `captures/manifest.json`. See [course-guide.md](../course-guide.md)
for a 12-session plan and [native/README.md](../native/README.md) for real
local-model captures.

## Keep a short lab notebook

Note your prediction, exact command, actual output, and any discrepancy. Keep
failed attempts alongside working ones; they usually teach more than the clean
final run.

## Ready for Chapter 1?

You are ready when you can explain why decimal `42` is `$2A`, run `C01`, and
point to the exact instruction bytes that write it. Full lab map:
[coverage.md](../coverage.md).

[Textbook home](../README.md) · [Next chapter](01-the-machine.md)
