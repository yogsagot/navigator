# API client for Navigator

A Navigator plugin for sending HTTP requests and reading what comes back, as Postman and Bruno do -- keeping them as
Bruno does: a collection is a folder with `bruno.json`, each request a `.bru` text file, so collections are browsed in
a panel, kept in git, and opened in Bruno too. Requests are edited and sent in a window of their own (`Enter` on a
`.bru` file) with environments and `{{variables}}`, secrets in the desktop's keyring, Basic, Bearer, API key and OAuth2
client-credentials auth, and a history of what was sent; Postman v2.1 collections, OpenAPI 3 documents and `curl`
commands are imported, and a request is copied as `curl`. Its user's manual is
[navigator_plugin_api/docs/en/README.md](navigator_plugin_api/docs/en/README.md), F1's page under *Plugins* once it is
installed.

It needs [httpx](https://www.python-httpx.org/), installed with it. It is **not** part of Navigator's own packages; users
install it from the plugin index:

```
nav plugin install api
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/api                      # Navigator with it loaded from here
nav plugin check plugins/api                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/api/tests  # its tests, against a server they start themselves
```

After editing its `.nml`, in `plugins/api`: `PYTHONPATH=.:../.. ../../venv/bin/python -m navml build
navigator_plugin_api`. Its Help picture: `./venv/bin/python tools/screenshot.py --only api-request`, from
`screenshots.py`.

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: settings, `Enter` on `.bru`, the menu, the commands, the panel column, the window kind |
| `bru.py` | Bruno's `.bru` language, read and written back byte for byte where unchanged |
| `request.py`, `collection.py` | A request, and a collection on the disk: inherited headers and auth, environments, `.env` |
| `variables.py` | `{{name}}` filled in, in Bruno's order |
| `send.py`, `auth.py`, `secrets.py` | A request prepared and sent with httpx on a thread; auth; secrets in the keyring |
| `history.py`, `history_entry/` | What was sent, in Navigator's database |
| `curl.py`, `importers/` | `curl` both ways; Postman v2.1 and OpenAPI 3 made collections |
| `environments.py`, `panel.py`, `responses.py`, `windows.py` | Environments as edited, the panel's column and menu, a response's name, windows opened |
| `request_window/`, `history_window/`, `environments_dialog/`, `entry_pane/`, `entry_dialog/`, `settings_page/` | The windows and boxes |
