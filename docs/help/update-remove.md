---
layout: article
order: 7
section: For users
title: Update or remove writehawk
description: Move to the newest version, or take writehawk off the computer without leaving anything behind.
who: Everyone. Undoing a change and removing the scheduled report need administrator rights or root.
updated: 2026-12-24
---
writehawk does not update itself and does not look for updates. [What's new](https://github.com/BiosSystem/writehawk/blob/master/CHANGELOG.md) lists every version.

## Update on Windows

1. See what you have:

   ```powershell
   python -m writehawk --version
   ```

2. Install the current version. It replaces the old one:

   ```powershell
   python -m pip install {{ site.wheel }}
   ```

Records of changes you made stay where they are, so you can still undo them.

## Update on Linux or a NAS

Download the new file as in [Check Linux or a NAS](check-linux-nas.md), use its name in your commands, and delete the old file. If you use the [scheduled report](scheduled-report.md), run `watch install` again.

## Remove it

> Undo your changes before you remove writehawk. Its records are what makes an undo possible.

1. Look for changes that are still in place:

   ```text
   writehawk status
   ```

2. Undo each one as an administrator or root. Repeat until `status` shows only entries that say **rolled back**, or none:

   ```text
   writehawk rollback --apply
   ```

3. If you set up the scheduled report, remove it, also as an administrator or root:

   ```text
   writehawk watch remove
   ```

4. Remove the program. On Windows:

   ```powershell
   python -m pip uninstall writehawk
   ```

   On Linux or a NAS, delete the downloaded file.

5. Delete the folder with the records: `%ProgramData%\writehawk` on Windows, `/var/lib/writehawk` on Linux. If you never applied a workaround or set up a report, it does not exist.

If the `writehawk` command is not found, use `python -m writehawk` in its place.

## Check that it worked

`python -m writehawk --version` now answers `No module named writehawk`.

## Questions

**What happens if I remove it while a workaround is in place?** The workaround stays, because it is a setting of your system. If you kept the records folder, install writehawk again and undo it.

**Does it leave a service or a driver?** No. It never installs one.

## Related

- [Apply or undo a workaround](workaround.md)
- [Get a report on a schedule](scheduled-report.md)
- [Security and data](security-and-data.md)
