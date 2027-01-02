# History

What was done and decided, by date. [CHANGELOG.md](CHANGELOG.md) lists what
changed per version, and the [releases](https://github.com/BiosSystem/writehawk/releases)
hold the files. Numbers are pull requests in this repository, which holds the
project site, the documents and the releases. The source code is in the
`.tar.gz` of every release.

## 21 to 23 November 2026: first releases

- Versions 0.1.0 (Windows) and 0.2.0 (Linux and NAS systems as a preview).
- The repository became a project page with releases (#2 to #6).

Decided: no driver, no service, no internet connection. Nothing is changed
without `--apply`, and a file that no known problem explains is reported, never
acted on.

## 24 to 26 November 2026: tests on real systems

- The page says what has been tested and what has not, and shows output of the
  real program. An invented NAS example was removed (#8) and came back with
  real output in 0.2.1 (#9).
- 0.2.1: Linux results spoke of graphics drivers. They now speak of settings.
- 0.2.2: the Docker and journald settings were applied and undone against the
  real services. The page had stated other values than the program writes, and
  the Btrfs workaround did nothing; those steps are now done by hand (#10).
- 0.2.3: calls to system programs got a time limit. The page was rewritten for
  people who have never used a command line (#12), and its example replays the
  way the program runs (#14).
- 0.2.4: the first run on a real NAS, a UGREEN with UGOS Pro. A capped system
  journal was reported as a problem, and the install steps needed `pip`, which
  that system does not have. writehawk now runs from the downloaded file (#16).

Tried and not reached:

- The NVIDIA problem did not start in the three minutes its workaround was
  switched off, so writehawk has not yet caught a graphics driver loop live.
- No Windows 10 PC was available. Windows Sandbox only offers the version of
  the PC it runs on.

## December 2026: checked claims, Help, 0.2.5 to 0.2.9

- 6 December: the [releases archive](https://biossystem.github.io/writehawk/releases/)
  (#17).
- 22 December: every statement on the site was compared with version 0.2.4.
  The wrong ones were corrected, among them macOS support, which does not
  exist (#19).
- 24 December: 0.2.5. The full check names the program behind a loop, and its
  summary no longer says "nothing needs your attention" while it lists one
  (#21).
- 24 December: [Help](https://biossystem.github.io/writehawk/help/), 15 articles
  for users, administrators and scripts (#23). A check fails when a link is dead
  or an article is incomplete.
- 24 December: 0.2.6. Writing the Help articles showed that the scheduled
  report never ran when writehawk was started from the downloaded file. Letting
  the schedule use the download itself was dropped, because root would then run
  a file that a normal user can replace. It uses a copy only root can change
  (#27).
- 24 December: this history and the list of controls in the security policy
  (#25). The README got a section about Bios System (#29).
- 25 December: 0.2.7. The driver versions in the rules were compared with the
  vendors' own release notes. NVIDIA lists the fix in 621.40, not in the hotfix
  621.35 that the rule named, and AMD had fixed older cards in 26.12.1 (#31).
- 25 December: 0.2.8. Version 0.2.7 ran as root on a throwaway Ubuntu machine with
  Btrfs, Docker and cron. That showed that `--now` never worked on Linux. Reading
  the code behind it found that undoing the Docker setting dropped later edits of
  the file. Seeing the NOCOW mark on single Btrfs folders was dropped: one missed
  folder would make the rule read FIXED wrongly (#34).
- 31 December: 0.2.9. Every feature was run again and the code was read as an
  attacker would. That found two local security holes in 0.1.0 to 0.2.8, in undo
  and in the scheduled report. Both are closed. Version 0.2.8 ran as root on an
  Ubuntu machine with Docker running, which had been missing.

## January 2027

- 1 January: 0.2.9 released (#38).
- 2 January: a description of how writehawk works inside.
