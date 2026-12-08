# HTTP directories for Navigator

A Navigator plugin that opens web servers' directory listings (`http://`, `https://`) as a read-only drive: browse
them in a panel, view files with F3 (in `Range` requests where the server takes them) and copy them out with F5. Its
user's manual is [navigator_plugin_httpindex/docs/en/README.md](navigator_plugin_httpindex/docs/en/README.md), F1's
page under *Plugins* once it is installed.

It needs nothing beyond the standard library. It is **not** part of Navigator's own packages; users install it from
the plugin index:

```
nav plugin install httpindex
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/httpindex                      # Navigator with it loaded from here
nav plugin check plugins/httpindex                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/httpindex/tests  # its tests, against a real local server
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `http` and `https` registered as schemes, the *HTTP directory...* box |
| `drive.py` | `HttpIndexDrive`: listings, `HEAD` for exact facts, reading whole and in ranges, Basic authentication, `connect()` |
| `parse.py` | A listing page read into names, directories, sizes and times |

`tests/data/` holds listing pages as Apache, nginx and lighttpd write them; `tests/conftest.py` serves a temporary
directory with Python's `http.server`, taught `Range` and a password.
