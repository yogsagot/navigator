# Vaults for Navigator

A Navigator plugin that opens gocryptfs, CryFS and VeraCrypt vaults in a panel with their password, and locks them
again. Its user's manual is [navigator_plugin_vaults/docs/en/README.md](navigator_plugin_vaults/docs/en/README.md),
F1's page under *Plugins* once it is installed.

It runs `gocryptfs`, `cryfs` or `veracrypt`. It is **not** part of Navigator's own packages; users install it from
the plugin index:

```
nav plugin install vaults
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/vaults                      # Navigator with it loaded from here
nav plugin check plugins/vaults                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/vaults/tests  # its tests, against stand-ins for the tools
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `[plugin_vaults]`, the opener (`Host.register_opener`), commands, places, opening and locking |
| `tools.py` | Recognising a vault; mounting with the password on stdin only (never argv or the environment); unmounting |
| `state.py` | The vaults opened, in the plugin's cache, so a killed session's are tidied at the next start |

The tests stand in for every tool with `tests/fake_tool.py`, which checks that the password came on stdin and logs
each command line, so a test can see it never held the password.
