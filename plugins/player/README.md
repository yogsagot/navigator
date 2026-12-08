# Player for Navigator

A Navigator plugin that plays music in the background with mpv: play or queue the panel's selection, and a queue
window with pause, next, seek and volume. Its user's manual is
[navigator_plugin_player/docs/en/README.md](navigator_plugin_player/docs/en/README.md), F1's page under *Plugins* once
it is installed.

It runs the `mpv` command (nothing to import). It is **not** part of Navigator's own packages; users install it from
the plugin index:

```
nav plugin install player
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/player                      # Navigator with it loaded from here
python -m navml build navigator_plugin_player        # after changing a .nml (run in plugins/player, PYTHONPATH=.:../..)
nav plugin check plugins/player                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/player/tests  # its tests, against tests/fake_mpv.py
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `[plugin_player]`, `Player` (the one mpv and its connection), commands, menus, the opener (`enter_plays`), the window kind |
| `mpv.py` | Starting `mpv --idle` detached, and the JSON IPC client: commands by `request_id`, observed properties kept, a reader thread |
| `player_window/` | The queue's window and its keys; `queue_list.py` is its list (Enter plays) |

`tests/fake_mpv.py` serves mpv's IPC protocol on the socket, keeps a playlist and logs every command. The client was
also run against mpv 0.37 itself.
