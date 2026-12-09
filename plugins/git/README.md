# Git for Navigator

A Navigator plugin bringing git to Navigator: each file's status and the branch in the panels, and PyCharm's git
tools -- the Log (branches, the commit graph, a commit's message,
files and diffs), the Commit window (stage, compare, roll back, commit and amend) and the Branches box (checkout, new
branch, merge, rename, delete). Its user's manual is [navigator_plugin_git/docs/en/README.md](navigator_plugin_git/docs/en/README.md),
F1's page under *Plugins* once it is installed.

It lives in Navigator's repository as the plugin system's large example and its proof. It is **not** part of Navigator's
own packages (PyPI, `.deb`, `.rpm`). Users install it from the plugin index:

```
nav plugin install git
```

or with Options > Plugins > *Catalogue*.

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/git                     # Navigator with it loaded from here
python -m navml build navigator_plugin_git       # after changing a .nml (run in plugins/git, PYTHONPATH=.:../..)
python -m navml extract lv navigator_plugin_git  # the Latvian catalogue, after changing a caption (same place)
nav plugin check plugins/git                     # what would keep it out of Navigator or the index
python -m pytest plugins/git/tests               # its tests, against real temporary repositories
```

The parts:

| Module | What it is |
|---|---|
| `repo.py` | The git command layer: every call `git -C ROOT ...` on a thread, git's output read into data. No widgets |
| `graph.py` | The commit graph: lanes from the parents, box-drawing cells a row |
| `log_window/`, `branch_tree/`, `commit_list/`, `file_list/` | The Log window and its three lists |
| `commit_window/` | The Commit window |
| `branches.py` | The Branches box and its actions |
| `git_diff.py` | Navigator's diff window fed from git |
| `settings.py`, `settings_page/` | `[plugin_git]` and its page of Options > Settings |
| `styles/git.nss` | Its windows' colours, from the theme's own variables |
| `locales/lv.toml`, `docs/` | Latvian, and the F1 pages |

## Releasing a version

Raise `version` in both `navigator_plugin_git/plugin.toml` and `pyproject.toml`, and merge. The plugin index's workflow
(`.github/workflows/plugin-index.yml`) builds the new version's wheel, publishes it at
`https://navigatorfm.org/plugins/wheels/`, and lists it in the index (`plugin-index/entries/git.toml`). A version is
built once and never again, so a change merged without raising the version is not published, and the workflow's report
says so.

## For other plugins

`navigator_plugin_git/api.py` lets another plugin add a way to write the commit message: `add_message_source(caption,
async suggest(window) -> str | None, owner=)` lists *caption* in the Commit window's *Git* menu, and what `suggest`
answers becomes the message (`window.set_message`). `window.repo.staged_diff(limit)` gives what is staged. The
assistant plugin's *Suggest message* is one. Plugins cannot declare that they need each other, so such a plugin imports
the module in a `try` and does without it when the git plugin is not there.
