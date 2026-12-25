---
layout: article
order: 5
section: For users
title: Understand the result
description: Know what each word in the result means and whether you need to act.
who: Everyone.
updated: 2026-12-25
---
A result has three parts: one block per known problem, a line about other rewrite loops, and a summary.

```text
nvidia-nvtopps-log-rewrite: EXPOSED
  NVIDIA display container rewrites its log file without pause
  NVIDIA GeForce RTX 4080: driver 621.24 (affected from 621.14, fixed in 621.40)
...
unknown rewrite loops: not checked, the file trace needs an elevated terminal

Summary: your graphics driver has 1 known problem. Update it to the version named above.
```

## The words

| Word | What it means | What to do |
|---|---|---|
| NOT APPLICABLE | This computer does not have the hardware or software | Nothing |
| NOT AFFECTED | Your version never had the problem | Nothing |
| FIXED | You have the vendor's fix, or the recommended setting | Nothing |
| MITIGATED | You have the problem version, and a workaround stops the writing | Update when you can |
| EXPOSED | You have the problem version, or the setting is missing. It was not seen writing during the check | Update, or set it |
| VERSION UNKNOWN | The driver version could not be read | Update the driver to be safe |
| ACTIVE | It is writing to your drive right now | Act soon |

## Other rewrite loops

This line answers whether any other program keeps rewriting a file:

- **not checked**: you ran writehawk as a normal user. Run the [full check](full-check.md).
- **none seen**: nothing wrote in a loop while writehawk watched.
- **a list**: each line names a file, how much was written, how often it was rewritten, and the program.

```text
unknown rewrite loops (reported only, no rule explains them)
  C:\ProgramData\ExampleApp\state.db: 96.0 MB, rewritten 6144x, by ExampleApp.exe
```

A file is listed when at least 8 MB were written to it during the check and each part was rewritten 20 times or more on average.

## The summary

If you read only one line, read the last one. Examples:

- **nothing needs your attention**: you are done.
- **your graphics driver has 1 known problem**: install the version named in the result. See [Fix the NVIDIA or AMD problem](nvidia-amd.md).
- **1 recommended setting is not in place**: see [Linux and NAS settings](linux-settings.md).
- **no known problem, but 1 file is being rewritten over and over**: see [Run the full check](full-check.md).

## Questions

**Why is it EXPOSED when nothing is being written?** The problem does not show on every computer or all the time. The version is what counts.

**Why do I see EXPOSED again after updating?** Check the version the result prints. Some fixes are separate downloads that automatic updates do not offer.

**The program name is missing in the list.** The program ended before writehawk could ask for its name. Run the check again while it is active.

## Related

- [Fix the NVIDIA or AMD problem](nvidia-amd.md)
- [Run the full check](full-check.md)
- [Apply or undo a workaround](workaround.md)
