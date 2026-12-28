# Writing a Navigator plugin

A plugin is a Python package that Navigator loads at start. It can add commands, menu items and keys, windows and
settings, watch or refuse what the file manager does, and teach it new connections, archive formats, viewers and panel
columns. [`examples/plugins/protect`](examples/plugins/protect/navigator_plugin_protect/__init__.py) is a small working
one that uses most of what follows; its test, `tests/test_example_plugin.py`, keeps it working.

Plugins are not part of DOS Navigator, which had none.

**A large example** is [`plugins/git`](plugins/git/README.md), PyCharm's git Log, Commit window and Branches box as a
Navigator plugin. It has windows written in markup, lists, a settings page, key tables, window kinds kept on a saved
desktop, hooks, a stylesheet, a Latvian catalogue, F1 pages and tests with `navigator.testing`. It lives in Navigator's
repository but not in its packages; users install it from the plugin index (`nav plugin install git`).

## Starting a plugin

```
nav plugin new hello --name "Hello world"     # a project in ./navigator-plugin-hello
nav --plugin-dev navigator-plugin-hello       # Navigator with it loaded from there
nav plugin check navigator-plugin-hello       # what would keep it out of Navigator or the plugin index
```

`nav plugin new` writes a project that builds, loads and passes its own test as it stands:

- `pyproject.toml`, with the entry point and the package data a plugin needs;
- the package, `navigator_plugin_hello/`, with its `plugin.toml`;
- a `Plugin` with a settings section and a command in Utilities;
- one `.nml` dialog, built, with its generated halves beside it;
- `docs/en/README.md`, its F1 page;
- an empty `locales/`;
- `tests/test_plugin.py`.

`nav plugin check` reports each problem on a line of its own: *error* for what stops the plugin loading or being listed,
*warning* for the rest. It checks:

- the manifest: its id, its `entry`, and this Navigator's API and version;
- `pyproject.toml`'s entry point, and that it ships `plugin.toml`;
- that every `.nml` has current generated halves;
- each catalogue in `locales/` against the captions the code uses;
- that the plugin loads with Navigator's own loader, which imports it, registers what its package holds, runs its
  `register()`, then takes it away again. `--no-load` skips this.

**Testing it**: `navigator.testing` has what Navigator's own tests use, without pytest:

- `Sandbox(directory)` puts every XDG directory under `directory`, with the default settings, an empty in-memory
  database, English and no hook subscribers, and puts everything back afterwards;
- `plugin_app(package)` makes a Navigator on a fake terminal, with the plugin loaded by the real loader;
- `run_app(app, actions)` runs it, posting events, calling functions and waiting on `Until(predicate)`. It stops the app
  at the end, which stops the plugin as Navigator would.

```python
from navigator.testing import Sandbox, Until, plugin_app, run_app

def test_it_starts(tmp_path):
    with Sandbox(tmp_path):
        app = plugin_app(PACKAGE)
        run_app(app, [Until(lambda a: a.plugins.get("hello").state == "started")])
```

## The package

A plugin is one import package, named `navigator_plugin_<id>` by convention, with a `plugin.toml` at its root:

```
navigator_plugin_protect/
  __init__.py          # the class plugin.toml's entry names
  plugin.toml          # what the plugin is
  locales/*.toml       # its translations (optional)
  docs/<lang>/*.md     # its F1 help pages (optional)
  styles/*.nss         # its stylesheets (optional)
  layers/<file>.ini    # sections for extensions.ini, viewers.ini, macros.ini... (optional)
  ...                  # its .nml components and their generated *_nml.py and .pyi, its modules
```

A plugin kept in Navigator's own repository (`plugins/ID/`) may also have `plugins/ID/screenshots.py`, beside the
package so it never ships: `scenes(tool)` answers the pictures its help pages show, painted by
`tools/screenshot.py` with the plugin loaded, into `docs/<lang>/shots/NAME.svg` and `.ans` (the `dirsizes` plugin's
is the example).

