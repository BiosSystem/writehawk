---
layout: article
order: 2
section: Get started
title: Who can do what
description: See which actions work for everyone and which need administrator rights or root.
who: Everyone.
updated: 2026-12-24
---
writehawk has no accounts, no sign-in and no roles of its own. What you can do depends on how you start it: as a normal user, or with administrator rights (on Linux and NAS systems, as root).

| Action | Command | Normal user | Administrator or root |
|---|---|---|---|
| Check the known problems | `scan` | Yes | Yes |
| Find programs that rewrite files | `scan` | No, it says "not checked" | Yes |
| Rank programs by writing | `top` | The programs you may read | All programs |
| Rank files by writing | `trace` | No | Yes |
| List graphics cards and drives | `context` | Yes | Yes |
| See what a workaround would change | `fix` | Yes | Yes |
| Apply a workaround | `fix --apply` | No | Yes |
| See what undoing would do | `rollback` | Yes | Yes |
| Undo a change | `rollback --apply` | No | Yes |
| List changes made | `status` | Yes | Yes |
| Write a report file | `report` | Yes, without the trace | Yes |
| Set up or remove the scheduled report | `watch install`, `watch remove` | No | Yes |
| Test writehawk itself | `selftest` | 10 of 12 checks | All 12 checks |
| Measure what a loop costs | `probe` | Yes, without the trace | Yes |

When an action needs more rights, writehawk says so and changes nothing. For example:

```text
Applying needs an elevated terminal. Nothing was changed.
```

## Which one are you?

- **You want to know if your own computer is fine.** Start as a normal user with [Check a Windows PC](check-windows.md) or [Check Linux or a NAS](check-linux-nas.md).
- **You look after the computer.** You can run the [full check](full-check.md) and [apply or undo a workaround](workaround.md).
- **You look after several computers.** There is no central console. Each computer writes its own [report](reports-and-scripts.md), which your scripts can read.

## Start with administrator rights

On Windows:

1. Click **Start** and type **PowerShell**.
2. Choose **Run as administrator**.
3. Click **Yes** when Windows asks.

On Linux or a NAS, put `sudo` in front of the command, as shown in [Check Linux or a NAS](check-linux-nas.md).

## Questions

**Why does the full check need these rights?** Windows and Linux only let an administrator see what other programs write.

**Is it safe to give them?** The [security article](security-and-data.md) lists what writehawk reads and every change it can make.

## Related

- [Run the full check](full-check.md)
- [All commands](commands.md)
- [Security and data](security-and-data.md)
