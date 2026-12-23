---
layout: article
order: 9
section: For administrators
title: Apply or undo a workaround
description: See the change, make it, check it, and put everything back when you no longer need it.
who: Everyone can look at the change. Making or undoing it needs administrator rights or root.
updated: 2026-12-24
---
A workaround is a stopgap until the fixed version is installed. If you can [update](nvidia-amd.md), do that instead.

## Before you start

- Run `writehawk scan` and note the name of the rule, for example `nvidia-nvtopps-log-rewrite`.
- NVIDIA and AMD do not document these two workarounds. writehawk says so each time it offers one.
- The AMD workaround switches off a service. That is reported to break FreeSync and hotkeys when the AMD card drives a screen, so writehawk offers it only when the card drives none.

## Apply it

1. Look at the change. Nothing happens yet:

   ```text
   writehawk fix nvidia-nvtopps-log-rewrite
   ```

2. Read the lines it prints. They name every setting, and end with "Dry run: nothing was changed."

   > The next step changes a system setting. With `--now` it also restarts NVIDIA's display service, and the screen may flicker.

3. Open PowerShell with **Run as administrator** and make the change:

   ```text
   writehawk fix nvidia-nvtopps-log-rewrite --apply --now
   ```

   Without `--now`, the change takes effect when the service next starts, for example after a restart of the PC.

4. Note the last line. It tells you how to undo this change.

## Check that it worked

- `writehawk scan` shows **MITIGATED** for the rule.
- `writehawk status` lists the change as **applied** and the setting as **still set**.

## Undo it

Undo the workaround after you install the fixed driver.

1. See what would be restored:

   ```text
   writehawk rollback
   ```

2. Do it as an administrator:

   ```text
   writehawk rollback --apply
   ```

This undoes the newest change. To undo another one, add its name from `writehawk status`. Restart the PC afterwards so the service reads the old setting.

## If something goes wrong

- **"the workaround is not offered on this machine"**: the AMD card drives a screen, or writehawk could not tell. Update the driver instead.
- **"runs in a process that is protected or could not be identified"**: apply without `--now` and restart the PC.
- **"Rolled back in part"**: something else changed the setting after you applied the workaround, so writehawk left it alone. Check the setting, and add `--force` only if you want the old value back anyway.

## Questions

**What if the PC loses power in the middle?** The old value is written down before anything changes, so `writehawk rollback` can still undo it.

**Does a workaround survive a driver update?** That depends on the vendor's installer. Run the check after every driver update.

## Related

- [Fix the NVIDIA or AMD problem](nvidia-amd.md)
- [Linux and NAS settings](linux-settings.md)
- [Security and data](security-and-data.md)
