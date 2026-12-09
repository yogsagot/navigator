# Snapshots

The snapshots plugin shows earlier versions of a directory or a file, from the snapshots your file system already keeps:

| Kind | Where it comes from |
|---|---|
| snapper | Btrfs snapshots made by snapper (openSUSE, Fedora and others), with their dates and descriptions |
| Timeshift | Timeshift's snapshots, in Btrfs mode and in rsync mode (on another disk too) |
| ZFS | A ZFS dataset's snapshots |
| `.snapshot` | The snapshots a NetApp or another file server offers over NFS or SMB |

Nothing is changed: the snapshots are only read, and getting something back is an ordinary copy.

## Previous versions

`Disk > Plugins > Previous versions...` lists the snapshots that hold the active panel's directory, newest first, by date, kind,
name and description. A snapshot taken before the directory existed says *(not there then)*. Choose one: the active
panel goes to the directory as it was in that snapshot, and the other panel to the directory as it is now. To restore a
file, copy it across with `F5`.

When the panel is already inside a snapshot, the list starts with *Current version*, which takes it back to the
directory as it is now.

## Compare with snapshot

`Disk > Plugins > Compare with snapshot...` asks for a snapshot in the same way, puts the panels side by side, and opens the
*Synchronize* window: every file that differs between the snapshot and now, down both trees. Its `F5` copies the
chosen side across, as in `Compare directories`.

## Versions of a file

*Versions of this file*, in a file's right-click menu (under *Plugins*), lists that file's copy in every snapshot that has one, newest
first. Their sizes and dates show which ones differ. `F3` views one, `F5` copies it back, and `..` returns to the
directory.

## When nothing is found

- The directory is on a file system without snapshots (ext4, XFS without LVM snapshots): there is nothing to show.
- The snapshots belong to root. On openSUSE, `/.snapshots` can be read by root only, and the plugin says so rather
  than finding nothing. Run Navigator as root, or let your user read the snapshots, to see them.
- ZFS snapshots are listed by name without being looked into, so a snapshot taken before the directory existed is
  only found out when you open it.
