---
layout: article
order: 1
section: Get started
title: What writehawk does
description: Learn what a rewrite loop is, what writehawk looks for, and what it leaves alone.
who: Everyone.
updated: 2026-12-24
---
An SSD can only take so much writing over its life. Normal use stays far below that limit. A program with a bug can save the same small file over and over, all day, even while nobody uses the computer. That is a **rewrite loop**. The computer does not slow down and no error appears, so most people never notice.

writehawk is a free program you start from a command line. It does three things:

1. **It checks for known problems.** On Windows these are a bug in NVIDIA drivers and one in AMD's graphics software. On Linux and NAS systems they are four settings that cause extra writing.
2. **It looks for unknown ones.** With administrator rights it watches every file write for a short time and lists any file that keeps being rewritten, with the program that does it.
3. **It offers a workaround where one exists.** You see the change first, you decide, and you can undo it.

## What it does not do

- It does not stop, slow down or remove programs.
- It does not repair a drive or tell you how worn it is.
- It does not change anything unless you add `--apply`.
- It does not go online and sends nothing anywhere.
- It does not run in the background. A [scheduled report](scheduled-report.md) exists, but only if you set it up.

## Words used in this Help

| Word | Meaning |
|---|---|
| Rule | One known problem that writehawk can check, with a short name such as `nvidia-nvtopps-log-rewrite` |
| Rewrite loop | A program saving the same part of a file again and again |
| Workaround | A setting that stops the writing until you can install the real fix |
| Record | What writehawk writes down before a change, so the change can be undone |
| Trace | Watching every file write for a few seconds; needs administrator rights or root |

## Where it runs

Windows 10 and 11, and Linux and NAS systems as a preview, with Python 3.11 or newer. It has been run on Windows 11, in Linux containers and on a UGREEN NAS with UGOS Pro. A Windows 10 PC and other NAS systems have not run it yet; the project page keeps the [exact list](../index.html#tested). It does not run on macOS.

## Questions

**Does a finding mean my drive is damaged?** No. It means something writes more than it should. Stopping it early is the point.

**Is there a window with buttons?** No. writehawk is used from a command line. [Check a Windows PC](check-windows.md) explains every step for people who have never used one.

**What does it cost?** Nothing. It is free software under the MIT license, and the source code is in every release.

## Related

- [Who can do what](who-can-do-what.md)
- [Check a Windows PC](check-windows.md)
- [Security and data](security-and-data.md)
