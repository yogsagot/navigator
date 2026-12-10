# Projects for Navigator

A Navigator plugin for File > *Projects*: a folder -- on the disk or anywhere a panel reaches -- opened as a project,
in an editor window with the folder's tree on the left and a tab for each open file above the text. Each project's
tabs, their places, the tree's width and its open branches are kept between sessions; *List...* and the menu's last
five reopen one as it was left. It was Navigator's own until 2026-12-10 and keeps its place in the File menu. Its
user's manual is [navigator_plugin_projects/docs/en/README.md](navigator_plugin_projects/docs/en/README.md), in every
language Navigator's Help has.

It needs nothing beyond Navigator. It is **not** part of Navigator's own packages; users install it from the plugin
index:

```
nav plugin install projects
```

On its first start it copies the projects Navigator itself recorded before the move (its `projects` table) into its
own, once.

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/projects                      # Navigator with it loaded from here
nav plugin check plugins/projects                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/projects/tests  # its tests
```

After editing its `.nml`, in `plugins/projects`: `PYTHONPATH=.:../.. ../../venv/bin/python -m navml build
navigator_plugin_projects`. Its Help picture: `./venv/bin/python tools/screenshot.py --only project`, from
`screenshots.py`.

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the commands, File > Projects in its place, two key tables, the window kind, `history.cleared` |
| `projects.py` | The record: what a window was left as, the menu's recent entries, opening a project |
| `project/` | The `Project` model (`plugin_projects_project`) |
| `project_window/` | The window: an `EditWindow` with the tree, a divider and the tabs over one swapped `FileEditor` |
| `project_tree/` | The folder's tree |
| `commands.py` | `OpenProject`, `OpenRecentProject`, `ProjectList`, `ProjectFocus` |
