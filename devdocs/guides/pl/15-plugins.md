<!-- source: e62469c39342 -->
# Pisanie wtyczki

Wtyczka to pakiet Pythona z plikiem `plugin.toml`, ładowany przy starcie Navigatora. Ta strona buduje jedną od zera
aż do przetestowanego polecenia; [PLUGINS.md](../../../PLUGINS.md) to pełny opis tego, co wtyczka może zarejestrować,
a [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) i
[`plugins/git`](../../../plugins/git/README.md) to działające przykłady.

## Zacznij od szkieletu

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

W kopii repozytorium `nav` to `./venv/bin/python -m navigator`. Projekt, który zostaje zapisany:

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

Navigator czyta go bez importowania wtyczki, więc wyłączona lub niezgodna wtyczka nigdy się nie uruchamia.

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

## Klasa wtyczki

`entry` wskazuje podklasę [`Plugin`](../../reference/navigator/plugin.md#plugin). Wszystkie trzy metody są
opcjonalne:

- `register()` działa przy starcie, przed jakimkolwiek ekranem: subskrybuje haki, rejestruje polecenia i rodzaje
  okien.
- `start(app)` działa, gdy pulpit jest już narysowany: dodaje pozycje menu i klawisze.
- `stop(app)` działa przy wychodzeniu.

Wszystko, co zrobiono przez `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)), zostaje
cofnięte, gdy wtyczka się zatrzymuje lub zawodzi, więc `stop` rzadko ma coś do zrobienia.

Wtyczka z ustawieniem, poleceniem w pozycji menu i pod klawiszem oraz hakiem, który odmawia usunięcia:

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

Uwagi:

- `register_command` służy poleceniu, którego nie obsługuje żaden widżet; procedura obsługi to
  `async def handler(app, command)`. Przekazanie `refusal=lambda app, command: "..."` wyszarza je z podanym powodem.
- `register_keys` wypełnia tylko wolne klawisze, a własne skróty klawiszowe użytkownika mają pierwszeństwo. Wiązanie
  na `type(app)` daje klawisz działający wszędzie, na klasie widżetu (`Manager`, `FileEditor`) taki, który działa
  tylko tam.
- Każda nazwa należąca do wtyczki zaczyna się od `plugin_<id>`: sekcje ustawień, tabele, arkusze stylów, rodzaje
  okien.
- Do każdego napisu należy używać `navkit.i18n.tr` i dostarczać katalogi w `locales/`.
- Haki, ich dane i to, które z nich można zawetować, wymienia [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Zasady, których przestrzega każda procedura obsługi, są takie same jak w samym Navigatorze: procedury obsługi
`async def`, żadnego dysku ani sieci w pętli (`asyncio.to_thread`), okno dialogowe uruchamiane przez `spawn`, a nie
oczekiwane.

## Znaczniki

Wtyczka może zawierać komponenty `.nml` (`hello_dialog/` w szkielecie). Navigator nigdy nie kompiluje znaczników
podczas ładowania wtyczki, więc wygenerowane połowy są dostarczane razem z nią:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Ładowanie

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Inne miejsca, w których Navigator szuka: `plugins/` obok `navigator.ini` (katalog na każdy pakiet wtyczki), wtyczki,
które `nav plugin install` umieścił w `~/.local/share/navigator/plugins/`, oraz zainstalowane pakiety z punktem
wejścia `navigator.plugins`. Wtyczka, której nie da się zaimportować lub która zgłasza wyjątek, zostaje pominięta,
a błąd trafia do `errors.log` i do powiadomienia; nigdy nie zatrzymuje Navigatora.

## `nav plugin check`

Należy go uruchamiać przed każdym wydaniem; CI również powinno.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Każdy problem to jeden wiersz: *error* (błąd) dla tego, co nie pozwala wtyczce się załadować lub trafić na listę,
*warning* (ostrzeżenie) dla reszty; przy błędzie kod wyjścia to 1.

## Testowanie

[`navigator.testing`](../../reference/navigator/testing.md) nie potrzebuje pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) umieszcza każdy katalog XDG, ustawienia, bazę danych i haki
w stanie jednorazowym, a [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) buduje Navigatora na
udawanym terminalu z wtyczką załadowaną przez prawdziwy mechanizm ładowania. `run_app` uruchamia wtyczkę i na końcu
ją zatrzymuje.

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

To samo, uruchomione na przykładowej wtyczce: F8 na chronionym pliku zostaje odrzucone, a plik pozostaje.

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

[Testowanie](16-testing.md) opisuje `run_app`, `Until` i pozostałe oczekiwania.

## Publikowanie

Należy zbudować wheel (`python -m build`), opublikować go w PyPI lub w wydaniu na GitHubie i otworzyć pull request
dodający `plugin-index/entries/<id>.toml`; wtedy `nav plugin install <id>` go znajdzie. Kroki opisuje
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
