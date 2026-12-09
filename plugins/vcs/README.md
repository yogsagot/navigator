# Version control for Navigator

A Navigator plugin that shows Mercurial, Subversion and Jujutsu status letters in the panels, in the git plugin's letters and
colours. Its user's manual is [navigator_plugin_vcs/docs/en/README.md](navigator_plugin_vcs/docs/en/README.md), F1's
page under *Plugins* once it is installed.

It runs `hg`, `svn` or `jj` itself. It is **not** part of Navigator's own packages; users install it from the plugin
index:

```
nav plugin install vcs
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/vcs                      # Navigator with it loaded from here
nav plugin check plugins/vcs                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/vcs/tests  # its tests, against a stand-in for the three tools
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: `[plugin_vcs]`, the annotator (which only asks), the decoration (which only looks), `file.saved` |
| `backends.py` | Each tool's command and its output read into root-relative paths and letters |
| `marks.py` | Finding the working copy's root; a directory's entries marked, sub-directories by `PRIORITY` |
| `refresher.py` | The plugin's one reading thread: requests coalesced, `MARKS` replaced whole, the panels repainted |

The panel's scan thread never runs a tool: it finds the root (a few `stat`s) and queues the directory.
