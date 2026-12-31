---
layout: article
order: 15
section: Troubleshooting and questions
title: Troubleshooting
description: Find the message you see and what helps.
who: Everyone.
updated: 2026-12-31
---
Start with `writehawk selftest`. It tests each part and prints PASS, FAIL or SKIP. Skipped trace checks are normal without administrator rights.

## It does not start

| Message | What helps |
|---|---|
| python is not recognized | Open a new PowerShell window. If it stays, run the Python installer again and tick **Add python.exe to PATH** |
| No module named writehawk | Install it again. On Linux, check that the path after `PYTHONPATH=` points at the downloaded file |
| No module named pip | Run writehawk [from the file](check-linux-nas.md). It needs no installation |
| externally-managed-environment | Your Linux system protects its Python. Run writehawk [from the file](check-linux-nas.md) |
| writehawk is not recognized | Use `python -m writehawk` in its place |

## It refuses

| Message | What helps |
|---|---|
| needs an elevated terminal | Use **Run as administrator**, or `sudo` on Linux |
| there is nothing to work around | You have the fix. Nothing to do |
| the workaround is not offered on this machine | The AMD card drives a screen. [Update the driver](nvidia-amd.md) |
| protected or could not be identified | Apply without `--now`, then restart the computer |
| On Linux writehawk does not restart services | Apply without `--now`, then run the `systemctl restart` command it prints |
| could not be read as JSON | Docker's `daemon.json` has a mistake in it. Correct the file, then try again |
| somebody who is not an administrator | Another account made writehawk's folder or wrote a record in it. Look at what is in the folder, delete it if it is not yours, then try again |
| can be changed without administrator rights | The scheduled report needs a Python installed for all users. See [Get a report on a schedule](scheduled-report.md) |
| No ledger entry to roll back | No change is left to undo |

## The result looks wrong

- **"unknown rewrite loops: not checked"**: normal without administrator rights. See [Run the full check](full-check.md).
- **VERSION UNKNOWN**: the driver version could not be read. Update the driver.
- **EXPOSED after moving a database on Btrfs**: writehawk cannot see the mark on a single folder. Check it with `lsattr -d`.
- **ACTIVE although the version is fixed**: the files are still being written. Restart, check again, and report it if it stays.
- **A file changed during the check but the rule reads FIXED** on Linux: expected. A limit caps the size of a log and does not stop it.

## The scheduled report has no new date

- `writehawk watch status` says whether it is set up.
- "Nothing was scheduled" is followed by the reason. If the scheduler could not start writehawk, install it with `pip` from an administrator or root terminal, or run it from the [downloaded file](check-linux-nas.md) on Linux, then try again.
- If you set it up with version 0.2.5 or older from the downloaded file, run `watch install` again. See [Get a report on a schedule](scheduled-report.md).
- On Windows, open **Task Scheduler** and look at **writehawk report** and its last result.

## probe stops

"the volume may be stalled" means a test program did not finish within 5 minutes. Check the health of that drive before you try again.

## Ask for help

1. Run `writehawk selftest` and `writehawk scan`.
2. Remove your user name from file paths if you like.
3. Open an [issue](https://github.com/BiosSystem/writehawk/issues) with both outputs, or use the [test report form](https://github.com/BiosSystem/writehawk/issues/new?template=test-report.yml) if you only want to share that it works.

## Related

- [Understand the result](read-the-result.md)
- [Apply or undo a workaround](workaround.md)
- [All commands](commands.md)
