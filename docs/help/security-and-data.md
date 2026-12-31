---
layout: article
order: 14
section: Security and data
title: Security and data
description: Know what writehawk reads, what it can change, what it stores and who can see it.
who: Everyone.
updated: 2026-12-31
---
The full list is in the [security policy](https://github.com/BiosSystem/writehawk/blob/master/SECURITY.md). This is the short version.

## What it reads

- Names of files that are written, with position and size. Never the content.
- Write counters of programs and drives.
- Graphics cards, driver versions, screens in use, drive types.
- The settings a workaround would change.
- Program files of running programs, to check who made them.
- Names of installed programs, only to see whether a vendor's update program is there.

It does not read documents or serial numbers of drives.

## What it can change

Only with `--apply`, and only for a rule you name:

- On Windows: one registry value for the NVIDIA rule, and the start type of one AMD service.
- On Linux: the three files listed in [Linux and NAS settings](linux-settings.md).
- `--now` also stops or restarts the one service the rule names. writehawk refuses if that service runs in a protected process. This works on Windows only.
- `watch install` adds one scheduled task or cron entry. On Linux, when writehawk runs from the downloaded file, it also keeps a copy in `/var/lib/writehawk` that only root can change. It refuses a Python that a standard user can change, because the job runs with full rights.

## What it stores

| What | Where | Until |
|---|---|---|
| Records of changes | `%ProgramData%\writehawk\ledger` or `/var/lib/writehawk/ledger` | You delete them |
| Scheduled report | `%ProgramData%\writehawk\report.json` or `/var/lib/writehawk/report.json` | The next run replaces it |
| Report you ask for | The file you name | You delete it |

A check on its own stores nothing. The full check writes one small test file into the temp folder to see that it works, and deletes it.

## Who can see it

Every user of the computer can read those folders. Only administrators can change them. writehawk makes no network connection, has no account and collects no statistics.

> Read a report before you share it. File paths can contain a user name.

## Check your download

Every release lists the SHA-256 of its files. On Windows, compare it with:

```powershell
Get-FileHash .\writehawk-{{ site.version }}-py3-none-any.whl
```

On Linux: `sha256sum writehawk-{{ site.version }}-py3-none-any.whl`. The values are in the [release notes](https://github.com/BiosSystem/writehawk/releases/latest).

## Report a weakness

Use **Report a vulnerability** on the [Security tab](https://github.com/BiosSystem/writehawk/security). Please do not open a public issue for it.

## Questions

**What if the full check is interrupted?** On Windows the recording it started can stay until the next check or a restart. It holds nothing on the drive.

**Can I read the source code?** Yes. Each release has it as `writehawk-{{ site.version }}.tar.gz`.

## Related

- [Who can do what](who-can-do-what.md)
- [Reports and scripts](reports-and-scripts.md)
- [Update or remove writehawk](update-remove.md)
