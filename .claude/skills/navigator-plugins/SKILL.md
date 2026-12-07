---
name: navigator-plugins
description: Plugins and hooks -- navkit/hooks.py (HOOKS, declare, Hooks.on/before/after/fire, Call, Veto, Subscription, owners, phases), navml/hooks.py and navigator/lib/plugins/hooks.py (every hook declared and its payload), navigator/lib/plugins/__init__.py (Plugins.discover/register/start/stop, Host, the navigator.plugins entry-point group, plugins/ beside navigator.ini, navigator_plugins.NAME), the `[plugins]` section (`enabled`, `disabled`, read by `configured()` from `SETTINGS.extras`) and --no-plugins, main()'s load_plugins and Navigator.on_start/on_stop, where each hook is fired (copy/move/erase/mkdir/rename pipelines, Panel._apply, Desktop, Settings.save, SESSIONS), and the Host.register_* registries: navkit.commands extend/add_keys, settings.register_section, keybindings.register_table, desktop_state.register_kind, scheme.register_sheet, pages.register_root, menu items. Use when adding a hook point, a Host method, a registry, or anything a plugin needs from Navigator.
---

# Plugins and hooks

Not DN's: DOS Navigator had none. **Steps 1-3 of the plugin work are here**: the loader, the hook bus and the first
registries (commands, keys, settings sections, key tables, desktop-state kinds, stylesheets, help roots, menu items). The
domain registries (link protocols, archive readers, viewer modes, panel columns, popup contributions, Settings dialog
pages) are still hard-coded -- see *What is still closed* below.

## The contract with a plugin author

A plugin is a module or package with up to three optional functions: `register(host)` (before any screen -- subscribe,
add catalogues), `start(app)` (desktop up -- add menu items, commands, windows; sync or `async`) and `stop(app)` (first
on the way out, desktop still there). **A plugin with `.nml` ships its generated `*_nml.py` and `.pyi`**
(`python -m navml build`); Navigator never compiles markup at load time. Found in the `navigator.plugins` entry-point
group or in `plugins/` beside `navigator.ini` (`name.py` or `name/__init__.py`, imported as `navigator_plugins.name`).

## Rules

- **`[plugins]` is not a typed settings section** on purpose: a `Section` needs a `doc` and `title` per setting, each a
  `tr()` key that `tools/i18n.py check` wants translated in all 64 catalogues, and no dialog shows these. Unknown
  sections survive saves in `SETTINGS.extras`, so `plugins.configured()` reads `enabled`/`disabled` from there. Make it a
  real section (and translate it) with the settings registry, not before.
- **A plugin never stops Navigator**: every call into one (`import`, `register`, `start`, `stop`, a hook handler) is
  caught, written to `errors.log` and the plugin dropped (its hooks too, `Host.close`). Before the screen is up the
  problem is also printed; after, `Navigator._start_plugins` toasts it.
- **Hooks are declared** (`navkit.hooks.declare`, positional-only `name, doc`, so a payload key may be called `name`);
  subscribing to or firing an undeclared name raises `LookupError` with near matches. Declare in the layer that fires
  it: navml's in `navml/hooks.py`, Navigator's in `navigator/lib/plugins/hooks.py`, and **the module that fires a hook
  imports the declaring module** (`from ... import hooks as _hooks  # noqa: F401`) so the name exists with the caller.
  A test fails a hook with no doc or no payload.
- **`before` phase = `veto=True` only.** `await HOOKS.before(name, **data)` -> `Call`; `call.vetoed`, `.reason`, `.by`;
  handlers may change `call.data` and the caller **reads it back** (`request.sources = list(asked["sources"])`). A
  veto with a reason is shown by `Manager._refused` / the mkdir wrapper as a toast in the plugin's own words (no new
  `tr()` string, so no catalogue gap). **`after` phase**: `await HOOKS.after(...)` where the caller can wait,
  `HOOKS.fire(...)` where it cannot (effect, callback, thread).
- **Handlers run on the loop and outside reactive tracking** (`untracked()` in `Hooks._invoke`): a hook fired inside an
  effect (`Panel._apply` from `_rescan`) must not make that effect depend on what a plugin reads. `fire` from another
  thread is handed to `HOOKS.loop` (set in `Navigator.on_start`); `error_sink` is `errorlog.append`.
- **`before`/`after`/`fire`/`declare` take `name` positionally** (`/`), because `file.mkdir`'s payload has a `name`.
- **Undo's own re-runs do not fire the file hooks** (`record=False`): a guard plugin allowed the original.
- Tests: an autouse fixture (`_no_hook_subscribers`) clears subscribers, `HOOKS.loop` and the sink after every test.
  A test waiting for a file to exist must wait for the **`after` hook** when it asserts on it, or `NAVIGATOR_SLOW_THREADS`
  makes it fail.

