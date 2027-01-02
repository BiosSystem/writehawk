<div align="center">

# writehawk

**Finds programs that keep rewriting the same file and wear out your SSD, and tells you what to do.**

Made by [BiosSystem](https://github.com/BiosSystem)

[Project page](https://snipli.fyi/repo-writehawk-page) ·
[Download 0.2.9](https://github.com/BiosSystem/writehawk/releases/tag/v0.2.9) ·
[Help](https://snipli.fyi/repo-writehawk-help) ·
[Changelog](CHANGELOG.md) ·
[History](HISTORY.md) ·
[How it works](docs/ARCHITECTURE.md) ·
[Security](SECURITY.md)

</div>

Some programs save the same small file over and over, all day, even while the
computer is idle. An SSD can only take so much writing before it wears out, and
Task Manager does not show the difference between normal writing and a loop.
writehawk checks for known cases (NVIDIA and AMD graphics driver bugs, and on
Linux and NAS systems a few settings that cause extra writing), lists any other
file that keeps being rewritten, and says what to do in plain words.

- Windows 10 and 11. Linux and NAS systems as a preview.
- Python 3.11 or newer. Nothing else to install.
- Changes nothing unless you ask, and every change can be undone.
- Makes no internet connections and does not read what is inside your files.

The [project page](https://snipli.fyi/repo-writehawk-page) has a step by step
guide for people who have never used a command line.

## Check a Windows PC

1. Install Python 3.11 or newer, for example the
   [Python 3.14 installer for Windows](https://www.python.org/ftp/python/3.14.11/python-3.14.11-amd64.exe).
   On its first screen, tick **Add python.exe to PATH**. (The big button on
   python.org now offers the Python install manager instead.)
2. Open PowerShell and install writehawk:

   ```powershell
   python -m pip install https://github.com/BiosSystem/writehawk/releases/download/v0.2.9/writehawk-0.2.9-py3-none-any.whl
   ```

3. Run the check. It watches for about 20 seconds and changes nothing:

   ```powershell
   python -m writehawk scan
   ```

Run the same command in a PowerShell opened as administrator for the full
check: writehawk then also watches every file write and lists any file that
keeps being rewritten, with the program that does it.

On Linux or a NAS, writehawk runs straight from the downloaded file, with
nothing to install. This also works where `pip` is missing, as on UGREEN UGOS.
The last line is the full check as root:

```sh
curl -LO https://github.com/BiosSystem/writehawk/releases/download/v0.2.9/writehawk-0.2.9-py3-none-any.whl
PYTHONPATH=$PWD/writehawk-0.2.9-py3-none-any.whl python3 -m writehawk scan
sudo env PYTHONPATH=$PWD/writehawk-0.2.9-py3-none-any.whl python3 -m writehawk scan
```

## Example

Output of writehawk 0.2.9 for a PC with the affected NVIDIA driver (the
graphics card is an example, source links are left out):

```text
> python -m writehawk scan
Looking at the graphics cards ... 1 found
Watching for disk writes  ████████████████████████  done
Checking 2 known problems ... done

nvidia-nvtopps-log-rewrite: EXPOSED
  NVIDIA display container rewrites its log file without pause
  NVIDIA GeForce RTX 4080: driver 621.24 (affected from 621.14, fixed in 621.40)
  note: NVIDIA's release notes list the fix in 621.40, a regular driver for Windows 10 and 11. The hotfix 621.35 came first, but users reported that the writes went on after it.
  workaround: available, not documented by the vendor. Stops the container from loading the plugin that writes the log. NVIDIA does not document this value. It was seen to stop the writes on one affected machine.
  why the fix may not have reached this machine:
    - 621.40 came out on 2026-11-24. A machine that has not installed a regular driver since then, or that stopped at the hotfix 621.35, does not have the fix.

amd-eeu-dump-files: NOT APPLICABLE
  AMD External Events Utility writes dump files while idle
  no amd display adapter in this machine

unknown rewrite loops: not checked, the file trace needs an elevated terminal

Summary: your graphics driver has 1 known problem. Update it to the version named above.
```

## What the result means

| Result | Meaning |
|---|---|
| `NOT APPLICABLE` | The hardware or software this problem needs is not on this machine |
| `NOT AFFECTED` | The installed version never had this problem |
| `FIXED` | The vendor's fix or the recommended setting is in place |
| `MITIGATED` | The problem version is installed, but a workaround stops the writing |
| `VERSION UNKNOWN` | The graphics driver's version could not be read, so the fix cannot be told; updating the driver is the safe choice |
| `EXPOSED` | The problem version is installed (on Linux: the recommended setting is missing); it was not seen writing during the check |
| `ACTIVE` | The problem was seen writing to the drive during the check |

## Known problems

| Rule | Where | Fix |
|---|---|---|
| `nvidia-nvtopps-log-rewrite` | Windows, NVIDIA drivers 621.14 to 621.35 | Driver 621.40, or `writehawk fix` |
| `amd-eeu-dump-files` | Windows, AMD External Events Utility | Adrenalin 26.11.2 (26.12.1 for RX 400, RX 500, Vega and Radeon VII), or `writehawk fix` |
| `linux-docker-json-log-limit` | Docker without a log size limit | `max-size 10m`, `max-file 3` in `/etc/docker/daemon.json` |
| `linux-journald-flash-cap` | systemd journal without a size limit | `SystemMaxUse=64M`, `RuntimeMaxUse=32M` in a journald drop-in |
| `linux-ssd-swappiness` | `vm.swappiness` above 10 | `vm.swappiness = 10` in `/etc/sysctl.d` |
| `linux-btrfs-sqlite-nocow` | Databases on Btrfs without `nodatacow` | By hand, with the application stopped; `writehawk fix` prints the steps |

## Workarounds and undo

```sh
writehawk fix nvidia-nvtopps-log-rewrite           # shows the change, does nothing
writehawk fix nvidia-nvtopps-log-rewrite --apply   # makes it (administrator or root)
writehawk rollback --apply                         # undoes the newest change
writehawk status                                   # changes made and whether they still hold
```

Before any change, writehawk writes the old value to a record in
`%ProgramData%\writehawk\ledger` (Windows) or `/var/lib/writehawk/ledger`
(Linux). `rollback` restores from that record and stops if something else has
changed the value since. A change takes effect when the affected service next
starts. On Windows `--now` stops or restarts it at once; on Linux `fix` prints
the command that does.

## All commands

```text
writehawk scan                  check the known problems; read only
writehawk top                   programs ranked by write rate
writehawk trace                 files ranked by bytes written and rewrite ratio (administrator or root)
writehawk context               graphics cards, drivers, volumes and drive types
writehawk fix <rule>            show a workaround; --apply makes it
writehawk rollback              show how the newest change is undone; --apply undoes it
writehawk status                changes made and whether they still hold
writehawk report --out r.json   everything above as JSON, without device ids or serial numbers
writehawk watch install         a scheduled report every 6 hours; never applies a fix
writehawk selftest              check each part of writehawk on this machine
writehawk probe --dir <folder>  what a rewrite loop costs on your own drive
```

Every command also works as `python -m writehawk <command>`.

## Remove

Undo changes with `writehawk rollback --apply` until `writehawk status` lists
nothing in place, run `writehawk watch remove` if you set up the scheduled
report, then `python -m pip uninstall writehawk`. Delete
`%ProgramData%\writehawk` (Windows) or `/var/lib/writehawk` (Linux) last.

## Security update

0.2.9 closes two local security holes that are in 0.1.0 to 0.2.8. Everyone should
update. Both need an account on the same computer; neither works over the network.
writehawk makes no network connection, so an older version does not tell you about
this. Install 0.2.9 the same way you installed the old one.

## What has been tested

| Area | Tested | Not tested yet |
|---|---|---|
| Windows | A Windows 11 PC. The full test suite as administrator in Windows Sandbox (a throwaway Windows 11). Windows Server 2022 and 2025 with Python 3.15: 0.2.7 passed 100 self-tests in a row on each. Server 2022 shares its core with Windows 10 | A Windows 10 PC |
| Linux and NAS | A UGREEN NAS with UGOS Pro as a standard user: every rule read the NAS as it is set up. The test suite in Linux containers. As root on an Ubuntu machine: 0.2.8 applied and undid the Docker (with Docker running), journald and swap fixes; 0.2.7 ran with a Btrfs volume and a scheduled report started by cron | The full check as root on a NAS; DSM, TrueNAS, Unraid |
| NVIDIA and AMD problems | A replay of each problem's write pattern at the real file locations. A PC with the affected NVIDIA driver and its workaround off for three minutes: the loop did not start, writehawk read EXPOSED | Catching either loop while it runs |
| Making and undoing a change | Byte for byte on a test registry key and a test service in Windows Sandbox, and the NVIDIA workaround on NVIDIA's own service on a PC with the affected driver | AMD's own service |

On Windows 10, Linux or a NAS? Run `writehawk selftest` and
[share what it prints](https://github.com/BiosSystem/writehawk/issues/new?template=test-report.yml).

## More from Bios System

[Bios System](https://snipli.fyi/repo-writehawk-site) also makes Hallpazz (production access that ends by itself),
Mergepazz (pull request reviews on your own servers, coming soon), Workspace Manager
(desks, rooms and parking on one floor plan) and Sniplink (short links and QR codes).

## License

MIT. See [LICENSE](LICENSE). Not affiliated with NVIDIA, AMD or Microsoft.
