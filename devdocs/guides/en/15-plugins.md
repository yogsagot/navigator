# Writing a plugin

A plugin is a Python package with a `plugin.toml`, loaded when Navigator starts. This page builds one from nothing to
a tested command; [PLUGINS.md](../../../PLUGINS.md) is the full reference of what a plugin can register, and
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) and
[`plugins/git`](../../../plugins/git/README.md) are working ones. What a plugin adds to F4's editor -- extensions,
commands, panes -- is [Extending the editor and the viewer](17-editor-extensions.md).

## Start from the skeleton

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

From a checkout, `nav` is `./venv/bin/python -m navigator`. The project it writes:

```
navigator-plugin-hello/
  pyproject.toml                 # builds the wheel; the navigator.plugins entry point
  navigator_plugin_hello/
    plugin.toml                  # what the plugin is
    __init__.py                  # the Plugin subclass plugin.toml names
    hello_dialog/                # a .nml component with its generated halves
    locales/                     # translations
    docs/en/README.md            # its F1 page
  tests/test_plugin.py
```

## `plugin.toml`

Navigator reads it without importing the plugin, so a disabled or incompatible plugin never runs.

```toml
id = "hello"                     # lower-case letters and digits: owns every name plugin_hello*
name = "Hello"
version = "0.1.0"
api = 1                          # navigator.plugin.API_VERSION it was written for
entry = "navigator_plugin_hello:HelloPlugin"
description = "Says hello"
license = "MIT"

[data]                           # what `nav plugin remove --purge` deletes
settings = true
tables = false
keybindings = false
```

## The plugin class

