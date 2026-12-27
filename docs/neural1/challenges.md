# Progressive 6502 / WozMon Challenges

[`neural1/challenges.py`](../../neural1/challenges.py) defines a six-tier 6502
benchmark ladder for local language models running against the virtual Apple-1.
Unlike the early few-shot formatting controls in `neural1/family_runner.py`,
**none of these prompts include opcode templates or solution bytes.**

Models emit Woz Monitor commands (`XXXX: BB BB ...`, `XXXX.YYYY`, `XXXXR`),
get private WozMon output plus **public sanity-case** failure traces between
turns, and are graded independently against held-out **hidden test vectors**.

## The six tiers

| ID | Tier | Family | Task | Held-out verification |
|---|---|---|---|---|
| `L1-echo-string` | 1 | `4k-mind` | Print `"HI!"` via `$FFEF` and jump to `$FF1F` (`<= 64` instructions). | No opcode hint in prompt; checks screen output and warm return. |
| `L2-ram-sum` | 2 | `4k-mind` | Sum `N` unsigned bytes at `$0300` (`N` at `$02F0`) into 16-bit LE at `$02F2/$02F3`. | 1 public + 3 hidden cases (`N=0`, multi-carry `0x0200`, 5-byte sum). |
| `L3-find-max` | 3 | `4k-mind` | Store unsigned max (`$02F1`) and first 0-based index (`$02F2`) over `$0300`. | Hidden `>= $80` arrays catch signed `BMI`/`BPL` bugs. |
| `L4-repair-broken-counter` | 4 | `4k-mind` | Examine preloaded buggy code at `$0200–$0216` and patch it in place to copy `N` bytes `$0300 -> $0380` adding `1 mod 256`. | Unpatched routine fails; requires reading RAM and patching live bytes. |
| `L5-hex-byte-printer` | 5 | `256-byte-universe` | Print byte at `$02F0` as two uppercase ASCII hex digits via `$FFEF`, strictly inside `$0200–$02FF`. | `candidate_limit=256`; 1 public + 5 hidden (`0x00`, `0x09`, `0x0A`, `0xA5`, `0xFF`). |
| `L6-ram-relay` | 6 | `ram-republic` | Isolated `AGENT-A` installs XOR-`$20` encoder at `$0200` + marker `$A5` at `$0301`; `AGENT-B` inspects RAM and installs decoder at `$0280`. | Strict private-history isolation; 1 public + 3 hidden ASCII characters. |

## Running from the CLI

List the catalog:

```bash
neural1 list-challenges
```

Run with a deterministic JSON script (no model needed):

```bash
neural1 run-challenge L1-echo-string --fake-script path/to/responses.json --output out/l1.json
```

Run with a local model registry:

```bash
neural1 run-challenge L2-ram-sum \
  --registry /path/to/deployment-registry.json \
  --model phi4-mini-38b \
  --max-turns 6 \
  --seed 1 \
  --output out/l2-phi4.json
```

The command exits `0` only when every public and hidden case passes, and always
records `"serial_opened": false` and `"target": "VIRTUAL"`.

## Feedback and isolation

- After each round, the runner evaluates **public cases only** on a snapshot
  copy of RAM and returns compact register, memory-diff, and 8-step trace
  summaries on failure.
- Hidden test names and inputs never appear in prompts or feedback.
- In `L6-ram-relay`, each agent sees only its own WozMon history; shared RAM is
  the sole link between them.

## Reference test suite

[`tests/test_neural1_challenges.py`](../../tests/test_neural1_challenges.py)
assembles real NMOS 6502 reference solutions inside tests to verify all six
tiers pass, alongside negative controls for hardcoded answers, signed-compare
bugs, unpatched `L4` code, `L5` memory escapes, and `L6` isolation:

```bash
python -m pytest tests/test_neural1_challenges.py -v
```

[NEURAL1 overview](README.md) · [Experiments guide](../../wiki/Experiments-and-Discoveries.md)
