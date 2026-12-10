# FTP for Navigator

A Navigator plugin for `ftp://` and `ftps://`: an FTP server's files in a panel, through the standard library's `ftplib`, with a pool of connections, MLSD or LIST listings and one silent reconnect. It was Navigator's own until 2026-12-10. Its user's manual is
[navigator_plugin_ftp/docs/en/README.md](navigator_plugin_ftp/docs/en/README.md), F1's page under *Plugins* once it
is installed.

It needs nothing. It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install ftp
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/ftp                      # Navigator with it loaded from here
nav plugin check plugins/ftp                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/ftp/tests  # its tests (against pyftpdlib's server, run as a process: `requirements-dev.txt`)
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `ftp` and `ftps` registered, the second with Navigator's generic link manager read through a `sessions.LinkForm` (the TLS box choosing the scheme, unticked to start) |
| `drive.py` | `FtpDrive`: logging in, MLSD and LIST, the connection pool, reading and writing through it |
