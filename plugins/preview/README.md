# Split preview for Navigator

A Navigator plugin for the editor's *Editor > Options > Split preview* (`Ctrl+Shift+P`, or *Split* on the bottom
frame): a Markdown or HTML text -- or any format F3's Markup view lays out as text, a plugin's included -- rendered on
the right of the text as F3 renders it, kept up with what is typed and following the text as it scrolls. It was
Navigator's own until 2026-12-11, and is built on nothing but the editor's extension API: a pane
(`Host.register_editor_pane`), a command the edit window runs (`register_widget_command`), a key, the menu item in
its old place and an item on the option strip (`add_editor_option`). A split saved before it became a plugin comes
back as its pane. Its user's manual is
[navigator_plugin_preview/docs/en/README.md](navigator_plugin_preview/docs/en/README.md), in every language
Navigator's Help has, F1's page under *Plugins* once it is installed.

It needs nothing. It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install preview
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/preview                      # Navigator with it loaded from here
nav plugin check plugins/preview                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/preview/tests  # its tests
```

Its Help pictures: `./venv/bin/python tools/screenshot.py --only editor-preview` (with `--language CODE` for each
translation), from `screenshots.py`.

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the pane, *Split preview*'s handler, key, menu item and option-strip item |
| `commands.py` | `SwitchPreview`, its name kept from when it was Navigator's |
| `preview_view.py` | `PreviewView`, a `LayoutView` that renders the editor's text on a thread and follows its first line |
