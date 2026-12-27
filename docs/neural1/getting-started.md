# Five minutes with NEURAL1

Requires **Python 3.12+** and this checkout. No GPU, model download, Pi, or
physical Apple-1 needed.

[Home](../../README.md) · [Wiki](../../wiki/Home.md) · [6502 challenges](challenges.md) · [Pi terminal guide](operations/terminal-application.md)

## 1. Install in editable mode

```bash
git clone https://github.com/akaper275/apple1.git
cd apple1
python3 -m venv .venv
source .venv/bin/activate   # Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -e .
```

Use an editable checkout install so `neural1` can reach the lesson files and
emulator helpers.

## 2. Run the deterministic demo

```bash
python -m neural1.demos --out out/my-first-demo
```

Open `out/my-first-demo/summary.json`:

| Field | What to look for |
|---|---|
| `4k_mind.transcript` | First agent deposits and runs a program; second reads `0300: 2A` (`42` in hex). |
| `field_library.deterministic_evidence` | Virtual 6502 echoes `HI` in 30 instructions and returns to Monitor. |
| `serial_opened` | `false` (entirely off-device). |

Pick a new `--out` directory if you want to keep separate runs.

## 3. Inspect the 6-tier 6502 challenges

```bash
neural1 list-challenges
```

Lists `L1-echo-string` through `L6-ram-relay`. See [challenges.md](challenges.md)
to run any tier with a deterministic script or a local Ollama model.

## 4. Try real BASIC and a textbook lab

```bash
python -m tools.apple1_basic software/basic/HELLO.session
python -m tools.textbook run C01
```

Or read [S01: What is an Apple-1?](../field-library/S01-what-is-an-apple-1/README.md)
with no code at all.

## On the Raspberry Pi 5 box

From a normal Pi login, run `neural1` (it loads `/etc/neural1/config.json` and
its UUID-guarded SSD automatically). Useful commands:

```text
HELP
STATUS
LESSONS
SOURCE S01
1
START
RUNS
SHOW <run-id>
TRANSCRIPT <run-id>
```

`STOP <run-id>` cancels cleanly; `QUIT` exits the console while an active
worker keeps running in its user service. Pass `--retro` for 40-column prose,
`--json` for raw JSON, or `--debug` for full tracebacks.
