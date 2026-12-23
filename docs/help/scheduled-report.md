---
layout: article
order: 11
section: For administrators
title: Get a report on a schedule
description: Have the computer write a report every few hours, and read it when it suits you.
who: Administrators on Windows, root on Linux.
updated: 2026-12-24
---
The scheduled report runs the full check for 60 seconds and writes the result to a file. It never applies a workaround and sends nothing.

## Before you start

writehawk must be installed with `pip`, as in [Check a Windows PC](check-windows.md).

> If you run writehawk from the downloaded file, as on UGOS, do not use `watch install`. Version {{ site.version }} says the report is installed, but the scheduled job cannot find the program. Use the cron line below.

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

The report is written to `%ProgramData%\writehawk\report.json` on Windows and `/var/lib/writehawk/report.json` on Linux. Each run replaces the last one. Add `--out <file>` to use another place.

## On a NAS that runs the downloaded file

1. Put the file where it can stay, for example `/opt/writehawk`.
2. As root, create `/etc/cron.d/writehawk-report` with this one line:

   ```text
   0 */6 * * * root PYTHONPATH=/opt/writehawk/writehawk-{{ site.version }}-py3-none-any.whl python3 -m writehawk report --seconds 60 --out /var/lib/writehawk/report.json
   ```

Some NAS systems replace files in `/etc` during an update, so check it afterwards.

## Check that it worked

`writehawk watch status` says "the scheduled report is installed", and the report file has a new date after the first run.

## Remove it

```text
writehawk watch remove
```

The last report stays. Delete the file if you do not need it.

## Questions

**Will it tell me when it finds something?** No. It only writes the file. [Reports and scripts](reports-and-scripts.md) shows how to read it from a script.

**Which account does it use?** The Windows system account, or root on Linux, because the full check needs those rights.

**Does it keep old reports?** No. Copy the file if you want to compare.

## Related

- [Reports and scripts](reports-and-scripts.md)
- [Run the full check](full-check.md)
- [Update or remove writehawk](update-remove.md)
