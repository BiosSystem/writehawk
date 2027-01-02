# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Documentation

- [How writehawk works inside](docs/ARCHITECTURE.md).
- The security policy lists the review of 31 December and what 0.2.9 closed.

## [0.2.9] - 2027-01-01

### Security

This version closes two local security holes that are in 0.1.0 to 0.2.8. Everyone
should update. Both need an account on the same computer; neither works over the
network.

- Undo on Windows trusted files that a standard user could have written. Only
  administrators can change writehawk's folder now, and a record that somebody else
  could have written is ignored and named.
- The scheduled report could use a Python that a standard user can change. That is
  refused now, and so is a report folder that a standard user can change. On
  Windows, the scheduled report needs a Python installed for all users.
- Smaller safeguards around links, program paths, printed names and file rights.

### Fixed

- A wrong time, a folder given to `--out`, a missing `--dir` and Ctrl+C end with a
  message, not a Python traceback.
- A name the output cannot show no longer ends a scan that is sent to a file.

## [0.2.8] - 2026-12-25

### Fixed

- Undoing the Docker log limit put the whole old `daemon.json` back, so anything
  added to the file after the fix was lost. Later edits now stay, and only the
  settings writehawk made are taken out.
- A `daemon.json` that is not valid JSON is left alone. The fix used to replace it
  with a file that held only the limit, keeping the old text in a backup.
- `fix` on Linux offered `--now` and then always refused it. writehawk does not
  restart Docker or the journal, because that can stop containers. It now prints
  the command to run instead.
- Docker set to another log driver, such as syslog, no longer reads EXPOSED.

### Documentation

