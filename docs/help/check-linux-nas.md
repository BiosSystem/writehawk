---
layout: article
order: 4
section: For users
title: Check Linux or a NAS
description: Run writehawk from one downloaded file, without installing anything.
who: Everyone who can open a terminal on the system. The full check needs root.
updated: 2026-12-24
---
Linux and NAS support is a preview. It has been run on a UGREEN NAS with UGOS Pro and in Linux containers.

## Before you start

- You need a terminal. On a NAS that is usually SSH, which you switch on in the settings of the NAS.
- You need Python 3.11 or newer. `python3 --version` shows what you have.

## Steps

1. Download the program file:

   ```sh
   curl -LO {{ site.wheel }}
   ```

2. Run the check:

   ```sh
   PYTHONPATH=$PWD/writehawk-{{ site.version }}-py3-none-any.whl python3 -m writehawk scan
   ```

3. For the full check, which also watches every file write, run it as root:

   ```sh
   sudo env PYTHONPATH=$PWD/writehawk-{{ site.version }}-py3-none-any.whl python3 -m writehawk scan
   ```

Nothing is installed. The `PYTHONPATH=...` part tells Python to read the program from the downloaded file, which also works on systems without `pip`, such as UGOS.

In the other articles, commands are written as `writehawk scan`. On your system, put the same `PYTHONPATH=... python3 -m writehawk` in its place.

## Check that it worked

You see one block per setting and a last line that starts with **Summary**:

```text
linux-docker-json-log-limit: FIXED
  Docker container JSON logs have no max-size cap, causing continuous SSD write churn
  Docker Engine / Container Manager: has the recommended setting
```

The first indented line describes the problem the rule looks for. The word after the name is your result: here FIXED, so the setting is in place.

## If something goes wrong

- **"No module named writehawk"**: the path is wrong. Run the command in the folder that holds the downloaded file.
- **"unknown rewrite loops: not checked"**: you ran it without root. That is normal for step 2.

## Questions

**Does this work on Synology, TrueNAS or Unraid?** writehawk recognizes them, but nobody has reported a run yet. If you try it, [share the result](https://github.com/BiosSystem/writehawk/issues/new?template=test-report.yml).

**The check says EXPOSED for a setting. Is that urgent?** No. It means the recommended setting is missing, not that something is broken. See [Linux and NAS settings](linux-settings.md).

## Related

- [Understand the result](read-the-result.md)
- [Linux and NAS settings](linux-settings.md)
- [Troubleshooting](troubleshooting.md)
