# Cron for Navigator

A Navigator plugin that lists cron jobs (the user's crontab, `/etc/crontab`, `/etc/cron.d`) and systemd timers in one
window, the next to run first, laid out as Utilities > Plugins > Services; edits the user's crontab in Navigator's editor and
installs it on save; follows a timer's journal and starts its service now. Its user's manual is
[navigator_plugin_cron/docs/en/README.md](navigator_plugin_cron/docs/en/README.md), F1's page under *Plugins* once it
is installed.

It runs `crontab` and `systemctl`. It is **not** part of Navigator's own packages; users install it from the plugin
index:

```
nav plugin install cron
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/cron                      # Navigator with it loaded from here
python -m navml build navigator_plugin_cron        # after changing a .nml (run in plugins/cron, PYTHONPATH=.:../..)
nav plugin check plugins/cron                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/cron/tests  # its tests, against stand-ins for crontab and systemctl
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the command opening the window, and `file.saved` installing the user's crontab |
| `crontab.py` | Crontab lines read (user and system formats, `@` macros), and `next_run` |
| `sources.py` | Every scheduled thing as a `Row`: `crontab -l`, `/etc` (`ETC`, which tests replace), `systemctl list-timers --output=json` |
| `cron_list.py`, `cron_window/` | The window: a `ColumnList` as Services' list is, and its keys |
| `styles/cron.nss` | Services' window rules, renamed for this window |