## Registering (step 3): `Host` methods and the module functions under them

Every `Host.register_*` records its undo, so `Plugins.stop` (or a failed `register`/`start`) takes it all away; each
checks that the name is the plugin's own (`Host._named`: the slug -- its name with non-word characters as `_` -- or the
slug and `_NAME`).

| Host method | Registry | Notes |
|---|---|---|
| `register_command(cmd, async handler(app, command), enables=, refusal=, checks=)` | `navkit.commands.extend` / `EXTENSIONS` | Consulted by `commands.target` **only when no widget on the chain has the command's handler**, so it cannot take over a command Navigator runs. `target` answers with a `_Runner`; `run`, `checked` and `disabled_reason` know it. What the functions raise is reported (`HOOKS.report`) and means no / nothing / done. Menu items, keys and the palette find it like any command |
| `register_keys(cls, {key: cmd})` | `commands.add_keys` / `_ADDED` | **Fills free keys only** (`KeyTableError` otherwise); `key_table` applies `_ADDED` with `setdefault` after a class's own or overridden table, so a user's rebinding and `keybindings.ini` always win. Not in Options > Key bindings |
| `register_key_table(name, title, cls)` | `keybindings.register_table` / `TABLES` | `name` is `plugin_<slug>[_x]`, `cls` at the top of its module; applies that section of the file at once. `read()` stays silent about an unknown `plugin_*` section; **a plugin absent when the dialog saves loses its section** |
| `register_section(cls)` | `settings.register_section` / `SECTIONS` | rebinds the module's `SECTIONS`, `setattr`s `SETTINGS`, replays `SETTINGS.extras[name]`; `unregister_section` puts the values back into extras as text. Not in a setup dialog |
| `register_window_kind(name, cls, save, make)` | `desktop_state.register_kind` / `KINDS` | kind stored as `plugin:<plugin>:<name>`, state under `"plugin"` (must be JSON; checked with `json.dumps` when saved). `make(desktop, state)` returns an **unopened** window, may be `async`; `_plugin_window` opens it. Errors cost that window only. **`Navigator.on_stop` saves the desktop before stopping the plugins**, because stopping unregisters the kinds. A window of a plugin that is not loaded is dropped, and the next save does not bring it back |
| `register_stylesheet(name, Path or text)` | `scheme.register_sheet` / `PLUGIN_SHEETS` | loaded after the theme and before the user's palette, in `load_scheme` and `theme_sources` (Options > Colors). **Call it in `register`**: a scheme already made is not made again. A sheet that will not read or parse (`StylesheetError.filename` names it) is dropped into `SHEET_PROBLEMS` and `errors.log`, the rest load |
| `register_help(base)` | `pages.register_root` / `ROOTS` | pages named `plugin-<name>/...` read from `base/<lang>/...`, English the fallback; topic ids and screenshots work; the contents page does not list them |
| `add_menu_item/submenu/line(menu, ...)` | `MenuContainer.add_*` | removed again when the plugin goes; call from `start` (the menu exists) |
| `register_package(pkg)` | `navml.register` + `i18n.register_package` | step 1 |

There is deliberately **no window-by-name registry**: `app.shell.desktop.open(window)` already opens a plugin window, and
`register_window_kind`'s `make` covers restoring one.

## Where each hook fires

| Hook | Fired from |
|---|---|
| `file.copy` / `file.move` (veto) | `Copying._run_copy`, `record` only; a Synchronize request lists its pairs' sources and cannot change them |
| `file.erase` (veto) | `Erasing._run_erase`, `record` only |
| `file.mkdir` (veto) | `make_directory_in` (wrapper over `_make_directory_in`); a veto returns None, as a declined *As root* does |
| `file.rename` (veto) | `Renaming._rename_entry` and `multi_rename` (before), `_after_renames` (after) |
| `file.saved` | `Shell.on_file_saved` |
| `job.finished` | end of `Copying._watch_job` |
| `panel.directory_changed` | `Panel._apply`, only when the listing differs from the last (`where != previous`) |
| `panel.selection_changed` | `Panel._announce_selection`, an effect on `marked` |
| `settings.saved` | `Settings.save` |
| `drive.connected` / `drive.lost` | `SessionManager.connect` / `close` (threads: handed to the loop) |
| `window.opened` / `window.closed` | `Desktop.open` / `close_window` |

## What is still closed (later steps)

The Settings dialog's pages, `SCHEMES`/`FAMILIES`/the Link menu and connect dialog, archive readers, F3's dispatch,
panel columns and `DirEntry`, undo record types, popup menus (panel context menu, bookmarks box, F2 user menu), layered
`.ini` data (highlight/lsp/extensions/viewers).
