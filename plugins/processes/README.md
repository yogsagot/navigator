# Processes for Navigator

A Navigator plugin for Utilities > Plugins > *Process list* and *System monitor*: the running processes in a window
(FAR Manager's process panel: sorted, filtered, shown as a tree, sent signals -- through Navigator's root helper's
`kill` when a process is another user's) and, beside it, each processor's load and clock, memory, swap, temperatures
and fans, all read from `/proc` and `/sys`. Both were Navigator's own until 2026-12-10. Its user's manual is
[navigator_plugin_processes/docs/en/README.md](navigator_plugin_processes/docs/en/README.md), in every language
Navigator's Help has.

It needs Linux's `/proc` (and `/sys` for the sensors); nothing to install. It is **not** part of Navigator's own
packages; users install it from the plugin index:

```
nav plugin install processes
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/processes                      # Navigator with it loaded from here
nav plugin check plugins/processes                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/processes/tests  # its tests
```

After editing its `.nml`, in `plugins/processes`: `PYTHONPATH=.:../.. ../../venv/bin/python -m navml build
navigator_plugin_processes`. Its Help pictures: `./venv/bin/python tools/screenshot.py --only process-list` (and
`system-monitor`), from `screenshots.py`.

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the two commands, three key tables, the settings page, the Utilities > Plugins items |
| `processes.py` | Reading `/proc`: processes, CPU sampling, the tree, signals |
| `process_list.py` | `ProcessList`, on Navigator's `ColumnList` |
| `process_window/` | The Process list window |
| `monitor.py` | Reading processors, memory and sensors |
| `monitor_window/`, `monitor_meters/` | The System monitor window and its meters |
| `settings.py`, `settings_page/` | `[plugin_processes]` and Options > Settings > Processes |