```toml
id = "protect"                                   # lower-case letters and digits (no _): owns plugin_protect*
name = "Protect"
version = "1.0.0"
api = 1                                          # navigator.plugin.API_VERSION it was written for
navigator = ">=0.3, <0.5"                        # Navigator versions it was tested with (optional)
entry = "navigator_plugin_protect:ProtectPlugin"
description = "..."
homepage = "https://..."
license = "MIT"
category = "files"                               # where the catalogue lists it (optional, one of the table below)
tags = ["protect", "erase", "safety"]            # words the catalogue's Find matches (optional, at most 8)
platforms = ["linux"]                            # the systems it runs on: linux, darwin (optional; empty for every one)

[data]                                           # what removing it with its data deletes
settings = true                                  # [plugin_protect*] in navigator.ini
tables = false                                   # plugin_protect_* tables in navigator.db
keybindings = false                              # [plugin_protect*] in keybindings.ini
```

`platforms` is for a plugin that reads `/proc` or runs a tool only Linux has (systemctl, snapper, udisks): on
another system it is neither offered by `nav plugin search`/`install` nor loaded, and Utilities > Plugins says
*made for linux; this is darwin* rather than the plugin failing at start.

`category` is one of a fixed list, so the catalogue can group and filter by it and every language names it
(`nav plugin search --categories` prints it):

| `category` | Shown as |
|---|---|
| `files` | Files and drives: drives, archives, file operations |
| `viewers` | Viewers and documents: what F3 shows, formats read |
| `development` | Development: version control, containers, programming |
| `system` | System: services, schedules, packages |
| `multimedia` | Multimedia: pictures, music, video |
| `productivity` | Productivity: documents worked on, PDF |
| `ai` | AI |
| `games` | Games |
| `other` | Other |

`tags` are free: lower-case letters and digits (and `+ . -` after the first), at most 20 characters each and 8 in
all, not translated. *Find* in the catalogue and `nav plugin search` match them beside the id, name and
description. `nav plugin check` warns when a plugin has neither; an unknown category or a bad tag keeps it out.

Navigator reads the manifest **without importing the plugin**, so a disabled plugin, or one written for another plugin
API or outside its `navigator` range, is listed and never runs. The range takes `>=`, `<=`, `>`, `<`, `==`, `!=`
and `==0.4.*`, separated by commas, and compares release numbers only.

The package's project (`pyproject.toml`, see the example's) builds it into a wheel and names it in the
`navigator.plugins` entry-point group, under its id:

```toml
[project.entry-points."navigator.plugins"]
protect = "navigator_plugin_protect:ProtectPlugin"

[tool.setuptools.package-data]
navigator_plugin_protect = ["plugin.toml"]
```

## Where Navigator finds plugins

In this order; the first plugin of an id wins, and the others are said and left out:

1. **The `plugins/` directory** beside `navigator.ini` (`~/.config/navigator/plugins/`): each directory there
   holding a `plugin.toml` is a plugin package. The directory is put at the end of `sys.path`, so the package is
   imported by its own name.
2. **`nav --plugin-dev DIR`**: the same, for one session, for a plugin being written. The example runs with
   `nav --plugin-dev examples/plugins/protect`.
3. **The plugins Navigator installed** (`nav plugin install`, below), in `~/.local/share/navigator/plugins/`.
4. **Installed packages** naming an entry point in the `navigator.plugins` group: a `pip install` into Navigator's own
   environment, the developer's way. Its `plugin.toml` is found at the root of the package the entry point names.

`nav --no-plugins` starts without any plugin. In `navigator.ini`, `enabled = no` under a `[plugins]` section does the
same, and `disabled = id, id` leaves particular plugins out:

```ini
[plugins]
disabled = protect
```

Installing, removing, enabling and disabling take effect when Navigator next starts: a plugin is never unloaded while
Navigator runs.

## Installing plugins

Navigator installs plugins itself, without pip: the `.deb` and `.rpm` packages often have none, and a system Python
refuses `pip install` anyway. The usual way is by id, from the **plugin index**, the list of reviewed plugins:

```
nav plugin search git               # what the index has, with every word given
nav plugin install git              # its newest release for this Navigator, Python and machine (git==1.2.0: that one)
nav plugin update [git]             # newer releases of what the index installed
nav plugin list
nav plugin info git
nav plugin disable git              # enable, likewise: [plugins] disabled in navigator.ini
nav plugin remove git               # --purge: with its settings, key bindings, tables and files
```

