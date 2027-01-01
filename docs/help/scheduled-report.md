---
layout: article
order: 11
section: For administrators
title: Get a report on a schedule
description: Have the computer write a report every few hours, and read it when it suits you.
who: Administrators on Windows, root on Linux.
updated: 2026-12-31
---
The scheduled report runs the full check for 60 seconds and writes the result to a file. It never applies a workaround and sends nothing.

## Before you start on Windows

The report runs with full rights, so it needs a Python that only administrators can change. **Install Now** in the Python installer sets Python up for one user, which is fine for everything else. For the scheduled report:

1. Open the [Python installer]({{ site.python }}) and choose **Customize installation**, then **Next**.
2. Tick **Install Python for all users** and click **Install**.
3. Open PowerShell with **Run as administrator** and install writehawk with that Python:

   ```powershell
   & "$env:ProgramFiles\Python314\python.exe" -m pip install {{ site.wheel }}
   ```

In the steps below, use `& "$env:ProgramFiles\Python314\python.exe" -m writehawk` in place of `writehawk`.

## Set it up

1. Open PowerShell with **Run as administrator**, or a root shell on Linux.
2. Choose how often, from 1 to 23 hours. Without `--hours` it is every 6 hours:

   ```text
   writehawk watch install --hours 6
   ```

3. Run it once by hand so you do not have to wait. On Windows:

   ```powershell
   schtasks /run /tn "writehawk report"
   ```

The report is written to `%ProgramData%\writehawk\report.json` on Windows and `/var/lib/writehawk/report.json` on Linux. Each run replaces the last one. Add `--out <file>` to use another place. It must be a folder that only administrators can change.

## On a NAS that runs the downloaded file

The same command works. Run it from the folder that holds the file:

```sh
sudo env PYTHONPATH=$PWD/writehawk-{{ site.version }}-py3-none-any.whl python3 -m writehawk watch install
```

writehawk puts a copy of itself in `/var/lib/writehawk` and schedules that copy, so you can delete the download.

- After an update, run the command again. The schedule keeps using the old copy until then.
- If you set up the report with version 0.2.5 or older this way, it never ran. The command replaces it.
- Some NAS systems replace files in `/etc` during an update. Run `writehawk watch status` afterwards.

## Check that it worked

`writehawk watch status` says "the scheduled report is installed", and the report file has a new date after the first run.

## Remove it

```text
writehawk watch remove
```

This also deletes the copy that a NAS uses. The last report stays. Delete the file if you do not need it.

## Questions

**Will it tell me when it finds something?** No. It only writes the file. [Reports and scripts](reports-and-scripts.md) shows how to read it from a script.

**Which account does it use?** The Windows system account, or root on Linux, because the full check needs those rights.

**I set it up with 0.2.8 or older on Windows. What now?** Run `watch install` again with 0.2.9. If it refuses, run `watch remove` and follow the steps for Windows above.

**Does it keep old reports?** No. Copy the file if you want to compare.

## Related

- [Reports and scripts](reports-and-scripts.md)
- [Run the full check](full-check.md)
- [Update or remove writehawk](update-remove.md)
