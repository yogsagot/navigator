# Snapshots for Navigator

A Navigator plugin for earlier versions of a directory or file from the file system's own snapshots: snapper and
Timeshift (Btrfs and rsync), ZFS, and a NetApp's `.snapshot`. *Previous versions*, *Compare with snapshot* (the
Synchronize window) and *Versions of this file*. Its user's manual is
[navigator_plugin_snapshots/docs/en/README.md](navigator_plugin_snapshots/docs/en/README.md), F1's page under
*Plugins* once it is installed.

It needs nothing installed (`zfs` is asked for ZFS snapshots' dates when it is there). It is **not** part of
Navigator's own packages; users install it from the plugin index:

```
nav plugin install snapshots
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/snapshots                      # Navigator with it loaded from here
nav plugin check plugins/snapshots                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/snapshots/tests  # its tests, over fake mounts and snapshot trees
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the three commands, the box of snapshots, the panels put side by side |
| `discover.py` | `/proc/self/mountinfo` read, and each kind's snapshots of a directory found; `live_path` back from a copy |

`discover.find(path, mountinfo=..., dates=...)` takes the mounts and ZFS's dates as parameters, so the tests build
snapshot trees under a temporary directory and describe them in a mountinfo text of their own.
