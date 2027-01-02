# Architecture

How writehawk works inside, for people who want to know what they run or read its
source. The source is in the `.tar.gz` of every
[release](https://github.com/BiosSystem/writehawk/releases/latest).

## In short

writehawk is a command line program in Python 3.11 or newer. It uses only Python's
standard library, loads no driver, opens no network connection, and nothing of it
keeps running after a command ends. `watch install` adds an entry to the system's
own scheduler.

```text
measure  ->  context  ->  rules  ->  act
what is      what kind     is it a     change or undo,
written      of machine    known case  only when asked
```

Each part uses only the parts to its left. Only `act` changes the system.

## The parts

| Part | Folder | What it does |
|---|---|---|
| Measure | `measure/` | Counts writes per program and per drive. With administrator rights or root it also follows writes file by file |
| Context | `context/` | Graphics cards and driver versions, drive types, screens in use, programs that must not be touched |
| Rules | `rules/` | The list of known problems, `catalog.json`, and the decision for each of them |
| Act | `act/` | Applies a workaround, undoes it, keeps the record, sets up the scheduled report |
| Commands | `cli.py`, `report.py`, `selftest.py` | Reads the command, prints the result or writes it as JSON |

## Where the numbers come from

| | Windows | Linux and NAS |
|---|---|---|
| Writes per program | The system's I/O counters | `/proc/<pid>/io` |
| Writes per drive | The drive's performance counters | `/proc/diskstats` |
| Writes per file | A live event session of Windows itself (ETW), as administrator | `/proc/<pid>/fd` and `/proc/<pid>/fdinfo`, as root |

None of them gives file contents.

## How a loop is recognised

writehawk divides the bytes written to a file by the number of different bytes they
covered. A log that grows has a ratio near 1. A file whose same 4 KB is written 500
times has a ratio of 500. A file that no rule knows is listed when at least 8 MB
were written to it with a ratio of 20 or more.

Rewriting wears a drive only when the writes reach it. Windows and Linux hold many
of them back in memory, so `writehawk probe` can measure the cost on your own drive.

## How a known problem is judged

1. Is the hardware or program there? If not: `NOT APPLICABLE`.
2. Is the version one that has the problem, or is the recommended setting missing?
3. Is the workaround in place?
4. Was the file written during the check? For a driver problem this outweighs the
   version number: a fixed version that still writes reads `ACTIVE`.

What each result means is in
[Understand the result](https://biossystem.github.io/writehawk/help/read-the-result.html).

A rule is data. It can name a registry value, the start type of a service or one of
three Linux settings. It cannot run a command.

## Changing and undoing

1. Without `--apply`, `fix` prints what it would do and stops.
2. The old value is written to a record first, then the change is made.
3. `rollback` puts the old value back, and leaves alone what something else has
   changed since.

Records are in `%ProgramData%\writehawk\ledger` on Windows and
`/var/lib/writehawk/ledger` on Linux. Only administrators can change that folder.

## Limits

- Without administrator rights or root, writehawk cannot follow single writes and
  cannot find loops that no rule knows.
- On Linux, files are looked at many times a second and not as events. A file that
  is opened and closed between two looks can be missed.
- On Btrfs, writehawk reads the setting of the whole volume, not the mark on a single
  folder.

What writehawk reads, changes and trusts is in the
[security policy](https://github.com/BiosSystem/writehawk/blob/master/SECURITY.md).
