# Writing a Navigator plugin

A plugin is Python code that Navigator loads at start. It can add commands, menu items and keys, windows and settings,
watch or refuse what the file manager does, and teach it new connections, archive formats, viewers and panel
columns. [`examples/plugins/protect`](examples/plugins/protect/__init__.py) is a small working one that uses most of what
follows; its test, `tests/test_example_plugin.py`, keeps it working.

Plugins are not part of DOS Navigator, which had none.

## Where Navigator finds plugins

- **Installed packages** that name an entry point in the `navigator.plugins` group:

  ```toml
  [project.entry-points."navigator.plugins"]
  protect = "navigator_protect"
  ```

- **The `plugins/` directory** beside `navigator.ini` (`~/.config/navigator/plugins/`): each `name.py`, or each
  `name/` with an `__init__.py`. It is imported as `navigator_plugins.name`, so a package's relative imports work.

`nav --no-plugins` starts without any plugin. In `navigator.ini`, `enabled = no` under a `[plugins]` section does the
same, and `disabled = name, name` leaves particular plugins out:

```ini
[plugins]
disabled = protect
```

**A plugin never stops Navigator.** If it fails to import, or raises in one of its functions or a hook handler, the error
goes to `errors.log` beside the database. Before the screen is up the problem is also printed; once the screen is up it
is shown in a toast. The plugin is then left out, with everything it registered.

## The three functions

A plugin module may define any of these three functions:

```python
def register(host):        # at start, before any screen: subscribe, register
    ...

def start(app):            # the desktop is up: add menu items, open windows (may be async)
    ...

def stop(app):             # on the way out, the desktop still there (may be async)
    ...
```

`host` is the plugin's own `navigator.lib.plugins.Host`. **Everything registered through the host is taken away again
when the plugin stops or fails**, so `stop` only has to undo what the plugin did by other means. An `async` `start` or
`stop` is given 10 seconds.

`app` is the running `Navigator`:

- `app.shell` is the screen, and `app.shell.desktop` holds the windows;
- `app.shell.menu` is the menu bar, with `app.shell.menu.file`, `.utilities` and the other menus;
- `app.manager` is the first file manager, with its `.left`, `.right` and `.active_panel`.

## Rules the code has to keep

Navigator is one asyncio loop, so these come from how it is built:

- **Never block the loop.** Anything that can wait on a disk or the network runs on a thread (`asyncio.to_thread`). A
  thread never touches widgets or reactive state.
- **A handler starts a dialog; it does not wait for one.** Use `app.shell.spawn(Dialog(...).execute(app))`.
  Awaiting a dialog inside a command handler holds up the frame loop.
- **Every event handler and command handler is `async def`.**
- **Import widgets by their own module, never from `navigator.__main__`**, which would load a second copy of every
  class.
- **A plugin with `.nml` markup ships the generated files.** Build them with `python -m navml build <package>`, which
  writes `*_nml.py` and `.pyi`, and check them with `--check`. Navigator never compiles markup when it loads a plugin.
  Call `host.register_package("your.package")` in `register` so its components and its `locales/*.toml` catalogues
  are found.
- **Text the user reads is translated by the plugin**: ship catalogues and call `navkit.i18n.tr`.

## Hooks: watch or refuse what happens

```python
def register(host):
    host.on("file.erase", refuse_protected, phase="before")   # may refuse or change the payload
    host.on("panel.directory_changed", follow)                # told afterwards ("after" is the default)

def refuse_protected(call):
    if any(source.name.endswith(".keep") for source in call["sources"]):
        call.veto("Protected")          # Navigator does not go on, and shows the reason in a toast
```

A handler is `fn(call)`, plain or `async def`, and runs on the loop. `call["key"]` reads the payload. A `before`
handler may also change `call.data`, and Navigator uses what it finds there. A handler that raises is logged and the
other handlers still run. The `before` phase exists only for hooks that can be refused (marked *veto* below).

| Hook | When | Payload |
|---|---|---|
| `file.copy`, `file.move` *(veto)* | a copy or move, once its dialog was answered | `sources`, `target`, `panel`; after: `done`, `stopped` |
| `file.erase` *(veto)* | an erase or a move to the Trash | `sources`, `trash`; after: `done` |
| `file.mkdir` *(veto)* | a directory made | `base`, `name`; after: `made` |
| `file.rename` *(veto)* | F6 on one file, Alt+A | `pairs`: `(directory, old, new)` |
| `file.saved` | a file Navigator wrote (the editor, a rename...) | `path` |
| `job.finished` | a copy, move, erase or rename job ended | `title`, `subject`, `stopped`, `failed` |
| `panel.directory_changed` | a panel came to a directory | `panel`, `location`, `previous`, `error` |
| `panel.selection_changed` | the tagged files changed | `panel`, `marked` |
| `window.opened`, `window.closed` | a window put on or taken off the desktop | `window`, `desktop` |
| `settings.saved` | a section of `navigator.ini` written | `section` |
| `drive.connected`, `drive.lost` | a connection opened or ended | `site`; lost: `why` |

The full descriptions are in `navigator/lib/plugins/hooks.py` and `navml/hooks.py`. A name that is not declared there
raises an error as soon as the plugin uses it.

