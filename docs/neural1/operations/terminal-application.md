# Pi 5 terminal console & operator guide

Launch on the Pi 5 with `neural1` (or `neural1 console`) from any directory.
On a development laptop without `/etc/neural1/config.json`, start with the
[five-minute walkthrough](../getting-started.md) instead.

*Version note:* The currently installed Pi runs commit `4f06e6d` (documented in
the [Sep 10 closeout](pi-closeout-2026-09-10.md#normal-use)). Newer source
additions (such as contextual `HELP <cmd>`, shorter `SOURCE S01`, and the
`list-challenges` / `run-challenge` CLI commands) take effect on the Pi only
after a deliberate redeploy.

## Interactive commands

| Category | Commands |
|---|---|
| **Select experiment & model** | `1`–`5` (selects `4K MIND`, `1976 MULTIVERSE`, `SELFHOST/1`, `256-BYTE UNIVERSE`, `RAM REPUBLIC`), `MODELS`, `MODEL <model-id>` (verifies live Ollama digest and saves per-user choice to `meta/preferences-UID.json`) |
| **Run & inspect** | `START`, `STATUS`, `RUNS`, `SHOW <run-id>`, `TRANSCRIPT <run-id> [page]` (page `0` starts at record 0; omit page for latest 12 per cell) |
| **Lifecycle** | `STOP <run-id>` (cancels verified matching worker), `RESUME <run-id>` (reuses recorded effective registry and preserves committed turns) |
| **Evidence & bundles** | `META`, `META CLAIM <id>`, `META HISTORY <id>`, `META QUEUE`, `EXPORT <run-id>` (includes snapshots + SQLite backup), `OPEN <bundle-path>` |
| **SELFHOST archive** | `SELFHOST`, `SELFHOST INGEST <run-id>`, `SELFHOST REBUILD <artifact-id>`, `SELFHOST QUALIFY <evidence-path>`, `SELFHOST EXPORT <artifact-id>`, `SELFHOST OPEN <bundle-path>` |
| **Field Library** | `LESSONS`, `SOURCE <lesson>`, `ASK / HINT / EXPLAIN / CHECK <lesson> <question>`, `TRACE <lesson> "<asm with \n lines>"` |
| **Console** | `HELP [command]`, `QUIT` (active worker keeps running in its user service) |

Display flags: `--retro` wraps prose at 40 columns while keeping IDs/hashes/paths
whole; `--json` outputs raw JSON interactively; `--command <cmd>` runs one
command as JSON for scripts; `--debug` keeps full tracebacks.

## Deployment layout & safety guards

[`tools/neural1_install_pi.py`](../../../tools/neural1_install_pi.py) installs
a pinned full checkout under `/opt/neural1/releases/<sha>`, a native venv,
`/etc/neural1/config.json`, and wrappers under `/usr/local/bin/`. It refuses
non-Pi hosts, unmounted/wrong-UUID storage, uncommitted source, or missing
local model stores, and never downloads models or formats disks.

Data layout on `/mnt/neural1-ssd`:

- `models/canonical/ollama` and `models/deployment-registry.json`
- `runs/console/campaigns/<id>` and `runs/console/artifacts`
- `meta/console.sqlite` and `meta/preferences-<uid>.json`
- `research/selfhost`, `logs/`, `exports/`

Runtime protections:

- **Fail-closed storage:** `neural1/deployment.py` checks filesystem UUID, mount
  target, role marker, free space, and resolved write paths via `findmnt` before
  every workload. Missing storage refuses work instead of writing to microSD.
- **Process & resource watchdog:** Workers run as transient `systemd-run --user`
  services with `flock` locks and `/proc/<pid>/stat` process-start identity
  checks. A 2-second watchdog monitors temperature (default 75°C cap), free RAM
  (>= 256 MiB), SSD identity/space, and `vcgencmd get_throttled` flags,
  interrupting the worker cleanly on violation.
- **Measured on target (Sep 10 closeout):** Live cancellation completed in
  1.280 s, same-ID resume preserved committed turns without duplication, and
  config/launcher rollback (`4f06 -> cef -> 4f06` from `/var/backups/neural1/`)
  passed with zero storage loss ([closeout](pi-closeout-2026-09-10.md)).