A wheel (or a `.zip` of a plugin's package) can also be installed from a file or an `https://` address, with the
wheels of the libraries it needs:

```
nav plugin install navigator_plugin_protect-1.0.0-py3-none-any.whl [DEPENDENCY.whl ...]
nav plugin install https://example.org/navigator_plugin_protect-1.0.0-py3-none-any.whl
```

**Every change takes effect when Navigator next starts**; nothing is loaded or unloaded while it runs. A file or an
address is a source no index vouches for, so it is asked about first, as a plugin runs with the user's rights; `--yes`
answers for a script.

**The index** names each release's wheel (on PyPI or the author's GitHub releases) by address and sha256, and the exact
dependency wheels for each supported Python version and machine, resolved by its CI against Navigator's own
requirements. Navigator downloads them, refuses any whose sha256 differs, and unpacks them. It reads
`https://navigatorfm.org/plugins/index.json`, then the same file's GitHub Pages address; `index = URL, URL` under
`[plugins]` in `navigator.ini` (or `nav plugin --index URL`) names others, `file://` included, for a mirror. The index is
signed with the key the apt and dnf repositories are; Navigator checks the signature with `gpg` when it is installed, and
refuses an index that does not match.

- **The wheel is checked before anything is written**: every file against the sha256 its `RECORD` gives, nothing
  outside the plugin's directory, and its tags against this Python and machine. `scripts`, `headers` and `data` in a
  wheel are left out: a plugin runs inside Navigator, nothing of it goes on `PATH`.
- **Dependencies are unpacked beside the plugin**, each from its wheel given on the command line. A need Navigator's
  own Python meets is not installed again; a version Navigator does not have, or one that differs from what another
  plugin brought, is refused: one Python holds one version of a module. A need only for an *extra* is ignored, and one
  with an environment marker is said and not checked.
- **Removing with `--purge`** deletes what the manifest's `[data]` allows, without running the plugin: its
  `[plugin_<id>*]` sections of `navigator.ini` and `keybindings.ini`, its `plugin_<id>_*` tables, and always its data
  and cache directories.
- **The store must be the user's own.** A plugin directory another user can write to is refused, as ssh refuses such a
  `~/.ssh`; Navigator run as root with a user's `XDG_DATA_HOME` loads none of that user's plugins.

**A plugin never stops Navigator.** If it fails to import, or raises in one of its methods or a hook handler, the error
goes to `errors.log` beside the database. Before the screen is up the problem is also printed; once the screen is up it
is shown in a toast. The plugin is then left out, with everything it registered.

## The class

`entry` names a subclass of `navigator.plugin.Plugin`:

```python
from navigator.plugin import Plugin

class ProtectPlugin(Plugin):
    sections = (ProtectData,)        # navigator.settings.Section classes: [plugin_protect]...
    models = ()                      # navkit.database.Model classes: tables plugin_protect_*

    def register(self):              # at start, before any screen: subscribe, register
        self.host.on("file.erase", refuse_protected, phase="before")

    async def start(self, app):      # after the first frame: add menu items, open windows
        self.host.add_menu_item(app.shell.menu.utilities, "Protected ~n~ames...", ShowProtected)

    async def stop(self, app):       # on the way out, the desktop still there
        ...
```

Each of the three is optional; `start` and `stop` may be plain `def`s. **Before `register` runs, what the package holds
is registered for it**: its `.nml` components and `locales/` catalogues, `docs/` as its F1 help pages (topic
`plugin_<id>/page.md`), each `styles/NAME.nss` as stylesheet `plugin_<id>_NAME`, each `layers/FILE.ini` as a layer of
that file, and the class's `sections` and `models`. A model's table must be named `plugin_<id>_...`; it is made, and
migrated when its fields change, the first time it is used.

`self.host` is the plugin's own `navigator.lib.plugins.Host`. **Everything registered through the host is taken away
again when the plugin stops or fails**, so `stop` only has to undo what the plugin did by other means. Navigator paints
its first frame without waiting for any plugin's `start`, which runs on the loop right after, so an `async` `start` may
wait on the network or show a dialog. An `async` `start` or `stop` is given 10 seconds.

The plugin also has `self.id`, `self.name`, `self.version`, `self.manifest`; `self.settings`, its first section's
values; `self.data_dir` (`~/.local/share/navigator/plugin-data/<id>/`, deleted with its data) and `self.cache_dir`
(`~/.cache/navigator/plugin-cache/<id>/`), each made when first asked for; and `self.log(error, context)`, which writes
an error it caught to `errors.log`.