Navigator's reactive state can also be followed directly: `navkit.reactive.effect(panel, fn)` re-runs `fn` whenever
what it read changes. This works for `panel.location`, `panel.marked`, `app.manager.active_panel` and
`SETTINGS.<section>.<key>`. An effect on a widget is discarded when the widget is taken off the screen.

## What the host registers

### Commands, keys and menus

| Method | What it does |
|---|---|
| `register_command(Command, async handler(app, command), enables=, refusal=, checks=)` | Runs a command that no widget handles. Menu items, keys and the command palette (`Alt+Shift+P`) find it like any other command. `enables(app, command)`, `refusal(...)` and `checks(...)` grey it out, explain why, and tick it |
| `register_keys(WidgetClass, {"ctrl+shift+k": Command})` | Binds keys that are still free on a class (the application, `Manager`, `FileEditor`...). The user's own bindings always win |
| `register_key_table("plugin_<name>", title, WidgetClass)` | Lists the class's own `keys` under Options > Key bindings, where the user can change them |
| `add_menu_item(menu, caption, Command, key, before=, after=)`, `add_menu_submenu`, `add_menu_line` | Adds to `app.shell.menu.file` and the other menus; the entries are removed again when the plugin stops. Call these from `start` |
| `contribute_context_menu(WidgetClass, add(widget, menu))` | Adds entries to every right-click menu of a class (`Panel`, `FileEditor`, `FileViewer`...) after the widget has built its own. A command may carry fields, such as `ProtectName(entry.name)` |
| `register_places(provider)` | Lists `[(caption, place)]` above *Link* in the Alt+F1/Alt+F2 box. `provider` runs on a thread |
| `add_user_menu(text or Path)` | Adds items, in `menu.ini`'s format, after F2's user menu |

A command is a frozen dataclass:

```python
from dataclasses import dataclass
from navkit.commands import Command

@dataclass(frozen=True, slots=True)
class ShowProtected(Command):
    title = "Protected names"          # its name in the command palette and on the key bar
```

### Settings, windows, looks and help

| Method | What it does |
|---|---|
| `register_section(SectionClass)` | Adds a `navigator.ini` section named after the plugin (`name` or `name_x`), readable as `SETTINGS.<name>`. Values already in the file are read as it registers |
| `register_settings_page(id, make, sections)` | Adds a page after Navigator's in Options > Settings. `make()` returns a `navigator.widgets.setup.settings_page.SettingsPage`, and OK saves its sections |
| `register_window_kind(name, WindowClass, save(window) -> dict, make(desktop, state) -> Window)` | The window is kept on a saved desktop and made again when the desktop is restored. Register it in `register` |
| `register_stylesheet(name, Path or text)` | Adds a `.nss` sheet, loaded after the theme and under the user's palette. Register it in `register` |
| `register_help(directory)` | Adds help pages laid out as `docs/` is (`en/intro.md`...), as topic `plugin-<name>/intro.md`. A window names one with `help_topic` |
| `register_package("package")` | Makes the package's `.nml` components and its translations findable |

A window of your own needs no registration: `app.shell.desktop.open(MyWindow(...))`.

### Drives, archives, the viewer and the panels

| Method | What it does |
|---|---|
| `register_scheme(scheme, module, sign=, name=, hint=, caption=, connect=)` | Makes `scheme://` a connection. `module` has `available() -> str or None` and `connect(site, answers) -> Drive`; subclass `navigator.lib.drives.base.Drive` and declare its `capabilities`. With `caption` and `async connect(shell, panel)`, the Alt+F1 box gets a *New ... link* that runs your own box, which connects through `await shell.go_remote(panel, Location(Site(scheme, user, host), path))` |
| `register_archive_reader(kind, sniff(path, head), open(path, job), masks=)` | Enter goes inside files `sniff` recognises. `open` returns a `navigator.lib.drives.members.ListedArchive`, read-only. `masks` mark such names as archives in the panel |
| `register_viewer(masks, async open(manager, place) -> bool)` | F3 on a matching file is offered to `open` first; returning False passes it on |
| `register_markup_format(name, masks, render, label=)` | Lets F3's Markup view render a new format: `render(data, width, *, codec, unicode)` returns a `Layout`, laid out on a thread |
| `add_config_layer(file, text or Path)` | Adds sections to `extensions.ini`, `viewers.ini`, `editors.ini`, `quickrun.ini`, `highlight.ini` or `lsp.ini`, after the user's own, so the user's always win |
| `register_panel_column(key, heading, width, text(entry))` | Adds a column to the detailed view; it is the first to go when the panel is narrow. `text` must be quick, since it runs on the loop for each row painted |
| `register_panel_decoration(key, mark(panel, entry) -> (char, class), when=)` | Adds a one-cell mark at the end of each name, beside the git letter |

Syntax highlighting needs no host call: install a Pygments lexer through Pygments' own `pygments.lexers` entry point,
and name it in a `highlight.ini` layer.

## Not yet possible

- Sorting by a plugin's panel column, or hiding it in *Columns Setup*.
- Adding a plugin's protocol to Utilities > Link, the Saved links editor or Remote shell.
- New fields on a directory entry.
- Undo for a plugin's own operations.
- Help pages of a plugin in the contents page.

The design notes are in `.claude/skills/navigator-plugins/SKILL.md`.