- The table of tests has the runs on a real Ubuntu machine (#34).
- The README says who makes writehawk and links the other Bios System products
  (#29).
- This file lists the work on the project site under the version it came with.

## [0.2.7] - 2026-12-25

### Fixed

- An NVIDIA driver 621.35 no longer reads FIXED. NVIDIA's release notes list the
  fix in 621.40, and users reported that the writes went on after the 621.35
  hotfix. If you stopped at 621.35, install 621.40 or newer.
- The AMD rule names the fixed version per card series, including 26.12.1 for
  RX 400, RX 500, RX Vega and Radeon VII.

### Documentation

- The project site has a [Help section](https://biossystem.github.io/writehawk/help/)
  with articles for users, administrators and scripts, and a search.
- [HISTORY.md](HISTORY.md) says what was done and decided, by date, including the
  work on the project site (#25).
- [SECURITY.md](SECURITY.md) lists the controls on releases and this repository.

## [0.2.6] - 2026-12-24

### Fixed

- `watch install` said the scheduled report was set up when writehawk ran from
  the downloaded file, as on a NAS, but the report never ran. It now schedules
  a copy in `/var/lib/writehawk` that only root can change, and `watch remove`
  deletes the copy. If you set up the report on such a system before, run
  `watch install` once more.
- `watch install` starts writehawk once the way the scheduler will. When that
  fails, it schedules nothing and says what to do.
- A relative `--out` path is stored in full, so the report lands where you
  asked for it.
- On Linux, a rollback that leaves a changed value alone names the file and
  setting instead of a registry-style path.

## [0.2.5] - 2026-12-24

### Added

- The full check (run as administrator or root) names the program behind each
  file that keeps being rewritten: `C:\App\state.db: 12.0 MB, rewritten
  3000x, by app.exe`. The JSON report carries the same name.

### Fixed

- A full check that listed a file being rewritten over and over still ended with
  "nothing needs your attention". The summary line now counts those files too.
- On Linux, a file another program had open before the check started could be
  listed under the name of a file writehawk itself had open.

### Documentation

- The [releases archive](https://biossystem.github.io/writehawk/releases/) lists every
  version with its files (#17).
- Statements on the project page and in the archive that the program did not meet
  were corrected, among them macOS support, which does not exist (#19).

## [0.2.4] - 2026-11-26

Found by the first run on a real NAS (UGREEN, UGOS Pro).

### Fixed

- A Linux setting rule no longer reads ACTIVE when its recommended setting is
  in place. With the system journal already capped, writehawk saw the journal
  being written (it always is), reported ACTIVE and asked for a setting that
  was already applied. It now reads FIXED, still lists the writes, and says
  they are expected.
- `selftest` on Linux called a system program "signed by Microsoft Windows"
  and asked for "an administrator terminal". It now says the program is a
  root-owned system binary and that the trace checks need root (sudo).
- The Linux and NAS steps used `python3 -m venv` and `pip`, which UGOS does not
  have. writehawk now runs straight from the downloaded file, with nothing to
  install.

### Documentation

- The example on the project page replays a check step by step, as the program
  shows it (#14).

## [0.2.3] - 2026-11-26

### Fixed

- `writehawk probe` stops with a message when a test writer has not finished
  after 5 minutes, instead of waiting forever on a stalled volume, and removes
  its scratch folder either way.
- On Linux, reading or changing a service's start type through `systemctl`
  gives up after 5 and 20 seconds and reports an error, instead of waiting
  forever.

### Documentation

- The project page is written for people who have never used a command line
  (#12).

## [0.2.2] - 2026-11-25

### Fixed

- The Btrfs database rule no longer claims a workaround it cannot apply. Its
  old fix wrote a marker file that nothing read, and the rule would then have
  read MITIGATED. Moving a database into a NOCOW folder needs the application
  stopped, so `writehawk fix linux-btrfs-sqlite-nocow` now prints the steps to
  do by hand, `--apply` refuses, and the rule stays EXPOSED.
- On Linux, `fix`, `status` and `rollback` name the file and setting they
  touch (`/etc/docker/daemon.json: log-opts max-size = 10m`) instead of a
  registry-style path. Rolling back the swap setting says that the running
  kernel keeps the current value until the next restart.
- A refused Linux `fix` no longer speaks of display adapters or drivers.
- The project page and README stated Docker `max-size 50m` and journald
  `SystemMaxUse=250M`; the tool writes 10m (with max-file 3) and 64M (with
  RuntimeMaxUse=32M). The NAS demo now shows an elevated scan's real output.

## [0.2.1] - 2026-11-24

### Fixed

- Linux and NAS scans no longer speak of graphics drivers. Each Linux rule says
  whether its recommended setting is in place, names what it looked for when that
  is absent ("no Btrfs volume on this machine"), and the summary tells you to
  apply the setting instead of updating a graphics driver. A scan on Linux also
  shows which storage setup it found. Windows output is unchanged.

## [0.2.0] - 2026-11-22

### Added

- Linux and NAS support, as a preview. `writehawk context` recognizes UGREEN UGOS
  Pro, Synology DSM, TrueNAS SCALE, Unraid and QNAP QTS, and other Linux
  distributions by their `/etc/os-release`.
- Linux `/proc/<pid>/stat` and `/proc/<pid>/io` reader measuring process-level VFS I/O (`rchar`, `wchar`) and physical storage bytes (`read_bytes`, `write_bytes`, `cancelled_write_bytes`).
- Linux `/proc/diskstats` and `/proc/mounts` metrics parser tracking physical sector writes and discard (TRIM) operations.
- Linux `/proc/<pid>/fd` descriptor crawler resolving active file paths via `os.readlink`.
- File tracing on Linux through `/proc/<pid>/io` and `/proc/<pid>/fd`.
- Rules for Linux and NAS settings:
  - `linux-btrfs-sqlite-nocow`: SQLite databases and WAL files on Btrfs volumes
    that are not mounted `nodatacow`.
  - `linux-docker-json-log-limit`: Docker without a container log size limit
    (`max-size`, `max-file`).
  - `linux-journald-flash-cap`: `systemd-journald` without a size limit for its
    persistent journal.
  - `linux-ssd-swappiness`: a high `vm.swappiness` on flash storage, with
    `vm.swappiness = 10` as the fix.
- Linux workarounds and undo:
  - Settings written to `/etc/sysctl.d`, `/etc/docker/daemon.json`,
    `/etc/systemd/journald.conf.d` and `/etc/writehawk`.
  - Service management via `systemctl` (`is-enabled`, `enable`, `disable`, `start`, `stop`).
  - Periodic reporting via `/etc/cron.d/writehawk-report`.
- `writehawk scan` checks only the rules for the system it runs on.
- The protected process list identifies root-owned system binaries on Linux by
  their SHA-256 hash.

## [0.1.0] - 2026-11-22

### Added

- `writehawk top`: processes ranked by write rate over a short interval.
- `writehawk probe [--dir]`: cost of rewrite and append workloads on the local machine.
- Per-process I/O counter sampler with rolling windows.
- Volume and disk write counters.
- Rewrite tracker: bytes written against distinct bytes covered, per file.
- Kernel-File ETW reader, run live: requested writes and cache flushes are
  counted apart, and a reused file key starts a new file.
- `writehawk probe` prints the traced rewrite ratio and flushed bytes when elevated.
- `writehawk trace`: files ranked by bytes written, with rewrite ratio, flushed
  bytes and path. Files opened before the trace started are named through the
  writer's handles.
- `writehawk context`: display adapters with driver versions and whether each
  drives a display, volumes with media type and bus, idle time and fullscreen
  state. No elevation needed.
- Protected process list: a process counts as protected only when its image is
  at a listed path and signed by a listed signer. `writehawk context` reports how
  many running processes are protected and how many could not be identified.
- Rule catalog with two known causes, and `writehawk scan`: per cause, whether
  the hardware is present, whether the installed driver has the fix, whether a
  workaround is in place and whether the writes are happening now. Explains
  why a published fix may not have reached the machine. Lists rewrite loops no
  rule explains when elevated.
- `writehawk fix`, `writehawk rollback` and `writehawk status`: apply a rule's
  workaround and undo it from a ledger that is written before any change.
  Dry run unless `--apply` is given.
- `writehawk report`: scan and context as JSON. `writehawk watch`: a scheduled task
  that writes the report and changes nothing.
- MIT license.
- `writehawk selftest`: checks each part of the tool on the machine it runs
  on and prints pass, fail or skipped with the Windows build, for sharing
  through a test report form.
- The AMD rule reports 26.11.2 as the fixed version. 26.11.1 fixed RX 7000
  and newer only, so an RX 5000 or 6000 card on 26.11.1 was wrongly shown as
  fixed.
- `scan`, `report`, `top` and `trace` show the step they are on and a bar with
  the seconds left while they watch, on standard error and only in a terminal.
  `scan` ends with a one-line summary in plain words.
- Installable package with an `writehawk` command; Python 3.11 to 3.14.
