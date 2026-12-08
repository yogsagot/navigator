<!-- source: e62469c39342 -->
# Ein Plugin schreiben

Ein Plugin ist ein Python-Paket mit einer `plugin.toml`, das beim Start von Navigator geladen wird. Diese Seite baut
eines von null bis zu einem getesteten Befehl auf; [PLUGINS.md](../../../PLUGINS.md) ist die vollständige Referenz
dessen, was ein Plugin registrieren kann, und
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) und
[`plugins/git`](../../../plugins/git/README.md) sind funktionierende Beispiele.

## Mit dem Gerüst beginnen

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

In einem Checkout ist `nav` gleich `./venv/bin/python -m navigator`. Das Projekt, das es anlegt:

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

Navigator liest sie, ohne das Plugin zu importieren; ein deaktiviertes oder inkompatibles Plugin läuft also nie.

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

## Die Plugin-Klasse

`entry` nennt eine Unterklasse von [`Plugin`](../../reference/navigator/plugin.md#plugin). Alle drei Methoden sind
optional:

- `register()` läuft beim Start, vor jedem Bildschirm: Hooks abonnieren, Befehle und Fensterarten registrieren.
- `start(app)` läuft, sobald der Desktop gezeichnet ist: Menüeinträge und Tasten hinzufügen.
- `stop(app)` läuft beim Beenden.

Alles, was über `self.host` (einen [`Host`](../../reference/navigator/lib/plugins/README.md#host)) getan wird, wird
rückgängig gemacht, wenn das Plugin stoppt oder fehlschlägt; `stop` hat also selten etwas zu tun.

Ein Plugin mit einer Einstellung, einem Befehl auf einem Menüeintrag und einer Taste sowie einem Hook, der ein Löschen
ablehnt:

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

Hinweise:

- `register_command` ist für einen Befehl, den kein Widget behandelt; der Handler ist `async def handler(app, command)`.
  Übergeben Sie `refusal=lambda app, command: "..."`, um ihn mit einem Grund auszugrauen.
- `register_keys` belegt nur freie Tasten, und die eigenen Tastenbelegungen des Benutzers haben Vorrang. Binden Sie
  auf `type(app)` für eine Taste, die überall wirkt, oder auf eine Widget-Klasse (`Manager`, `FileEditor`) für eine,
  die dort wirkt.
- Jeder Name, der dem Plugin gehört, beginnt mit `plugin_<id>`: Einstellungsabschnitte, Tabellen, Stylesheets,
  Fensterarten.
- Verwenden Sie `navkit.i18n.tr` für jede Beschriftung, und liefern Sie Kataloge in `locales/` mit.
- Die Hooks, ihre Nutzdaten und welche ein Veto erlauben, stehen in
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Die Regeln, die jeder Handler einhält, sind die von Navigator selbst: `async def`-Handler, keine Festplatten- oder
Netzwerkzugriffe auf der Schleife (`asyncio.to_thread`), ein Dialog wird mit `spawn` gestartet statt erwartet.

## Markup

Ein Plugin darf `.nml`-Komponenten enthalten (das `hello_dialog/` des Gerüsts). Navigator kompiliert beim Laden eines
Plugins nie Markup, daher werden die generierten Hälften mitgeliefert:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Laden

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Weitere Orte, an denen Navigator sucht: `plugins/` neben `navigator.ini` (ein Verzeichnis je Plugin-Paket), die
Plugins, die `nav plugin install` in `~/.local/share/navigator/plugins/` abgelegt hat, und installierte Pakete mit
einem Entry Point `navigator.plugins`. Ein Plugin, dessen Import fehlschlägt oder das eine Ausnahme auslöst, wird
ausgelassen, mit dem Fehler in `errors.log` und einer Benachrichtigung; es hält Navigator nie an.

## `nav plugin check`

Führen Sie es vor jeder Veröffentlichung aus; die CI sollte es auch tun.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Jedes Problem ist eine Zeile: *error* für das, was das Plugin am Laden oder am Aufgeführtwerden hindert, *warning* für
den Rest; der Exit-Status ist 1 bei einem Fehler.

## Es testen

[`navigator.testing`](../../reference/navigator/testing.md) braucht kein pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) versetzt jedes XDG-Verzeichnis, die Einstellungen, die
Datenbank und die Hooks in einen Wegwerfzustand, und [`plugin_app()`](../../reference/navigator/testing.md#plugin_app)
baut einen Navigator auf einem Fake-Terminal, mit dem Plugin durch den echten Loader geladen. `run_app` startet das
Plugin und stoppt es am Ende.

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

Dasselbe gegen das Beispiel-Plugin: F8 auf einer geschützten Datei wird abgelehnt, und die Datei bleibt.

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

[Testen](16-testing.md) behandelt `run_app`, `Until` und die anderen Wartebedingungen.

## Veröffentlichen

Bauen Sie das Wheel (`python -m build`), veröffentlichen Sie es auf PyPI oder in einem GitHub-Release, und öffnen Sie
einen Pull Request, der `plugin-index/entries/<id>.toml` hinzufügt; danach findet es `nav plugin install <id>`. Die
Schritte stehen in [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