**`navigator.plugin`, the `Host` and the declared hooks are the plugin API** that `api` numbers. A plugin may reach
into any other part of Navigator, but that is not versioned: the manifest's `navigator` range says which releases it was
tested with.

**Every name a plugin owns begins `plugin_<id>`** (`host.prefix`). That covers its settings sections, key table, window
kinds, stylesheets, help pages, tables, panel columns and decorations, Markup formats and Settings pages. The host makes
the full name from a short one (`host.own("age")` is `plugin_protect_age`) and refuses a name of Navigator's or another
plugin's. A settings section's class names it whole: `name = "plugin_protect"`.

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
  Its components and its `locales/*.toml` catalogues are found by themselves; a second package of the plugin's
  calls `host.register_package("its.name")`.
- **Text the user reads is translated by the plugin**: ship catalogues and call `navkit.i18n.tr`. A plugin's
  catalogue only adds: an English caption Navigator already translates (`Setup`, `~R~e-read`) shows in Navigator's
  words, whatever the plugin's catalogue says, so its hotkeys and the key bar stay as Navigator has them. Give a
  caption that means something else its own English (`Results`, not `Record`).

## Hooks: watch or refuse what happens

```python
def register(self):
    self.host.on("file.erase", refuse_protected, phase="before")   # may refuse or change the payload
    self.host.on("panel.directory_changed", follow)                # told afterwards ("after" is the default)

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
| `editor.opened`, `editor.closed` | a text taken up in the editor on the desktop by its first view; its last view left it | `editor` (the `FileEditor`), `path` (None for a text never saved) |
| `history.cleared` | Startup's *Clear History* emptied Navigator's histories at the start (pinned entries kept): empty your own lists of the same kind | `lists`: the names of Navigator's own lists emptied |
| `drive.connected`, `drive.lost` | a connection opened or ended | `site`; lost: `why` |

The full descriptions are in `navigator/lib/plugins/hooks.py` and `navml/hooks.py`. A name that is not declared there
raises an error as soon as the plugin uses it.

What Navigator does outside these hooks is not seen: a command run in the console, a program started from the user menu.

Navigator's reactive state can also be followed directly: `navkit.reactive.effect(panel, fn)` re-runs `fn` whenever
what it read changes. This works for `panel.location`, `panel.marked`, `app.manager.active_panel` and
`SETTINGS.<section>.<key>`. An effect on a widget is discarded when the widget is taken off the screen.

## What the host registers

### Commands, keys and menus

**Plugins do not litter Navigator's menus.** However many are installed, each of Navigator's menus gains at most one
entry for them: a game goes to `≡ > Games` (`add_game`), which takes *Game*'s place once there is one, anything for `Utilities`, `Disk` or another menu of the bar
to that menu's *Plugins* submenu, and right-click items to the right-click menu's *Plugins* submenu. The host puts
them there itself; a plugin adding to `app.shell.menu.utilities` gets `Utilities > Plugins`. Give a plugin with
several entries a submenu of its own (`add_menu_submenu`), so that it takes one line of *Plugins*. A submenu deeper in
Navigator's menus (`app.shell.menu.file_rename_tools`) is added to as it is, for an entry that belongs there.

| Method | What it does |
|---|---|
| `register_command(Command, async handler(app, command), enables=, refusal=, checks=)` | Runs a command that no widget handles. Menu items, keys and the command palette (`Alt+Shift+P`) find it like any other command. `enables(app, command)`, `refusal(...)` and `checks(...)` grey it out, explain why, and tick it. A handler that asks something starts the asking and returns (`app.shell.spawn(...)`): a menu runs its command inside its own key handling, so a box awaited in the handler is never drawn |
| `register_keys(WidgetClass, {"ctrl+shift+k": Command})` | Binds keys that are still free on a class (the application, `Manager`, `FileEditor`...). The user's own bindings always win |
| `register_key_table(title, WidgetClass, name="")` | Lists the class's own `keys` under Options > Key bindings, where the user can change them. Its section in `keybindings.ini` is kept while the plugin is not loaded |
| `add_menu_item(menu, caption, Command, key, before=, after=)`, `add_menu_submenu`, `add_menu_line` | Adds to one of the menu bar's menus (`app.shell.menu.utilities`, `.disk`...) -- **in that menu's *Plugins* submenu**, which every plugin shares -- or to a submenu of the plugin's own; the entries are removed again when the plugin stops. Call these from `start`. `in_place=True` adds to the bar's menu itself, at `before=`/`after=`: only for a feature that was Navigator's own before it became a plugin and keeps its place |
| `add_game(caption, Command, key)` | A game, in `≡ > Games` after Navigator's own and the other games. ≡ has Navigator's *Game* alone until a plugin adds a game; then a *Games* submenu takes its place, and *Game* is back when the last plugin game goes. From `start` |
| `contribute_context_menu(WidgetClass, add(widget, menu))` | Adds entries to every right-click menu of a class (`Panel`, `FileEditor`, `FileViewer`...) after the widget has built its own -- *menu* is that menu's *Plugins* submenu, shared by every plugin and shown only when one has an item. A command may carry fields, such as `ProtectName(entry.name)`. `in_place=True` gives `add` the menu itself, to anchor on the widget's own entries (`after=GotoLineNumber`): only for a feature that was Navigator's own |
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
| `register_window_kind(name, WindowClass, save(window) -> dict, make(desktop, state) -> Window)` | The window is kept on a saved desktop and made again when the desktop is restored. Only windows that are none of Navigator's own kinds, so a base class cannot take a file manager -- except that your own subclass of one of Navigator's windows (the projects plugin's `ProjectWindow(EditWindow)`) is yours, not kept as Navigator's. Register it in `register` |
| `register_stylesheet(name, Path or text)` | Adds a `.nss` sheet, loaded after the theme and under the user's palette. Register it in `register` |
| `register_help(directory)` | Adds help pages laid out as `docs/` is (`en/intro.md`...), as topic `plugin_<name>/intro.md`. A window names one with `help_topic` |
| `register_package("package")` | Makes the package's `.nml` components and its translations findable |

A window of your own needs no registration: `app.shell.desktop.open(MyWindow(...))`.

A game's best scores need no registration either. Declare a model with `kind` (which of the game's tables: a board size,
a difficulty), `name`, `value` (what is ranked), `seq` (the tie-break) and any columns of your own, name it in the class's
`models`, and keep a `navigator.lib.utilities.scores.Board(Model, better="higher" or "lower")` over it: `top(kind)`,
`place_for(kind, value)`, `enter(kind, name, value, **columns)`. `navigator.widgets.game.best_scores_dialog` has the
box that shows them (`BestScoresDialog(columns, board.top(kind), highlight)`, with `scores.Column`s) and `ask_name(app)`
for a new entry. The fifteen puzzle (`plugins/fifteen`) uses both. Import a model's generated module directly
(`...my_score.my_score_nml`): the class's `models` is read before the plugin's components are registered.

### Changing Navigator's own windows and dialogs

| Method | What it does |
|---|---|
| `each_window(WindowClass, fn(window))` | Runs `fn` on every window of the class open now (the file manager the desktop starts with among them) and on each opened later. Use it to add a `SubMenu` of the window's own, which joins the menu bar while the window is active, a key or a child widget. From `start` |
| `each_dialog(DialogClass, fn(dialog))` | Runs `fn` on every dialog of the class as it is about to be shown, built and filled in but not yet on the screen, to change its values or add to it |

### The editor

Everything here is what the `lsp` plugin's language server client and the `preview` plugin's split preview are
built on ([`plugins/lsp`](plugins/lsp/README.md), [`plugins/preview`](plugins/preview/README.md)); the programming
guide
[Extending the editor and the viewer](devdocs/guides/en/17-editor-extensions.md) builds one of each.

| Method | What it does |
|---|---|
| `register_editor_extension(name, ExtensionClass)` | One instance of your `navigator.lib.editor.extensions.EditorExtension` subclass follows every text its classmethod `wants(editor)` says yes to -- one per text, the views of a text (Window > *New view*) sharing it. It is told `opened(editor)`, `changed(change)` after every edit, undo's and redo's included (a `TextChange`: `kind`, `start`, `end` and the `text` put in or taken out), `typed(editor, char)`, `saved(editor)` and `closed()` (the last view left, `wants` said no, or the text was renamed). What it says about places in the text it gives as `marks()` (`extensions.Mark`: `start`, `end`, `kind` -- `error`, `warning`, `information`, `hint` -- `message`, `source`): underlined in the text, the worst beside the line's number, the message its tooltip; call `refresh()` when they change, from any task. Returns the registered name (`plugin_<id>_<name>`): `editor.extension(name)` finds your instance |
| `register_widget_command(WidgetClass, Command, async handler(widget, command), enables=, refusal=, checks=)` | The class -- `FileEditor`, `EditWindow`, `FileViewer` -- runs the command itself, found as its own handler would be from the focus out, so a key bound on the class or a menu entry reaches the editor it is about. `refusal(widget, command)` greys it with its reason, per window; `checks` ticks it. Refused when the class handles the command already |
| `register_editor_pane(name, make(window) -> Widget, refusal=, replaces=)` | A pane editor windows show right of the text, a draggable divider between, one at a time: `make` builds it the first time a window shows it (it reads `window.editor`; `window.pane == name` says whether it is shown). Your command calls `window.toggle_pane(name)`, and `window.pane_refusal(name)` -- your `refusal(editor)` -- greys it. Kept per file and on a saved desktop. `navigator.widgets.viewer.layout_view.LayoutView` paints a rendered text in F3's colours |
| `add_editor_option(make(editor) -> OptionItem or None)` | An item on every editor window's option strip (the bottom frame), after the editor's own switches |

The editor's public face for an extension, on `FileEditor`: `position()`, `go_to(pos, focus=)`, `column_of(pos)`,
`selection()` (the stream block), `document.lines`, `replace([(start, end, text)...], main=)` (one undo step, the
cursor carried along), `cursor_screen()` (where a box beside the cursor goes), `show_beside(text or Markup)` (the
cursor's tooltip until it moves), `say(text, title)` (a toast), `await editor_for(path)` (the editor on another file,
brought to the front or opened), `open_editors()`, `view_state(name, make)` (what you keep per view), and
`follow_extensions()` (ask every `wants` again after your own switch changed).

### Drives, archives, the viewer and the panels

| Method | What it does |
|---|---|
| `register_scheme(scheme, module, sign=, name=, hint=, caption=, connect=, edit=, shell=, manager=, closes=, live=, form=)` | Makes `scheme://` a connection. `module` has `available() -> str or None` and `connect(site, answers) -> Drive`; subclass `navigator.lib.drives.base.Drive` and declare its `capabilities`. With a `caption` the protocol is listed where Navigator's are: Utilities > Link, the Alt+F1 box's *Link* and Saved links' *Add*. Choosing it runs `async connect(shell, panel) -> bool`, your own box, which connects through `await shell.go_remote(panel, Location(Site(scheme, user, host), path))`; or, with `manager=True` and no `connect`, Navigator's generic link manager (host, login, port, directory) keeping the scheme's saved links. `async edit(app, entry or None) -> profiles.Entry or None` is your box for a saved link (Saved links' *Add* and *Edit*, F2 in the Alt+F1 box). `shell(location) -> argv`, with `manager=True` to pick the place, adds it to Utilities > Remote shell; `closes(exit_code) -> bool` says whether that shell's window closes when its program exits so (without it, unless 255, `ssh`'s own failure). `live() -> [(caption, profiles.Entry)]`, with `manager=True`, runs on a thread and lists what is there to connect to now under the saved links, as Docker's running containers are; Ctrl+R in the box asks again. A drive made of commands run elsewhere can subclass `navigator.lib.drives.execdrive.ExecDrive` (Docker's, Android's): its `argv(words, *, stdin, where)` is given the location each command is for `form=` (with `manager`) is a `navigator.lib.drives.sessions.LinkForm`: how the generic link manager and connect box read your lines -- a TLS box choosing between your scheme and a `plain` one, `rooted` (the first name is a bucket or share), the lines' `labels`/`box_labels`, `hidden` lines, `tooltips`, the `start` host, the boxes' `title`/`edit_title`, the live list's `live_heading`/`live_empty`, `missing_host`, the password's question and the Remote shell window's `shell_title` (the `s3` and `containers` plugins use it) |
| `register_archive_reader(kind, sniff(path, head), open(path, job), masks=)` | Enter goes inside files `sniff` recognises. `open` returns a `navigator.lib.drives.members.ListedArchive`, read-only. `masks` mark such names as archives in the panel |
| `register_opener(masks, async open(manager, path) -> bool)` | Enter on a file on the disk whose name matches is offered to `open` first, before `extensions.ini` and the desktop; returning False passes it on. It comes before the user's own associations, so give it a setting of your plugin's to turn it off (the vaults plugin's `enter_opens_vault`) |
| `register_viewer(masks, async open(manager, place) -> bool)` | F3 on a matching file is offered to `open` first; returning False passes it on. To show data as F3's tree, open `StructWindow(structured.from_python(value), path, "json", kind_name=...)` (`navigator.lib.viewer.structured`, `navigator.widgets.viewer.struct_window.struct_window`): its branches are made when first opened |
| `register_markup_format(name, masks, render, label=, limit=)` | Lets F3's Markup view render a new format: `render(data, width, *, codec, unicode)` returns a `Layout`, laid out on a thread. `limit` is the largest file it takes in bytes (default: the text formats' 4 MiB). To render anywhere else as F3 does: `navigator.lib.viewer.markup` -- `format_for(path)`, `render(format, data, width)` on a thread, `limit_for(format)` -- and a `LayoutView` to paint it |
| `add_config_layer(file, text or Path)` | Adds sections to `extensions.ini`, `viewers.ini`, `editors.ini`, `quickrun.ini`, `highlight.ini`, `macros.ini` or a plugin's own file (the `lsp` plugin's `lsp.ini`, while it is installed), after the user's own, so the user's always win (a layered macro loses to the user's of the same name) |
| `register_config_file(name, template, layerable=)` | A file of your own beside `navigator.ini`, named as the user knows it (`lsp.ini`, not `plugin_...`): written from `template` (text or a `Path`) when it is not there, and again if it has gone when `app.shell.edit_associations(name)` opens it for editing. Read it yourself with `associations.path_of(name)`, and other plugins' layers with `associations.layer_texts(name)`. When your plugin stops, the file stays: it is the user's |
| `register_panel_column(key, heading, width, text(entry), default=, caption=)` | Adds a column to the detailed view; it is the first to go when the panel is narrow. *Columns Setup* lists it as `caption` (else `heading`): shown unless unticked, or with `default=False` hidden until ticked, kept per panel and directory. `text` must be quick, since it runs on the loop for each row painted |
| `register_panel_sort(name, caption, key(entry), column=)` | An order the panels can be sorted in, listed in Alt+B as `caption`; `key` gives each entry's value, None last, names breaking ties. With `column` (a key `register_panel_column` returned), clicking that column's title sorts by it |
| `register_panel_annotator(name, annotate(location, entries), needs=)` | Runs on the thread that read a directory, before the panel shows it: put your data in `entry.extra` (`entry.extra = entry.extra or {}`, under your own key) for your columns and orders. It holds up the listing, so keep it quick; for slow data keep your own cache and call `request_repaint()`. `needs`: the column keys and sort modes your data is for (what `register_panel_column` and `register_panel_sort` returned); it then runs only for a panel showing one of them or sorted by one, and ticking such a column reads the directory again |
| `request_repaint()` | Paints the panels again, for data your plugin keeps itself and has just changed |
| `register_panel_decoration(key, mark(panel, entry) -> (char, class), when=)` | Adds a one-cell mark at the end of each name, in `Panel::mark` with *class* (the `$vcs-*` colours' `modified`, `added`... or the plugin's own); the git plugin's status letters are one |
| `register_panel_title(key, text(panel) -> str, tooltip=fn(panel) -> [lines])` | Adds a short piece after the panel title's path (dropped before the path gets too short) and lines to the title's tooltip: the git plugin's branch. Both run on the loop: read on a thread, keep it, `request_repaint()` |
| `push_undo(entry)` | Puts what your plugin did on File > Undo's history (Ctrl+Z). `entry` is your own frozen dataclass subclassing `navigator.lib.file_ops.undo.PluginEntry`, with `owner` your plugin's id (`self.host.name`; not the manifest's `name`, which is for people), `description` the question Ctrl+Z asks, `done` what a toast says afterwards (empty for nothing), and `async undo(manager, panel)` returning what could not be taken back as another record, or None. Your records leave the history when the plugin stops |

A plugin that changes files itself can do it as Navigator's own commands do, through the file manager window
(`app.shell.active_manager`):

| Method | What it does |
|---|---|
| `await manager.apply_attributes(request, title=, untag=)` | Alt+E's work without its box: changes what a `navigator.lib.file_ops.fileattr.AttrRequest` says (modes, owner, times, ACLs, extended attributes, flags) on a thread, asking the `file.attributes` hook first and telling it after, offering *As root* where permission is refused, with a progress box titled `title` for a long one, then reads both panels again. Returns the files changed; none when a plugin refused |
| `await manager.watch_job(work, job, make_box, refresh, answer=, title=, abort=)` | Watches a worker running on a thread (`work`, its future; `job`, a `navigator.lib.system.job.Job`) as Navigator's own operations are: `make_box()` is put up once it takes a while and `refresh(box)` keeps it current; closing it asks before stopping. A `file.write` question the worker puts through `navigator.lib.plugins.hooks.asker(job, origin)` is answered for you; any other `job.ask` goes to `answer`. `navigator.lib.system.progress.run_with_progress` is the plain version for work that asks nothing |
| `manager.selection(panel)`, `await manager.run_in_box(work, job, title)`, `await manager.ask_over_targets(n)`, `await manager.writes_allowed(targets, origin)`, `await manager.again_as_root(job, question, rerun, keep=)`, `manager.say_refused(call, title)`, `manager.untag_done(panel, entries, sources, errors)`, `manager.reload_landing(location)`, `await manager.say_errors(errors, heading)`, `Manager.keep_section(name, values, app)` | What Checksums, Convert text and the `encryption` plugin are built of: the tagged entries (or the cursor's); `work` on a thread under the checksum-style box once it takes a while; the one *N files already exist* question; the `file.write` veto asked of every target first; the files `job.refused` offered *As root* in one question and `rerun` through the root helper; a vetoed `before` said in a toast; untagging what was done; every panel read again, one landing on `location`; the first eight failures in a box; a settings section's values kept and saved. `plugins/encryption/navigator_plugin_encryption/operations.py` is the example |
| `await manager.multi_rename(panel, items=, rule=)` | Alt+A's box over your own `navigator.lib.file_ops.multirename.Item`s (an `mtime` of your choosing feeds `[Y]`...`[s]`, and `fields={name: text}` feeds `[F:name]`), beginning with your `multirename.Rule`, which is not kept as the box's own. Preview, checks, the `file.rename` hook and Undo are the box's |
| `manager.show_listing(panel, title, entries, keep_order=)` | Shows `entries` (each made by `navigator.lib.drives.listing.entry_at(path, path.parent)`) in `panel` as a *Find:* listing titled `title`; `..` goes back to where the panel was |

Syntax highlighting needs no host call: install a Pygments lexer through Pygments' own `pygments.lexers` entry point,
and name it in a `highlight.ini` layer.

## Publishing a plugin

1. Build its wheel (`python -m build` in its project) and publish it: on PyPI (`twine upload`, the distribution named
   `navigator-plugin-<id>` by convention), or as an asset of a GitHub release.
2. Open a pull request on Navigator's repository adding `plugin-index/entries/<id>.toml`
   ([plugin-index/README.md](plugin-index/README.md) is the whole procedure):

   ```toml
   source = "pypi:navigator-plugin-<id>"        # or "github:<owner>/<repo>"
   maintainers = ["Your Name <you@example.org>"]
   reviewed = "1.0.0"                           # the release the index's maintainers read
   ```

   Its workflow checks the wheel and prints a report: the manifest names the id and the version, the generated markup is
   current, the plugin does not require Navigator itself, and its dependencies install beside Navigator's own.
   Once a maintainer has read the code and merged the request, the release is in the index by the next build.
3. A later release is listed once a pull request raises `reviewed` to it.

Do not list `navigator-fm` among a plugin's dependencies: a plugin runs inside Navigator, and the index refuses one
that would install a second copy.

## Not yet possible

- Help pages of a plugin in the contents page.
- A plugin saying it needs another. A plugin that uses another's API tries to import it and does without it when
  that fails: the assistant plugin adds *Suggest message* to the git plugin's Commit window only when
  `navigator_plugin_git.api` imports (`plugins/git/navigator_plugin_git/api.py`, whose docstring says how to add
  a message source).

The design notes are in `.claude/skills/navigator-plugins/SKILL.md`.
