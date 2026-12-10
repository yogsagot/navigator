# Services for Navigator

A Navigator plugin for Utilities > Plugins > *Services*: the system's services in a window -- started, stopped,
restarted, enabled, disabled, masked; their journal or log followed in the viewer (F3); their unit file or settings
edited (F4) -- through systemd, OpenRC, runit or SysVinit. It was Navigator's own until 2026-12-10. Its user's
manual is [navigator_plugin_services/docs/en/README.md](navigator_plugin_services/docs/en/README.md), in every
language Navigator's Help has.

What a user may not do is offered *As root*. **No code of this plugin runs as root**: Navigator's root helper does
those steps with its own copy of the backends' root half (`navigator/lib/system/rootservices/` in Navigator), which
the plugin asks for by name. Keep the two in step by hand.

It needs one of the service managers it speaks. It is **not** part of Navigator's own packages; users install it
from the plugin index:

```
nav plugin install services
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/services                      # Navigator with it loaded from here
nav plugin check plugins/services                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/services/tests  # its tests; no real service manager is ever run
```

The tests' conftest refuses any real `systemctl`, `journalctl`, `rc-service`, `sv`... (a real one would ask the
desktop for a password); the root helper's ops are Navigator's own tests, `tests/test_rootservices.py`.

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the command, two key tables, the settings page, the Utilities > Plugins item |
| `services/` | The `Backend` interface (`common.py`) and systemd, OpenRC, runit and SysVinit |
| `service_list/`, `service_window/` | The window, its list, and F3's journal/log viewer (`journal_window.py`) |
| `settings.py`, `settings_page/` | `[plugin_services]` and Options > Settings > Services |
