# Language servers for Navigator

A Navigator plugin that lets the editor talk to language servers -- `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server` and any other that speaks the Language Server Protocol over stdio. With *Editor >
Options > Language server* on, a text is opened on the server `lsp.ini` names for it: its problems are underlined
and marked beside the line numbers, and the server's answers about names are on *Editor > Language server* and the
right-click menu -- go to definition (`F12`), references, go back, symbol info, completion (`Ctrl+Space`),
parameter info, formatting, rename (`Shift+F6`) and code actions (`Alt+Enter`).

It was Navigator's own until 2026-12-11, and is built on nothing but the editor's extension API: an editor extension
that follows each text (`Host.register_editor_extension`), its problems the text's marks, every command run by the
editor (`register_widget_command`), the menus added in their old places, and `lsp.ini` kept beside
`navigator.ini` under its old name (`register_config_file`). Its user's manual is
[navigator_plugin_lsp/docs/en/README.md](navigator_plugin_lsp/docs/en/README.md), in every language Navigator's
Help has, F1's page under *Plugins* once it is installed.

It needs nothing but the servers themselves, which are not part of it: install the ones you want. It is **not**
part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install lsp
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/lsp                      # Navigator with it loaded from here
nav plugin check plugins/lsp                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/lsp/tests  # its tests, against tests/lsp_fake_server.py
```

After editing its `.nml`, in `plugins/lsp`: `PYTHONPATH=.:../.. ../../venv/bin/python -m navml build
navigator_plugin_lsp`.

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the extension, commands, keys, menus in their old places, `lsp.ini`, the settings |
| `protocol.py`, `client.py`, `servers.py` | The protocol by hand: framing, positions in the server's encoding, one client per command and project root |
| `config.py`, `lsp.ini` | `lsp.ini`: which server for which file, and its template |
| `sync.py` | One text open on a server: changes sent, problems kept in place as the text is edited |
| `requests.py` | Reading the server's answers: locations, hover, completions, signatures, edits, actions |
| `extension.py` | The editor extension: the per-text switch, opening and closing, marks |
| `problems.py`, `symbols.py`, `completing.py`, `refactoring.py` | The commands, as functions over the editor |
| `commands.py`, `settings.py`, `settings_page/` | The command classes (names kept), `[plugin_lsp]`, its Settings page |
