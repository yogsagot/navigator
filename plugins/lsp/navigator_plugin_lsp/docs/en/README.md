# Language servers

A language server is a program that understands one language -- Python, C, Rust, Go, TypeScript and others -- and
says what is wrong with a text while it is being written. With *Editor > Options > Language server* on, the editor
opens the text on the server for its kind of file, sends it what you type, and underlines what the server reports.
With *Line numbers* on, a mark beside the number shows the line: an error, a warning, or a note.

The server also knows the names in the text: where each is defined, where it is used, and what it is.

| Key | What it does |
|---|---|
| `Alt+Down` | Go to the next problem, round to the first; its message shows in passing |
| `Alt+Up` | Go to the one before |
| `F12` | Go to where the name at the cursor is defined, opening its file if it is another -- in a project (the *projects* plugin), in a tab of the project's window; several places are offered in a box |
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

The option is off for a new editor; *Language server* in *Options > Settings > Language server* turns it on for
every one. Which server runs for which file is `lsp.ini`, beside `navigator.ini`, which *Options > Language
servers file edit* opens:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Each section is a [file mask](../panels.md#file-masks); the first that matches the file chooses the server.
- `command` is the server's command line. Empty, or `none`, means no server for those files.
- `language` is the language's name as servers know it.
- `roots` names the files or folders that mark a project's top folder, looked for from the file's folder up. A
  server is started once for each project and shared by every file in it, and stopped a minute after its last file
  is closed.

The file lists the usual servers: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` and `jdtls`. They are not part of Navigator: install the ones you
want. One that is not installed is said once, when a file first asks for it. Only files on the disk are opened on
a server; a file on a remote drive or in an archive is edited as before.
