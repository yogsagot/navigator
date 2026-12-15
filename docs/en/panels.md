# Panels

The file manager shows two panels side by side, each listing the files of one directory. One of them is active:
it has the cursor bar, and commands work on its files and usually offer the other panel's directory as the place
to put a result.

![A panel: directories first, then files with their sizes, and three lines about the file under the cursor](shots/panel.svg)

## Moving around

| Key | What it does |
|---|---|
| `Tab` | Switch to the other panel |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Move the cursor |
| `Enter` | Go into a directory or an archive, run a program, or open a file |
| `Backspace`, `Ctrl+PgUp` | Go to the parent directory |
| `Ctrl+\` | Go to the root directory |
| `Ctrl+R` | Read the directory again |
| `Alt+Backspace` | List the directories you have been in |
| `Alt+=` | Show the same directory in the other panel |
| `Ctrl+U` | Swap the two panels |

Typing letters writes on the command line under the panels; see [the command line](console.md).

A panel reads its directory again by itself when something changes in it.

## Views

`Ctrl+Y` goes through three views of a panel:

![A panel in the detailed view: the name, size, attributes and date of each file in columns](shots/panel-detailed.svg)

- *Simple*: names and sizes.
- *Detailed*: names with size, attributes, owner and date in columns. `Alt+K` chooses the columns.
- *List*: names alone, in several columns.

In the simple and detailed views `Left` and `Right` scroll long names. In the detailed view a click on a column's
title sorts by that column, and a second click reverses the order.

`Ctrl+H` shows or hides hidden files, and `Alt+I` shows or hides the lines under the listing. While hidden files are
not shown and nothing is selected, the selection's line counts what is hidden, such as *Hidden: 3 files, 2
directories*.

## Sorting

`Alt+B` chooses the order of a panel: by name, extension, size, time, attributes, owner or type, each in either
direction, or unsorted. Directories are listed before files.

## Tagging files

Commands work on the tagged files, or on the file under the cursor when none is tagged.

| Key | What it does |
|---|---|
| `Ins`, or `Space` with an empty command line | Tag or untag the file and move down |
| `Gray +` | Tag the files that match a mask |
| `Gray -` | Untag the files that match a mask |
| `Gray *` | Invert the tags |
| `Ctrl+A` | Tag everything |

With the mouse, the middle button tags a file, and dragging with it tags every file passed. `Shift` or `Ctrl`
with a left click tags from the cursor to the file clicked.

The lines under the listing say how many files are tagged and their total size.

## Quick search

`Ctrl+S` starts a search by name: type the first letters and the cursor goes to the first name that begins with
them. `Ctrl+S` again goes to the next one. `Esc` ends the search; any other key ends it and does what it normally
does, so `Enter` goes straight into the directory found.

## Copying through the clipboard

`Ctrl+C` copies the selection and `Ctrl+X` cuts it; `Ctrl+V` in another directory pastes the files there, asking
as [Copy and move](file-operations.md#copy-and-move) do. `Esc` forgets the files. These keys work on the panel
while the command line is empty.

## The other side

The side that is not active can show something else in the panel's place:

| Key | What it shows |
|---|---|
| `Ctrl+T` | A tree of directories |
| `Ctrl+Q` | A quick view of the file under the cursor |
| `Ctrl+L` | [Information](#the-information-panel) about the directory, the disk and the file under the cursor |

The same key puts the panel back. `Ctrl+F1` and `Ctrl+F2` hide the left and the right side, `Ctrl+P` hides the
side that is not active, and `Alt+Left` and `Alt+Right` move the divider between the sides.

`Alt+F12` switches to Miller columns: a row of narrow columns, one for each directory on the way, with a preview
of what is under the cursor.

![Miller columns: the src directory, the navkit directory inside it with widget.py under the cursor, and the start of widget.py's text](shots/miller.svg)

## The information panel

`Ctrl+L` puts information about the active panel in the other panel's place, and `Ctrl+L` again puts the panel
back. It follows the active panel as you move:

![The information panel: the directory and its totals, the file under the cursor with its type, size, times, attributes, owner and links, the disk's size, free space and label, and the memory](shots/info-panel.svg)

- the directory's name, and how many files it holds and their size;
- the file under the cursor: its type, size, times, attributes, owner, number of links and inode. A picture, a
  sound, a video, a PDF and a program get more: their size in pixels, length, streams, pages or the libraries a
  program needs. What a sound or a video gets needs FFmpeg's `ffprobe`;
- the file system the directory is on: its size, the free space, and its device or label. On a server, the server
  and how the connection is made; in an archive, the archive;
- the computer's memory, what programs may still use, and what Navigator itself takes;
- the directory's information file, `DirInfo` or `File_ID.DIZ`, when there is one.

When there is more than fits, `Tab` moves the keyboard into it to scroll it with the arrows, `PgUp` and `PgDn`;
the mouse wheel scrolls it too. The [Info panel](settings.md#info-panel) page of the settings chooses which lines
are shown.

## More than one file manager

`Ctrl+F3` opens another file manager window. See [Windows](windows.md) for moving between windows.

## File masks

Several boxes take a file mask. A mask is one or more patterns separated by `;`, where `*` stands for any text and
`?` for any one character. A pattern that starts with `-` excludes what it matches, and the last pattern that
matches a name decides: `*;-*.bak` is every file except backups.

## Panel options

`Alt+S`, or *Panel > Setup Panel*, sets how the active panel lists its files. The same choices for every new panel
are on the *Panel defaults* page of the [settings](settings.md#panel-defaults).

- *Sort by* chooses the order: by name, extension, size, time, attributes, owner or type, or unsorted. *Reverse
  order* turns it round.
- *Directory length* counts each directory's size and shows it.
- *Current file*, *Selected files*, *Totals* and *Free space* choose the lines shown under the listing.
- *Files highlight* colours files by their type.
- *Executable first* and *Archives first* list those files before the others.
- *File mask* limits the panel to the files that match a [mask](#file-masks).

## Filter

`Alt+Del`, or *Panel > Selection > Advanced filter*, chooses which files the panel shows by their extensions. The
box lists `*` and one mask for every extension found in the directory.

![The Filter box: one mask for each extension in the directory, two of them marked](shots/filter.svg)

- `Space` or `Ins` marks a mask and moves to the next. `+` marks all of them, `-` none, and `*` inverts the marks.
- *Show* makes the panel show the marked masks, or the one under the cursor when none is marked.
- *Hide* makes the panel leave them out.
- *Close* closes the box. It stays open after *Show* and *Hide*, so you can go on choosing.

Choosing `*` shows everything again.

## Find file

`Alt+F7`, or *File > Find*, searches for files by name and by what they contain.

![The Find File box: a file mask, the text to find, options and the scope](shots/find-file.svg)

- *File mask* is which names to look for. A plain word with no `*` and no dot finds every name that starts with it.
- *Text to find* limits the search to files that contain the text. Leave it empty to search by name alone.

### Options

- *Advanced search* also applies the limits set with the *Advanced* button.
- *Case sensitive* tells capital letters from small ones in the text.
- *Recursive search* looks in the subdirectories too.
- *Whole words* skips text that is part of a longer word.
- *Regular expression* reads the text as a regular expression, matched across lines.

### Scope

- *Entire disk* searches the whole disk the panel is on.
- *Current directory* searches the panel's directory.
- *All drives* searches every disk.

### The results

The files found are listed in the panel, titled *Find:* and the mask. You can view, edit, copy and delete them
there like any other files; the line under the panel says which directory each one is in. `Enter` on `..` goes
back to the directory you searched from.

### Advanced search

The *Advanced* button sets limits that apply while *Advanced search* is ticked:

- *Date is after* and *Date is before* limit the files by when they were changed. Dates are written
  year-month-day, such as `2026-01-31`.
- *Size is greater than* and *Size is less than* limit them by size.
- *Kind* limits them to executables, symbolic links, hidden files, read-only files, or broken links.

*Clear all* removes every limit.

### Replace in files

`Alt+Shift+F7` opens the same box with one more line, *Replace with*. It finds the files in the same way and
replaces the text in each of them.

## Make a list file

`Alt+L`, or *Panel > Make list file*, writes the names of the tagged files into a text file.

![The Make List File box: the list's name, an action for each file and two options](shots/make-list.svg)

- *File name* is the file to write. If it is already there, you are asked whether to replace it or add to its end.
- *Action*, when filled in, turns the list into a script: one line per file, with the file's name put into the
  text you give. Several lines per file are separated by `;`.
- *Store path names to list file* writes each file's whole path, not its name alone.
- *Autodetermine necessity of path names* writes a path only for a file that is not in the list file's own
  directory.

In an action, these stand for parts of each file's name:

| You write | It becomes |
|---|---|
| `!` | The name without its extension |
| `.!` | The extension, with its dot |
| `!\` | The file's directory, ending in `/` |
| `!/` | The file's directory, without the final `/` |
| `!!` | A `!` |

An action with none of these gets the file's name added at its end: `cp` becomes `cp name`.

## Select group

`Gray +` tags the files of the panel that match a [file mask](#file-masks), and `Gray -` untags them. They are
also *Select group* and *Unselect group* in the *Panel* menu.

![The Select box, with a file mask and the Except mask option](shots/select-group.svg)

*Except mask* turns the mask round: the files it does not match are tagged or untagged.

## Columns setup

`Alt+K`, or *Panel > Setup columns*, chooses what the detailed view shows beside each name: *Size*, *Attributes*,
*Links*, *Owner* and *Date*.

![The Columns Setup box, with Size and Date ticked](shots/columns-setup.svg)

- *OK* shows the columns that are ticked.
- *Brief* shows names alone.
- *Full* shows every column except *Links*.

The columns a new panel starts with are on the [Columns](settings.md#columns) page of the settings.

## Find duplicates

*Panel > Find duplicates* looks under the panel's directory for files with the same contents and lists them in the
panel, as a search does.

![The Find duplicates box: a file mask for pictures, a minimum size, and Search subdirectories ticked](shots/find-duplicates.svg)

- *File mask* chooses which files are compared.
- *Minimum size* leaves smaller files out.
- *Search subdirectories* looks in the directories below as well.

The groups that waste the most space come first, and the files of a group stay together whatever the panel is
sorted by. Nothing is tagged: tag the copies you do not want and erase them with `F8`. Symbolic links are passed
over, and two hard-linked names of one file do not count as duplicates.

## Panelize command

`Alt+Y`, or *Panel > Panelize command*, runs a shell command in the panel's directory and lists the files it
prints, one file name a line, as the panel's listing. It is for commands that answer "which files?":

![The Panelize command box with git ls-files --modified typed in](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

A command line that starts with `|` does the same without the box.

## History of directories

`Alt+BkSp`, or *Panel > History of directories*, lists the directories the panels have been to, the last first.
*Go to* opens the one under the cursor in the active panel, and *Delete record* removes it from the list.

![The Directories History box: seven directories, the last visited first, and the Go to, Delete record and Cancel buttons](shots/directory-history.svg)

## Remembering a directory

*Panel > Remember for this directory* keeps the sort order, the view and the file mask the panel shows now, and
uses them whenever a panel is in that directory. *Also for its subdirectories* shows every directory below the
same way, unless one is remembered for itself.

*Remembered directory list* shows the remembered directories. `Enter` goes to one, and `Del` forgets it.
