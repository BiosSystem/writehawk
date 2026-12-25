---
layout: article
order: 13
section: For scripts and several computers
title: All commands
description: Look up every command and option, with its default.
who: Everyone. Commands marked with a star need administrator rights or root.
updated: 2026-12-25
---
Type `writehawk <command>`. If that is not found, `python -m writehawk <command>` does the same. `writehawk <command> --help` prints this information too.

## Look

| Command | What it does | Options |
|---|---|---|
| `scan` | Checks the known problems. With administrator rights also lists other rewrite loops | `--seconds` how long to watch (20) |
| `top` | Programs ranked by how much they write | `--seconds` (5), `--limit` rows (15) |
| `trace` * | Files ranked by bytes written, with the rewrite ratio | `--seconds` (15), `--limit` rows (20), `--min-kb` hides smaller files (64) |
| `context` | Graphics cards, drivers, volumes, whether the computer is in use | None |
| `report` | The check as JSON | `--seconds` (20), `--out` file |
| `selftest` | Tests each part of writehawk on this computer | None |
| `probe` | Measures what a rewrite loop costs on a drive | `--dir` folder to test in (the temp folder) |

## Change

| Command | What it does | Options |
|---|---|---|
| `fix <rule>` | Shows what a workaround would change | `--apply` * makes the change, `--now` also restarts or stops the service (Windows only) |
| `rollback [entry]` | Shows how a change is undone; the newest one if you name none | `--apply` * undoes it, `--force` also overwrites values changed since |
| `status` | Lists changes made with writehawk | None |
| `watch install` * | Sets up the scheduled report | `--hours` 1 to 23 (6), `--out` file |
| `watch remove` * | Removes it | None |
| `watch status` | Says whether it is set up | None |

`fix`, `rollback`, `status` and `report` also accept `--ledger-dir`, the folder that holds the records of changes. Leave it alone unless you moved them.

`writehawk --version` prints the version.

## Rule names

- `nvidia-nvtopps-log-rewrite`
- `amd-eeu-dump-files`
- `linux-docker-json-log-limit`
- `linux-journald-flash-cap`
- `linux-ssd-swappiness`
- `linux-btrfs-sqlite-nocow`

## Examples

```text
writehawk scan --seconds 60
writehawk top --seconds 10 --limit 5
writehawk trace --seconds 30 --min-kb 1024
writehawk fix nvidia-nvtopps-log-rewrite
writehawk rollback --apply
writehawk report --out report.json
```

## Questions

**Where do the progress lines go?** To standard error, and only in a terminal. The output of `scan` and `report` stays clean when a script reads it.

**What are the exit codes?** They are listed in [Reports and scripts](reports-and-scripts.md#exit-codes).

## Related

- [Who can do what](who-can-do-what.md)
- [Reports and scripts](reports-and-scripts.md)
- [Run the full check](full-check.md)
