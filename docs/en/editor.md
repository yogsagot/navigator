# The editor

`F4` opens the file under the cursor in the editor. Every command is also in the *Editor* menu, which is on the
menu bar while an editor is open.

![The editor on a Python file: the text coloured, and the line, column, line ending and encoding on the bottom frame](shots/editor.svg)

## Keys

| Key | What it does |
|---|---|
| `F2` | Save |
| `Shift+F2` | Save under another name |
| `Ctrl+F4` | Close the editor; it asks first if the text was changed |
| `Alt+Backspace` | Undo |
| `Alt+Shift+Backspace` | Redo |
| `Ctrl+Y` | Delete the line |
| `Ctrl+Backspace` | Delete the word to the left |
| `Ctrl+N` | Insert a line |
| `F7`, `Ctrl+F7` | [Find and replace](#find-and-replace) |
| `Alt+G` | [Go to a line](#go-to-a-line) |
| `Alt+PgUp` | List the files edited before |

## Opening a file

| Key or entry | What it opens |
|---|---|
| `F4` | The file under the cursor |
| `Alt+F4`, `Ctrl+K`, *File > Edit > Alternate edit* | The file under the cursor in the other editor: see below |
| `Shift+F4`, *File > Edit > Edit new file* | A file you name in a [file box](dialogs.md#choosing-a-file). A name that is not there yet is made when you save |
| *File > Edit > Open...* | A file you choose in a file box, with no file manager needed. A name that is not there yet is made when you save |
| `Alt+PgUp` | A file from the list of files edited before |

`F4` uses Navigator's editor, and *Alternate edit* another program: the one `editors.ini` names for the file
([file associations](user-menu.md#file-associations)), else a list of the editors installed in the terminal, such
as `vim` or `nano`, the one you choose running in a window of its own. With *Internal editor* unticked on the
[System](settings.md#system) page of the settings the two keys change places: `F4` runs `editors.ini`'s program,
else `$EDITOR`, and *Alternate edit* uses Navigator's editor. `Ctrl+K` is there because many window managers close
the terminal on `Alt+F4`.

`F4` on a directory opens its [file attributes](file-operations.md#file-attributes).

A file that was edited before opens where you left it.

## Blocks and the clipboard

Hold `Shift` while moving the cursor, or drag with the mouse, to mark a block.

| Key | What it does |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Copy the block |
| `Shift+Del`, `Ctrl+X` | Cut the block |
| `Shift+Ins`, `Ctrl+V` | Paste |
| `Ctrl+Del` | Delete the block |
| `Alt+Shift+I`, `Alt+Shift+O` | Indent and unindent the block |
| `Alt+Shift+U`, `Alt+Shift+L` | Make the block upper case, lower case |
| `Alt+T` | Sort the block's lines |
| `Alt+H` | Hide or show the block |

[Copy and paste](clipboard.md) explains which of the copy and paste keys work in which terminal.

The *Options* submenu switches this window's behaviour, such as automatic indenting, line numbers and syntax
highlighting. What a new editor starts with is set on the [Editor/Viewer](settings.md#editorviewer) page of the
settings.

## Find and replace

`F7` finds text and `Ctrl+F7` replaces it. `Shift+F7` repeats the last search, replacement included.

The box opens with a guess at what you are looking for: the marked text if it is on one line, else the word under
the cursor.

![The editor's Replace box: the text to find, the new text, options, direction, scope and origin](shots/editor-replace.svg)

- *Text to find* is the text to look for. `Down` on the line opens the history of earlier searches.
- *New text*, when replacing, is what to put in its place.

### Options

- *Case sensitive* tells capital letters from small ones.
- *Whole words only* skips a match that is part of a longer word.
- *Prompt on replace* asks before each replacement: *Yes*, *No*, *All* for this and every later one, or *Cancel*.

### Where to look

- *Direction*: *Forward* towards the end of the text, or *Backward* towards its start.
- *Scope*: *Global* searches the whole text, *Selected text* only the marked block.
- *Origin*: *Entire scope* starts at the beginning of the scope, *From cursor* at the cursor.

### Replacing

*OK* replaces the first match. *Change all* replaces every one, and says how many were replaced. Each replacement
can be undone on its own.

### The find bar

`Ctrl+F` and `Ctrl+R` open a bar inside the editor window instead of a box. It finds as you type, lights every match
on the screen, and can search by regular expression.

## Go to a line

![The Goto Line box with 120, the number typed last, in its line](shots/go-to-line.svg)

`Alt+G` asks for a line number and puts the cursor on that line. Lines are counted from 1. The box opens with the
number you typed last.

## Margins

![The Format Margins box: the left margin 0, the right margin 72 and the paragraph indent 4](shots/margins.svg)

*Editor > Paragraph > Margins* sets the three numbers that paragraph formatting works between. They apply to this
editor window only; the starting values come from the editor setup.

- *Left margin* is the column every line starts at.
- *Right margin* is the last column a line may reach.
- *Paragraph* is the column the first line of a paragraph starts at.

To format a paragraph, mark it as a block and press `Alt+J` to justify it, `Alt+L` to set it against the left
margin, `Alt+R` against the right, or `Alt+C` to centre it. The whole block is treated as one paragraph.

## Syntax highlighting

The editor and the viewer colour the text of a program, a web page, a configuration file and many others by what
each part is. Which colouring a file gets is decided by its name, in `highlight.ini`, and for a script with no
known ending by its first line, such as `#!/bin/sh`: *Options > Highlight file edit* opens that file in the editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Each section is a [file mask](panels.md#file-masks). The first section that matches the file and names a
  `lexer` chooses the language; a file no section takes is left to Pygments to guess.
- `lexer` names the language, as Pygments names it (`python3 -m pygments -L lexers` lists them). `none` colours
  nothing; `auto` lets Pygments guess from the name and the contents.
- A section may also set the editor's options for those files, under the names they have in `navigator.ini`'s
  `[editor]` section: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` and others. Each comes from the first matching section that sets it. The file's own comments list
  them all. A file edited before keeps the options it was left with.

For one window, *Editor > File type* (`Ctrl+Shift+H`) chooses another language, and *Editor > Options > Syntax
highlight* turns colouring off and on. The colours are the theme's.

## Split preview

*Editor > Options > Split preview* (`Ctrl+Shift+P`, or `‖` on the bottom frame) shows a Markdown or HTML file rendered on the right of its text,
as `F3`'s [markup view](viewer.md#what-it-shows-specially) shows it, and keeps it up with what you type. The rendered side follows the text:
its top is the part the text's first line on screen is in. Drag the line between the two to make either side wider; a
double click splits them evenly again. The entry is greyed for other files. A file opens again with the split as you
left it.

![The editor on a Markdown file: the text on the left, the same notes rendered on the right](shots/editor-preview.svg)

## Language servers

A language server is a program that understands one language -- Python, C, Rust, Go, TypeScript and others -- and
says what is wrong with a text while it is being written. With *Editor > Options > Language server* on, the editor
opens the text on the server for its kind of file, sends it what you type, and underlines what the server reports.
With *Line numbers* on, a mark beside the number shows the line: an error, a warning, or a note.

The server also knows the names in the text: where each is defined, where it is used, and what it is.

| Key | What it does |
|---|---|
| `Alt+Down` | Go to the next problem, round to the first; its message shows in passing |
| `Alt+Up` | Go to the one before |
| `F12` | Go to where the name at the cursor is defined, opening its file if it is another -- in a project, in a tab of the project's window; several places are offered in a box |
| `Shift+F12` | Every place the name at the cursor is used, in a box; choose one to go to it |
| `Ctrl+Alt+Left` | Go back to where the last `F12` or reference was taken from; again for the one before |
| `Ctrl+Shift+I` | What the server says about the name at the cursor -- its type, its documentation -- beside it, until the next key |
| `Ctrl+Space` | The names that can go at the cursor, in a box under it; typing narrows the list, `Enter` puts the chosen one in place of the name begun. A single one goes in at once |
| `Ctrl+Shift+Space` | The call the cursor is in: its parameters, the one being typed set apart |
| `Ctrl+Alt+L` | Lay the text out as the server does: indents, blanks, line breaks. With a block marked, only its lines, if the server can |
| `Shift+F6` | Rename the name at the cursor: it asks for the new name, then changes it everywhere it is used |
| `Alt+Enter` | What the server offers to do here -- fix the problem under the cursor, tidy the imports -- in a box; choose one to do it |

What these change is changed in the editor, never straight on the disk: a file the change reaches that is not open
is opened in a window of its own, the text changed and left unsaved, so you can look at it and save it -- or undo
it there, one step for each file. A completion that needs an import brings it too, in the same undo step.

Some of it comes by itself as you type: after a `.` the box of names opens, and after a `(` the call's parameters
show beside the cursor and follow you from one to the next as you type the commas -- which characters do this is
the server's choice.

All of them are on *Editor > Language server* and, with a right click in the text, on *Language server tools*,
with *Problems...* (`Ctrl+Alt+P`), which lists every problem in a box to choose one from. Resting the mouse on an underlined word shows its message too. `Ctrl+Shift+I` and
`Ctrl+Shift+Space` reach Navigator only in a terminal that speaks the kitty keyboard protocol; elsewhere use the
menu.

The option is off for a new editor; *Language server* in *Options > Configuration > Editor/Viewer* turns it on for
every one. Which server runs for which file is `lsp.ini`, beside `navigator.ini`, which *Options > Language
servers file edit* opens:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Each section is a [file mask](panels.md#file-masks); the first that matches the file chooses the server.
- `command` is the server's command line. Empty, or `none`, means no server for those files.
- `language` is the language's name as servers know it.
- `roots` names the files or folders that mark a project's top folder, looked for from the file's folder up. A
  server is started once for each project and shared by every file in it, and stopped a minute after its last file
  is closed.

The file lists the usual servers: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` and `jdtls`. They are not part of Navigator: install the ones you
want. One that is not installed is said once, when a file first asks for it. Only files on the disk are opened on
a server; a file on a remote drive or in an archive is edited as before.

## Projects

![A project: its folder's tree on the left, two files in tabs, and the second one's text](shots/project.svg)

*File > Projects > Open...* chooses a folder from a [tree](trees.md#change-directory) and opens it as a
project: an editor window with the folder's files in a tree on the left and a tab for each open file above the text.
The folder can be on the disk or anywhere a panel reaches, such as an SFTP server, an archive or a container; a file
from another drive is fetched and put back when you save it, as `F4` does there.

| Key or mouse | What it does |
|---|---|
| `Enter` or a double click on a file in the tree | Open it in a tab, or bring its tab forward |
| `Enter` on a directory, `+`, `-` | Open or close the branch |
| `Alt+F1` | Move between the tree and the text |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | The next tab, the one before |
| A click on a tab | Show its file |
| A click on a tab's `×` | Close it; it asks first if the text was changed |
| Dragging a tab | Move it along the strip |
| A right click on a tab | *Close*, *Close all*, *Close all but this* |
| Dragging the line between the tree and the text | Make the tree wider or narrower; a double click puts it back |
| `Ctrl+R`, `Ctrl+H` in the tree | Read the tree again; show or hide dot-files |

Every tab keeps its own cursor, block, markers and undo, and `F2`, find and the *Editor* menu work on the tab shown.
`Ctrl+F2` saves every changed tab. Closing the window asks about each changed file in turn.

*File > Projects > List...* lists the projects opened before, newest first, as the list of files edited before
does (`Space` pins one, `Delete` forgets it). A project opens again as you left it: its tabs, the one shown, each
file's place, the tree's width and its open branches. The last five projects opened are also listed at the end of the *Projects* menu itself, numbered `1` to `5`.
