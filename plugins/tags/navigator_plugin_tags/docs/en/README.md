# Tags

The tags plugin lets you tag files and directories with words of your own ("work", "invoices", "to read") and find
them again by tag. The tags are the ones KDE's Dolphin uses: they are kept with each file in its `user.xdg.tags`
extended attribute, so a tag given in Navigator shows in Dolphin and the other way round, and they travel with the
file when it is copied or moved on the same kind of disk.

## Seeing tags

- A tagged name has a `•` after it in the panels.
- The *Columns Setup* box (`Alt+K`) has a *Tags* column for the detailed view, off at first, listing each file's tags.
- `Alt+B` (sort order) has *by tags*: tagged files first, grouped by their tags, untagged ones last.

## Tagging

Select the files (or put the cursor on one) and choose `Utilities > Plugins > Tags > Tag...`, or *Tags...* in the panel's
right-click menu (under *Plugins*). The box shows the tags the files all share, separated by commas. Change them and press `Enter`:

- a tag you add is added to every selected file;
- a tag you remove is taken off every selected file;
- each file's other tags are left alone.

Clearing the line takes the shared tags off. A tag cannot contain a comma.

Tags are written as file attributes are (`Alt+E`), so a plugin guarding your files can refuse it, and *As root* is
offered where you lack permission. `File > Undo` (`Ctrl+Z`) puts the tags back as they were.

## Finding by tag

`Utilities > Plugins > Tags > Find by tag...` asks for a tag and lists every file and directory under the panel's directory
that has it, in any case (`Red` finds `red`). The list is a find listing: work with the files as in any panel, and
`..` takes you back.

## Where tags work

Only on files on this computer's disk, and only where the file system keeps extended attributes. Linux's usual file
systems do (ext4, Btrfs, XFS, and tmpfs on recent kernels); FAT and exFAT drives do not, and some network shares do
not. A file there simply has no tags. Archives and remote panels have none either.
