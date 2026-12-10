# rclone

The rclone plugin opens any remote `rclone` knows in a panel -- Google Drive, OneDrive, Dropbox, Box, pCloud, Mega,
Backblaze B2, a WebDAV server and some seventy more: browse them, view and edit files, and copy them in and out with
`F5`. It needs the `rclone` command; its entry is greyed without it.

## Opening a remote

`Utilities > Link > rclone remote...` (or *rclone remote* under *Link* in the `Alt+F1`/`Alt+F2` box) opens a link
manager like the other protocols' (Help's *Connections* page). Below your saved links it lists every remote
`rclone config` has set up, with its kind; choose one and *Connect*. `Ctrl+R` reads the list again.

- *Remote* is the remote's name, exactly as `rclone config` named it.
- *Directory* is where the panel starts; empty is the remote's root.
- *Configure...* runs `rclone config` in a window, to set remotes up, change them or remove them.

An rclone configuration kept encrypted asks for its password once, and it can be kept in the desktop's keyring.

From the command line: `nav rclone://REMOTE/dir`.

## What works

Listing, viewing, editing, copying in and out, making directories, renaming and deleting work as on the disk, as
far as the service allows: a remote that cannot rename a directory has it copied and the original deleted.
