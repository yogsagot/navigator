# Web share for Navigator

A Navigator plugin that shares the selected files on the local network for as long as its window is open: a temporary
web page at an address with a random token, shown as a QR code to scan with a phone. Optionally it takes files sent
back. Its user's manual is [navigator_plugin_share/docs/en/README.md](navigator_plugin_share/docs/en/README.md), F1's
page under *Plugins* once it is installed.

It uses segno for the QR code (the server is the standard library's). It is **not** part of Navigator's own packages;
users install it from the plugin index:

```
nav plugin install share
```

## Working on it

From Navigator's repository root, with its virtual environment (segno is in `requirements-dev.txt`):

```
nav --plugin-dev plugins/share                      # Navigator with it loaded from here
python -m navml build navigator_plugin_share        # after changing a .nml (run in plugins/share, PYTHONPATH=.:../..)
nav plugin check plugins/share                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/share/tests  # its tests, over real HTTP on 127.0.0.1
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `[plugin_share]`, the command, the `file.write` hook asked from the server's thread (`run_coroutine_threadsafe`) |
| `server.py` | The share: a `ThreadingHTTPServer` on its own thread, the token, the fixed set of what may be fetched, zips streamed, uploads |
| `qr.py` | segno's matrix as half-block rows |
| `share_window/` | The window: the code, the address and the counts; closing it stops the share |
| `styles/share.nss` | The QR code's fixed colours: a phone reads it only dark on light |
