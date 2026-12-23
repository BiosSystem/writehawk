---
layout: article
order: 12
section: For scripts and several computers
title: Reports and scripts
description: Read results from a script, and keep an eye on more than one computer.
who: Everyone can write a report. The part about rewrite loops needs administrator rights or root.
updated: 2026-12-24
---
`writehawk report` runs the same check as `scan` and prints everything as JSON.

## Write a report

```text
writehawk report --seconds 20 --out report.json
```

Without `--out` the JSON goes to the screen. A reader never sees half a file, because the report is written under another name first.

## What is in it

| Field | Content |
|---|---|
| `format` | Version of this layout, now `1` |
| `tool_version`, `created`, `elevated`, `watched_seconds` | Which version, when, with which rights, for how long |
| `findings` | One entry per rule: `rule`, `status`, `installed_releases`, `fixed_in`, `workaround_in_place`, `activity` and more |
| `unknown_rewrite_loops` | Other loops: `path`, `bytes_written`, `rewrite_ratio`, `process`. `null` means it was not checked, an empty list means none seen |
| `changes_made` | Changes made with writehawk and their state |
| `display_adapters`, `volumes`, `session`, `processes`, `driver_delivery` | Hardware and how drivers reach this computer |

The status words are those from [Understand the result](read-the-result.md), in small letters: `exposed`, `active`, `fixed`.

## Act on it in PowerShell

```powershell
$r = Get-Content report.json -Raw | ConvertFrom-Json
$r.findings | Where-Object { $_.status -in 'active', 'exposed' } | Select-Object rule, status
$r.unknown_rewrite_loops | Select-Object process, path, rewrite_ratio
```

## Exit codes

| Command | Code | Meaning |
|---|---|---|
| `scan` | 0 | No rule is EXPOSED or ACTIVE |
| `scan` | 1 | At least one rule is EXPOSED or ACTIVE |
| `report` | 0 | The report was written, whatever it found |
| `selftest` | 1 | At least one check failed |
| Any | 1 | Refused, for example because of missing rights |
| Any | 2 | The command was typed wrong |

A rewrite loop that no rule explains does not change the exit code of `scan`. Read `unknown_rewrite_loops` for that.

## Several computers

writehawk has no server and no central view. A setup that works:

1. Set up the [scheduled report](scheduled-report.md) on each computer.
2. Collect the files with the tool you already use to manage them.
3. List the computers with an `active` or `exposed` finding, or with a loop, using the lines above.
4. Fix those with the vendor's driver through your usual software distribution.

Reports leave out device ids, serial numbers, the computer maker and the names of installed programs. File paths are included and can contain a user name, so treat the files accordingly.

## Questions

**Will the layout change?** If fields change their meaning, `format` gets a new number.

**Can a script apply workarounds?** `fix <rule> --apply` runs without questions, so it could. Look at the change on one computer first.

## Related

- [Get a report on a schedule](scheduled-report.md)
- [All commands](commands.md)
- [Security and data](security-and-data.md)
