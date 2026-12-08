# PDF tools for Navigator

A Navigator plugin that merges PDF files, splits them into pages, extracts and rotates pages, and encrypts and decrypts
them, on the files selected in a panel. Its user's manual is
[navigator_plugin_pdftools/docs/en/README.md](navigator_plugin_pdftools/docs/en/README.md), F1's page under *Plugins*
once it is installed.

It uses pypdf, which Navigator already depends on for its viewer. It is **not** part of Navigator's own packages; users
install it from the plugin index:

```
nav plugin install pdftools
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/pdftools                      # Navigator with it loaded from here
python -m navml build navigator_plugin_pdftools        # after changing a .nml (run in plugins/pdftools, PYTHONPATH=.:../..)
nav plugin check plugins/pdftools                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/pdftools/tests  # its tests, on PDFs made with pypdf
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: six commands, one way of running them (`Manager.watch_job`, `hooks.asker`, `told_writes`) |
| `pdfops.py` | The operations over pypdf: every target worked out and asked about before any is written, each written to a temporary file and moved into place |
| `merge_dialog/`, `rotate_dialog/` | The two boxes that ask more than one line |