`entry` names a [`Plugin`](../../reference/navigator/plugin.md#plugin) subclass. All three methods are optional:

- `register()` runs at start, before any screen: subscribe to hooks, register commands and window kinds.
- `start(app)` runs once the desktop is painted: add menu items and keys.
- `stop(app)` runs on the way out.

Everything done through `self.host` (a [`Host`](../../reference/navigator/lib/plugins/README.md#host)) is undone
when the plugin stops or fails, so `stop` rarely has work to do.

A plugin with a setting, a command on a menu item and a key, and a hook that refuses an erase:

```python
from __future__ import annotations

from typing import Any, cast

from navkit.commands import Command
from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting


class HelloData(Section):
    """[plugin_hello] in navigator.ini."""

    name = "plugin_hello"
    title = "Hello"

    greeting: str = Setting("Hello from a plugin", doc="What the Hello box says")
    keep_mask: str = Setting("*.keep", doc="Names F8 refuses to erase")


def settings() -> HelloData:
    return cast(HelloData, getattr(SETTINGS, HelloData.name))


class ShowHello(Command):
    """Utilities > Hello: its title is what the command palette lists."""

    title = "Hello"


async def show_hello(app: Any, command: ShowHello) -> None:
    """Runs on the loop: start the dialog, never wait for it here."""
    from navml.widgets.dialog.dialog import Dialog

    app.shell.spawn(Dialog(title=tr("Hello"), prompt=settings().greeting, buttons="ok").execute(app))


def refuse_kept(call: Any) -> None:
    """file.erase, before: a match refuses the whole erase, and Navigator shows the reason."""
    import fnmatch

    kept = [source.name for source in call["sources"] if fnmatch.fnmatch(source.name, settings().keep_mask)]
    if kept:
        call.veto(tr("Kept: {names}").format(names=", ".join(kept)))


class HelloPlugin(Plugin):
    sections = (HelloData,)             # registered for it before register()

    def register(self) -> None:
        self.host.register_command(ShowHello, show_hello)
        self.host.on("file.erase", refuse_kept, phase="before")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.utilities, tr("~H~ello..."), ShowHello)
        self.host.register_keys(type(app), {"ctrl+shift+h": ShowHello})
```

Notes:

- `add_menu_item(app.shell.menu.utilities, ...)` lands in `Utilities > Plugins`: a plugin never adds to one of the
  menu bar's menus directly, so that installing plugins does not lengthen them. A game uses `add_game`, which puts it
  in `≡ > Games`.
- `register_command` is for a command no widget handles; the handler is `async def handler(app, command)`. Pass
  `refusal=lambda app, command: "..."` to grey it out with a reason.
- `register_keys` fills only free keys, and the user's own bindings win. Bind on `type(app)` for a key that works
  everywhere, or on a widget class (`Manager`, `FileEditor`) for one that works there.
- Every name the plugin owns starts with `plugin_<id>`: settings sections, tables, stylesheets, window kinds.
- Use `navkit.i18n.tr` for every caption and ship catalogues in `locales/`.
- Hooks, their payloads and which ones can be vetoed are listed in [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

The rules every handler keeps are Navigator's own: `async def` handlers, no disk or network on the loop
(`asyncio.to_thread`), a dialog started with `spawn` rather than awaited.

## Markup

A plugin may hold `.nml` components (the skeleton's `hello_dialog/`). Navigator never compiles markup when it loads a
plugin, so the generated halves ship with it:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Loading it

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Other places Navigator looks: `plugins/` beside `navigator.ini` (a directory per plugin package), the plugins
`nav plugin install` put in `~/.local/share/navigator/plugins/`, and installed packages with a `navigator.plugins`
entry point. A plugin that fails to import or raises is left out, with the error in `errors.log` and a toast; it
never stops Navigator.

## `nav plugin check`

Run it before every release; CI should too.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Each problem is a line, *error* for what stops the plugin loading or being listed, *warning* for the rest; the exit
status is 1 on an error.

## Testing it

[`navigator.testing`](../../reference/navigator/testing.md) needs no pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) puts every XDG directory, the settings, the database and the
hooks in a throwaway state, and [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) builds a Navigator on a
fake terminal with the plugin loaded by the real loader. `run_app` starts the plugin and stops it at the end.

```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(__file__).resolve().parent.parent / "navigator_plugin_hello"


def started(app) -> bool:
    return app.plugins.get("hello").state == "started"


def test_the_key_opens_the_box(tmp_path):
    with Sandbox(tmp_path):
        app = plugin_app(PACKAGE)
        seen = {}
        run_app(app, [
            Until(started),
            KeyEvent("h", ctrl=True, shift=True),
            Until(lambda a: a.modal is not None),
            lambda a: seen.update(prompt=str(a.modal.prompt)),
            KeyEvent("escape"),
        ])
        assert seen["prompt"] == "Hello from a plugin"
        assert app.plugins.get("hello").state == "stopped"
```

The same, run against the example plugin: F8 on a protected file is refused, and the file stays.

<!-- test -->
```python
from pathlib import Path

import navigator
from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(navigator.__file__).parent.parent / "examples/plugins/protect/navigator_plugin_protect"
files = Path("files").resolve()
files.mkdir()
(files / "notes.keep").write_text("keep me")


def started(app) -> bool:
    return app.plugins.get("protect").state == "started"


with Sandbox(Path("home").resolve()):
    app = plugin_app(PACKAGE, directory=files)
    toasts = []
    run_app(app, [
        Until(started),
        lambda a: setattr(a.shell, "toast", lambda text, **kw: toasts.append(text)),
        Until(lambda a: a.manager.left.items),
        KeyEvent("end"),                        # the cursor on notes.keep
        KeyEvent("f8"),
        Until(lambda a: a.modal is not None),   # the Delete box
        KeyEvent("enter"),
        Until(lambda a: toasts),
    ])

assert (files / "notes.keep").exists()
assert toasts == ["Protected: notes.keep"]
assert app.plugins.get("protect").state == "stopped"
```

[Testing](16-testing.md) covers `run_app`, `Until` and the other waits.

## Publishing

Build the wheel (`python -m build`), publish it on PyPI or a GitHub release, and open a pull request adding
`plugin-index/entries/<id>.toml`; then `nav plugin install <id>` finds it. The steps are in
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
