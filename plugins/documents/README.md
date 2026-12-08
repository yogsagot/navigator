# Documents for Navigator

A Navigator plugin that lets F3 read EPUB books, Word documents (`.docx`), OpenDocument text, spreadsheets and
presentations, FictionBook books (`.fb2`) and Jupyter notebooks (`.ipynb`), laid out in the viewer's *Markup view*.
Its user's manual is [navigator_plugin_documents/docs/en/README.md](navigator_plugin_documents/docs/en/README.md), F1's
page under *Plugins* once it is installed.

It needs nothing beyond the standard library. It is **not** part of Navigator's own packages; users install it from
the plugin index:

```
nav plugin install documents
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/documents                     # Navigator with it loaded from here
nav plugin check plugins/documents                     # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/documents/tests  # its tests
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: five `register_markup_format` calls, each renderer converting and handing the result to Navigator's HTML or Markdown renderer |
| `zipread.py` | Reading a zipped document's members under size limits, and XML without entities |
| `formats/epub.py`, `docx.py`, `odf.py`, `fb2.py` | Each format to HTML |
| `formats/ipynb.py` | A notebook to Markdown |

Every converter runs on the viewer's render thread and touches no widget. A document that will not convert renders as
a page giving the reason, never an exception in the viewer.
