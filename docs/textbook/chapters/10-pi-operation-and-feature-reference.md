# 10. Understand Pi deployment

The textbook labs run inside any local checkout. The Raspberry Pi 5 box is a
pinned deployment with a dedicated 1 TB SSD, local Ollama store, resource
watchdogs, and `systemd` user-service workers.

## Pinned releases vs. repo head

The [Sep 10 closeout](../../neural1/operations/pi-closeout-2026-09-10.md) logs
the exact installed Pi release (`4f06e6d`). Pushing code to GitHub never
updates the Pi automatically. Launch the Pi console with `neural1` and check
`HELP`, `STATUS`, `MODELS`, and `LESSONS` first; `MODEL <id>` verifies the live
Ollama digest before saving your account preference.

## Fail-closed storage checks

If an external SSD fails to mount, writing to `/mnt/neural1-ssd` silently fills
the boot microSD card instead. `neural1/deployment.py` (`F25`) prevents that by
checking filesystem UUID, mount target, role marker, free space, and resolved
write paths through `findmnt` before doing any work.

`F17` and `F24` exercise disk-image inspection and migration copy/verify plans
safely on tiny temp fixtures.

## Workers and resource watchdogs

Pi runs execute in transient `systemd-run --user` services guarded by `flock`
locks and `/proc/<pid>/stat` process-start checks. A 2-second watchdog monitors
temperature (75°C limit), free RAM, SSD mount health, and `vcgencmd
get_throttled` flags, stopping the worker cleanly if any check trips. `F16` and
`L06` inspect the saved Sep 10 logs offline.

## Operator-only tools

`neural1-storage` handles SSD baselining, role markers, and verified migrations
(keeping temporary-source cleanup as a separate final step).
`tools/neural1_install_pi.py` manages pinned releases under
`/opt/neural1/releases/` and config backups in `/var/backups/neural1/`. See the
[terminal guide](../../neural1/operations/terminal-application.md),
[SSD commissioning](../../neural1/operations/ssd-commissioning.md),
[troubleshooting](../../troubleshooting.md), and [coverage.md](../coverage.md).

## Practice

Explain the difference between a plain directory, a mounted volume, its
filesystem UUID, an Ollama blob store, and a verified registry entry, and show
how `STATUS`/`SHOW`/`TRANSCRIPT` let you spot an interrupted run safely.

[Textbook home](../README.md) · [Previous chapter](09-campaigns-evidence-and-recovery.md) · [Next chapter](11-preservation-and-teaching.md)
