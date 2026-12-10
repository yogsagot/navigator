# rclone for Navigator

A Navigator plugin for `rclone://REMOTE/path`: any remote `rclone config` has set up -- Google Drive, OneDrive, Dropbox and some seventy more -- in a panel, through one `rclone rcd` a connection spoken to over its remote-control API. It was Navigator's own until 2026-12-10. Its user's manual is
[navigator_plugin_rclone/docs/en/README.md](navigator_plugin_rclone/docs/en/README.md), F1's page under *Plugins* once it
is installed.

It needs the `rclone` command. It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install rclone
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/rclone                      # Navigator with it loaded from here
nav plugin check plugins/rclone                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/rclone/tests  # its tests (against `fake_rclone.py`, a stand-in `rclone`; a real one is tried when installed)
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `rclone` registered with a live list of the remotes and Navigator's generic link manager read through a `sessions.LinkForm` (the remote's name the whole host line, *Configure...* as its `button`, the encrypted configuration's password question) |
| `drive.py` | `RcloneDrive`: the daemon on a private socket (or TCP with a password for an old rclone), listing, ranged reads, uploads, what a remote refuses |
