---
layout: article
order: 3
section: For users
title: Check a Windows PC
description: Install writehawk, run the check and see in one line whether you need to do anything.
who: Everyone. No administrator rights needed.
updated: 2026-12-24
---
The first time takes about five minutes. After that, one command is enough.

## Before you start

You need Python 3.11 or newer, a free program that writehawk runs on. If you are not sure whether you have it, start with step 1.

## Steps

1. Download the [Python 3.14 installer for Windows](https://www.python.org/ftp/python/3.14.11/python-3.14.11-amd64.exe) and open it.
2. On its first screen, tick **Add python.exe to PATH**, then click **Install Now**.
3. Click **Start**, type **PowerShell** and press Enter. If PowerShell was already open, close it and open a new window.
4. Copy this line, paste it into the window with Ctrl+V and press Enter:

   ```powershell
   python -m pip install {{ site.wheel }}
   ```

5. Do the same with this line:

   ```powershell
   python -m writehawk scan
   ```

6. Wait about 20 seconds. A bar shows the time left.

## Check that it worked

The last line starts with **Summary** and tells you whether to do anything:

```text
Summary: nothing needs your attention.
```

If it says something else, open [Understand the result](read-the-result.md).

## Do the full check

The check above looks for the known problems only. To also find any other program that keeps rewriting a file, run step 5 again in a PowerShell window opened with **Run as administrator**. [Run the full check](full-check.md) explains the extra lines you get. It still changes nothing.

## If something goes wrong

- **"python is not recognized"**: open a new PowerShell window. If it still happens, run the Python installer again and tick **Add python.exe to PATH**.
- **"No module named writehawk"**: step 4 did not finish. Run it again and read its last line.
- For other messages see [Troubleshooting](troubleshooting.md).

## Questions

**Does the check change anything?** No. It only reads.

**How often should I run it?** After a graphics driver update, or when a drive tool shows more writing than you expect.

**Do I need this if I have no NVIDIA or AMD card?** The two known problems then read NOT APPLICABLE. The full check still finds other programs that write in a loop.

## Related

- [Understand the result](read-the-result.md)
- [Fix the NVIDIA or AMD problem](nvidia-amd.md)
- [Update or remove writehawk](update-remove.md)
