# Backups for Navigator

A Navigator plugin that opens restic and borg repositories as read-only panels: snapshots (archives) as
directories, F3 to view a file as it was, F5 to copy files out. Its user's manual is
[navigator_plugin_backups/docs/en/README.md](navigator_plugin_backups/docs/en/README.md), F1's page under *Plugins*
once it is installed.

It runs `restic` or `borg` (1.x) for every step. It is **not** part of Navigator's own packages; users install it
from the plugin index:

```
nav plugin install backups
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/backups                      # Navigator with it loaded from here
nav plugin check plugins/backups                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/backups/tests  # its tests
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the `restic` and `borg` schemes, their *Link* entries, *Open as backup repository* |
| `drive.py` | `BackupDrive`: what both share -- the root of snapshots, listing, stat, reading a file from the tool's output, the password in the environment |
| `restic.py`, `borg.py` | Each tool's commands and output, its failures, and the scheme module's `available()`/`connect()` |
| `connecting.py` | Connecting, the same for both: a refused password turned into `NeedPassword` |
| `timefmt.py` | The tools' times |

The repository is the site's host, kept as written and percent-encoded in a URL (`restic://sftp%3Aann%40nas%3A%2Fsrv%2Frestic/`).
The tests stand in for the tools with `tests/fake_restic.py` and `tests/fake_borg.py` on `PATH`; one runs the real
restic when it is installed.
