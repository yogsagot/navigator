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

def start(app):            # after the first frame: add menu items, open windows (may be async)
    ...

def stop(app):             # on the way out, the desktop still there (may be async)
    ...
```

`host` is the plugin's own `navigator.lib.plugins.Host`. **Everything registered through the host is taken away again
when the plugin stops or fails**, so `stop` only has to undo what the plugin did by other means. Navigator paints its
first frame without waiting for any plugin's `start`, which runs on the loop right after, so an `async` `start` may
wait on the network or show a dialog. An `async` `start` or `stop` is given 10 seconds.

**Every name a plugin owns begins `plugin_<name>`** (`host.prefix`), the plugin's name with anything but letters, digits
and `_` made `_`. That covers its settings section, key table, window kinds, stylesheets, help pages, panel columns and
decorations, Markup formats and Settings pages. The host makes the full name from a short one (`host.own("age")` is
`plugin_protect_age`) and refuses a name of Navigator's or another plugin's. A settings section's class names it whole:
`name = "plugin_protect"`.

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

A handler is `fn(call)`, plain or `async def`, and runs on the loop. `call["key"]` reads the payload, and `call.get("key")`
reads a key only one phase has. A `before` handler may also change `call.data`, and Navigator uses what it finds there.
A handler that raises is logged and the other handlers still run. The `before` phase exists only for hooks that can be
refused (marked *veto* below). A refusal is always shown: the reason given to `call.veto`, or else the plugin's name.

`after` handlers are told without Navigator waiting for them. Undo (Ctrl+Z) is never asked `before`, because it takes
back what was allowed, but its runs are told `after` with `undo=True`, so a plugin keeping its own record (a sync, an
index) sees every change.

| Hook | When | Payload |
|---|---|---|
| `file.copy`, `file.move` *(veto)* | a copy or move, once its dialog was answered; Synchronize; Restore from Trash (a move) | `sources`, `target`, `pairs` (`(source, destination)` when each has its own, else None), `panel`; after: `done`, `stopped`, `undo` |
| `file.erase` *(veto)* | an erase or a move to the Trash | `sources`, `trash`; after: `done`, `undo` |
| `file.mkdir` *(veto)* | a directory made | `base`, `name`; after: `made` |
| `file.rename` *(veto)* | F6 on one file, Alt+A | `pairs`: `(directory, old, new)`; after: `undo` |
| `file.link` *(veto)* | Shift+F5, a drop's *Link* | `sources`, `target`, `hard`, `panel`; after: `done` |
| `file.attributes` *(veto)* | Alt+E | `sources`, `request` (what is to change); after: `done` |
| `file.write` *(veto)* | the editor's F2, Save as and ^K W; the viewer's hex-edit store and Save as; UU encode and decode; split and combine; encrypt and decrypt; text conversion (each file rewritten in place); checksum files. Asked of every file before the first byte of any: one refusal stops the whole operation, nothing written | `path`, `exists`, `origin` (`editor`, `editor block`, `viewer`, `uu encode`, `uu decode`, `split`, `combine`, `encrypt`, `decrypt`, `text conversion`, `checksum`) |
| `file.saved` | a file Navigator wrote (the editor, a rename...) | `path` |
| `job.finished` | a copy, move, erase or rename job ended | `title`, `subject`, `stopped`, `failed` |
| `panel.directory_changed` | a panel came to a directory | `panel`, `location`, `previous`, `error` |
| `panel.selection_changed` | the tagged files changed | `panel`, `marked` |
| `window.opened`, `window.closed` | a window put on or taken off the desktop | `window`, `desktop` |
| `dialog.opened` | a dialog built and about to be shown: it may be changed or added to | `dialog`, `app` |
| `dialog.closed` | a dialog came down | `dialog`, `answer` |
| `settings.saved` | a section of `navigator.ini` written | `section` |
| `drive.connected`, `drive.lost` | a connection opened or ended | `site`; lost: `why` |

The full descriptions are in `navigator/lib/plugins/hooks.py` and `navml/hooks.py`. A name that is not declared there
raises an error as soon as the plugin uses it.

What Navigator does outside these hooks is not seen: a command run in the console, a program started from the user menu.

Navigator's reactive state can also be followed directly: `navkit.reactive.effect(panel, fn)` re-runs `fn` whenever
what it read changes. This works for `panel.location`, `panel.marked`, `app.manager.active_panel` and
`SETTINGS.<section>.<key>`. An effect on a widget is discarded when the widget is taken off the screen.

## What the host registers

### Commands, keys and menus

| Method | What it does |
|---|---|
| `register_command(Command, async handler(app, command), enables=, refusal=, checks=)` | Runs a command that no widget handles. Menu items, keys and the command palette (`Alt+Shift+P`) find it like any other command. `enables(app, command)`, `refusal(...)` and `checks(...)` grey it out, explain why, and tick it |
| `register_keys(WidgetClass, {"ctrl+shift+k": Command})` | Binds keys that are still free on a class (the application, `Manager`, `FileEditor`...). The user's own bindings always win |
| `register_key_table(title, WidgetClass, name="")` | Lists the class's own `keys` under Options > Key bindings, where the user can change them. Its section in `keybindings.ini` is kept while the plugin is not loaded |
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
| `register_section(SectionClass)` | Adds a `navigator.ini` section, readable as `SETTINGS.plugin_<name>`. The class's `name` is `plugin_<name>` or `plugin_<name>_x`. Values already in the file are read as it registers |
| `register_settings_page(id, make, sections)` | Adds a page after Navigator's in Options > Settings. `make()` returns a `navigator.widgets.setup.settings_page.SettingsPage`, and OK saves its sections |
| `register_window_kind(name, WindowClass, save(window) -> dict, make(desktop, state) -> Window)` | The window is kept on a saved desktop and made again when the desktop is restored. Only windows that are none of Navigator's own kinds, so a base class cannot take a file manager. Register it in `register` |
| `register_stylesheet(name, Path or text)` | Adds a `.nss` sheet, loaded after the theme and under the user's palette. Register it in `register` |
| `register_help(directory)` | Adds help pages laid out as `docs/` is (`en/intro.md`...), as topic `plugin_<name>/intro.md`. A window names one with `help_topic` |
| `register_package("package")` | Makes the package's `.nml` components and its translations findable |

A window of your own needs no registration: `app.shell.desktop.open(MyWindow(...))`.

### Changing Navigator's own windows and dialogs

| Method | What it does |
|---|---|
| `each_window(WindowClass, fn(window))` | Runs `fn` on every window of the class open now (the file manager the desktop starts with among them) and on each opened later. Use it to add a `SubMenu` of the window's own, which joins the menu bar while the window is active, a key or a child widget. From `start` |
| `each_dialog(DialogClass, fn(dialog))` | Runs `fn` on every dialog of the class as it is about to be shown, built and filled in but not yet on the screen, to change its values or add to it |

### Drives, archives, the viewer and the panels

| Method | What it does |
|---|---|
| `register_scheme(scheme, module, sign=, name=, hint=, caption=, connect=, edit=, shell=, manager=)` | Makes `scheme://` a connection. `module` has `available() -> str or None` and `connect(site, answers) -> Drive`; subclass `navigator.lib.drives.base.Drive` and declare its `capabilities`. With a `caption` the protocol is listed where Navigator's are: Utilities > Link, the Alt+F1 box's *Link* and Saved links' *Add*. Choosing it runs `async connect(shell, panel) -> bool`, your own box, which connects through `await shell.go_remote(panel, Location(Site(scheme, user, host), path))`; or, with `manager=True` and no `connect`, Navigator's generic link manager (host, login, port, directory) keeping the scheme's saved links. `async edit(app, entry or None) -> profiles.Entry or None` is your box for a saved link (Saved links' *Add* and *Edit*, F2 in the Alt+F1 box). `shell(location) -> argv`, with `manager=True` to pick the place, adds it to Utilities > Remote shell |
| `register_archive_reader(kind, sniff(path, head), open(path, job), masks=)` | Enter goes inside files `sniff` recognises. `open` returns a `navigator.lib.drives.members.ListedArchive`, read-only. `masks` mark such names as archives in the panel |
| `register_viewer(masks, async open(manager, place) -> bool)` | F3 on a matching file is offered to `open` first; returning False passes it on |
| `register_markup_format(name, masks, render, label=)` | Lets F3's Markup view render a new format: `render(data, width, *, codec, unicode)` returns a `Layout`, laid out on a thread |
| `add_config_layer(file, text or Path)` | Adds sections to `extensions.ini`, `viewers.ini`, `editors.ini`, `quickrun.ini`, `highlight.ini`, `lsp.ini` or `macros.ini`, after the user's own, so the user's always win (a layered macro loses to the user's of the same name) |
| `register_panel_column(key, heading, width, text(entry), default=, caption=)` | Adds a column to the detailed view; it is the first to go when the panel is narrow. *Columns Setup* lists it as `caption` (else `heading`): shown unless unticked, or with `default=False` hidden until ticked, kept per panel and directory. `text` must be quick, since it runs on the loop for each row painted |
| `register_panel_sort(name, caption, key(entry), column=)` | An order the panels can be sorted in, listed in Alt+B as `caption`; `key` gives each entry's value, None last, names breaking ties. With `column` (a key `register_panel_column` returned), clicking that column's title sorts by it |
| `register_panel_annotator(name, annotate(location, entries))` | Runs on the thread that read a directory, before the panel shows it: put your data in `entry.extra` (`entry.extra = entry.extra or {}`, under your own key) for your columns and orders. It holds up the listing, so keep it quick; for slow data keep your own cache and call `request_repaint()` |
| `request_repaint()` | Paints the panels again, for data your plugin keeps itself and has just changed |
| `register_panel_decoration(key, mark(panel, entry) -> (char, class), when=)` | Adds a one-cell mark at the end of each name, beside the git letter |
| `push_undo(entry)` | Puts what your plugin did on File > Undo's history (Ctrl+Z). `entry` is your own frozen dataclass subclassing `navigator.lib.file_ops.undo.PluginEntry`, with `owner` your plugin's name, `description` the question Ctrl+Z asks, `done` what a toast says afterwards (empty for nothing), and `async undo(manager, panel)` returning what could not be taken back as another record, or None. Your records leave the history when the plugin stops |

Syntax highlighting needs no host call: install a Pygments lexer through Pygments' own `pygments.lexers` entry point,
and name it in a `highlight.ini` layer.

## Not yet possible

- Help pages of a plugin in the contents page.

The design notes are in `.claude/skills/navigator-plugins/SKILL.md`.
