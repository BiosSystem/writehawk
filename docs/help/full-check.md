---
layout: article
order: 8
section: For administrators
title: Run the full check
description: Find any program that keeps rewriting a file, and decide what to do about it.
who: Administrators on Windows, root on Linux and NAS systems.
updated: 2026-12-24
---
With administrator rights the same `scan` command also watches every file write while it runs.

## Steps

1. Open PowerShell with **Run as administrator**. On Linux or a NAS, use `sudo` as shown in [Check Linux or a NAS](check-linux-nas.md).
2. Use the computer as usual, or leave it idle if you want to see what writes while nobody works.
3. Run a longer check than the usual 20 seconds:

   ```text
   writehawk scan --seconds 60
   ```

4. Read the lines under **unknown rewrite loops**:

   ```text
   unknown rewrite loops (reported only, no rule explains them)
     C:\ProgramData\ExampleApp\state.db: 96.0 MB, rewritten 6144x, by ExampleApp.exe
   ```

## Look closer

- `writehawk trace --seconds 30` ranks files by bytes written. A ratio of 1 is normal writing. A ratio in the hundreds or thousands is a loop. The **flushed** column shows what left the memory cache for the drive; a loop with nothing flushed costs the drive little.
- `writehawk top` ranks programs by how much they write per second. It also counts writes that never reach a drive, such as those between programs.
- `writehawk probe --dir <folder>` writes small test files and shows what a loop costs on that drive. It takes about a minute and removes its files.

## What to do about a program in the list

writehawk only reports these. It has no fix for a program it does not know.

1. Check that it is still there in a second run. A single busy moment, such as an installation, is not a loop.
2. Update the program.
3. Look for a setting that reduces its logging or how often it saves.
4. Report it to the maker, with the file, the amount and the time you watched.
5. If you think others have the same problem, [tell us](https://github.com/BiosSystem/writehawk/issues), so it can become a rule.

## Check that it worked

After an update or a changed setting, run the check again for the same time. The file should be gone from the list.

## Questions

**Is every loop harmful?** No. If the rewrites stay in memory, little reaches the drive. That is why `trace` shows flushed bytes separately.

**Can the check itself slow the computer down?** It records every file write while it runs, so keep it to a minute or so. It stops when the time is over.

**Can I leave it running?** No. Use a [scheduled report](scheduled-report.md) to look at regular times.

## Related

- [Understand the result](read-the-result.md)
- [Reports and scripts](reports-and-scripts.md)
- [All commands](commands.md)
