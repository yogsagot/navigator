# Backups

The backups plugin opens [restic](https://restic.net) and [BorgBackup](https://www.borgbackup.org) repositories in a
panel. A repository's snapshots are listed as directories, and inside each is what it saved. `F3` views a file as it was
then, and `F5` copies files and directories out to the other panel: you can restore just what you need without
restoring the whole snapshot. Nothing in a repository can be changed from here.

The plugin runs `restic` or `borg` itself, so the one you use must be installed. A command that is missing greys its
menu entry, which says what to install.

## Opening a repository

- `Utilities > Link > restic repository...` or `borg repository...`, or the same entries under *Link* in the
  `Alt+F1`/`Alt+F2` box. Type the repository as you would give it to the tool: a directory such as `/srv/backup`,
  or a remote one such as `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` or `ssh://ann@nas/./borg`.
- On a repository's directory in a panel, the right-click menu's *Plugins > Open as backup repository*.

`Alt+H` (Disconnect) closes it, as it does any link.

## What is shown

| Where | What |
|---|---|
| The root | restic: each snapshot, named by when it was taken and its short id (`2026-12-08_101500_ab12cd34`). borg: each archive under its own name |
| Inside a snapshot | The files and directories it saved, with their sizes, times and permissions; links show where they pointed |

restic lists one directory at a time, so even a huge snapshot opens quickly. borg can only list an archive whole, so
the first step into a borg archive reads all of its file names (once: the list is kept). A large archive can take a
while.

`F3` fetches the whole file first, because neither tool can read part of a file.

## Passwords

When the repository is encrypted, Navigator asks for its password (borg calls it a passphrase), and *Save in
keyring* keeps it in the desktop's keyring. It reaches the tool through its environment (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), never on a command line other programs could see.

If your environment already gives the tool its password (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` and the like), nothing is asked.

The plugin reads restic repositories without locking them (`--no-lock`), so it can browse while a backup is running.
For borg, the 1.x command line is used.
