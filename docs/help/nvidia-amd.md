---
layout: article
order: 6
section: For users
title: Fix the NVIDIA or AMD problem
description: Install the driver version that ends the writing, and learn why it did not arrive by itself.
who: Everyone who may install drivers on the PC.
updated: 2026-12-25
---
The lasting fix is the vendor's own driver. The result names the version you need.

| Rule | Affected | Fixed in |
|---|---|---|
| `nvidia-nvtopps-log-rewrite` | NVIDIA drivers 621.14 to 621.35 | 621.40 |
| `amd-eeu-dump-files` | AMD Software (Adrenalin) before the fix; the first affected version is not known | 26.11.2, or 26.12.1 for older cards |

## NVIDIA

NVIDIA's display service rewrites one log file without pause, even while the PC is idle. Not every PC with an affected driver shows it.

1. Open NVIDIA's support site in your browser.
2. Download the newest driver for your graphics card. It must be **621.40** or newer.
3. Install it and restart the PC.
4. Run `python -m writehawk scan` again.

The hotfix 621.35 came first, but users reported that the writes went on after it. writehawk 0.2.6 and older show 621.35 as FIXED; update writehawk if you have it.

## AMD

AMD's External Events Utility writes files into a folder named `EeuDumps` while the PC is idle, and when windows are moved or resized.

1. Open AMD's support site in your browser.
2. Download AMD Software **26.11.2** or newer for your graphics card.
3. Install it and restart the PC.
4. Run `python -m writehawk scan` again.

Which version has the fix depends on the card:

| Card | Fixed in |
|---|---|
| Radeon RX 7000 and newer | 26.11.1, although writehawk asks for 26.11.2 |
| Radeon RX 5000 and RX 6000 | 26.11.2 |
| Radeon RX 400, RX 500, RX Vega and Radeon VII | 26.12.1, a package of its own |

AMD states nothing for built-in graphics, so a newer version number alone does not prove the fix there.

## Check that it worked

The rule now reads **FIXED**:

```text
nvidia-nvtopps-log-rewrite: FIXED
```

## Why the fix did not arrive by itself

The result lists the reasons it finds on your PC. The usual ones:

- The fix first came out as a hotfix or an optional release, which update programs may not offer.
- No update program from the vendor is installed.
- The driver came from Windows Update or the maker of the PC.
- The PC is a notebook. Their makers often publish drivers later.

## If you cannot update yet

An administrator can switch off the part that keeps writing until you can. See [Apply or undo a workaround](workaround.md).

## Questions

**Will I lose settings when I update the driver?** That is up to the vendor's installer. writehawk is not involved.

**The rule still reads ACTIVE after the update.** The files are still being written. Restart the PC and check again. If it stays, [report it](https://github.com/BiosSystem/writehawk/issues) with the output.

## Related

- [Understand the result](read-the-result.md)
- [Apply or undo a workaround](workaround.md)
- [Troubleshooting](troubleshooting.md)
