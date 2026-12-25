---
layout: article
order: 10
section: For administrators
title: Linux and NAS settings
description: Decide which of the four recommended settings fit your system, and set or undo them.
who: Everyone can look. Changing a setting needs root.
updated: 2026-12-25
---
On Linux and NAS systems writehawk checks settings, not drivers. EXPOSED means the recommended setting is missing. It does not mean something is broken.

| Rule | Recommended | File |
|---|---|---|
| `linux-docker-json-log-limit` | Logs of each container limited to 3 files of 10 MB | `/etc/docker/daemon.json` |
| `linux-journald-flash-cap` | System log limited to 64 MB | `/etc/systemd/journald.conf.d/writehawk.conf` |
| `linux-ssd-swappiness` | `vm.swappiness` of 10 | `/etc/sysctl.d/99-writehawk-swappiness.conf` |
| `linux-btrfs-sqlite-nocow` | Databases without copy-on-write | By hand, see below |

A limit you have set yourself counts. If the journal is capped at 400 MB, writehawk reads FIXED and leaves it alone.

## Set one

1. See the change:

   ```text
   writehawk fix linux-docker-json-log-limit
   ```

2. Check that nothing else manages the file. The settings program of a NAS may write its own version of `daemon.json`.

   > The limit starts when Docker next starts. writehawk does not restart Docker, because that can stop your containers. When it suits you, run `systemctl restart docker` as root.

3. Apply it as root:

   ```text
   writehawk fix linux-docker-json-log-limit --apply
   ```

   ```text
   Applied. Ledger entry 20261224-010000-linux-docker-json-log-limit.
   ```

Docker uses the limit for containers created after the change. Existing containers keep their old logging until you create them again.

## Undo it

`writehawk rollback` shows what would be restored, and `writehawk rollback --apply` does it. If you changed `daemon.json` after the fix, your changes stay and only the limit is taken out. After undoing the swap setting, the running system keeps the value 10 until the next restart.

## Databases on Btrfs

`writehawk fix linux-btrfs-sqlite-nocow` prints the steps and changes nothing, because the application has to be stopped first:

1. Stop the application that uses the database.
2. Create a new folder next to the database folder and mark it with `chattr +C`.
3. Copy the database and its `-wal` and `-shm` files into it with `cp --reflink=never`.
4. Check with `lsattr -d` that the folder shows `C`.
5. Swap the folders and start the application.

Keep a backup until the application has run for a while. writehawk cannot see this mark on single folders, so the rule keeps reading EXPOSED.

## Check that it worked

The rule reads **FIXED**, and `writehawk status` shows the setting as **still set**.

## Questions

**Why is the log still being written after I set a limit?** The limit caps the size. It does not stop the logging.

**Has this been tried on real systems?** All three settings were applied and undone as root on an Ubuntu machine, and the Btrfs steps were followed there with a real database. No NAS has had them applied yet.

## Related

- [Check Linux or a NAS](check-linux-nas.md)
- [Apply or undo a workaround](workaround.md)
- [Troubleshooting](troubleshooting.md)
