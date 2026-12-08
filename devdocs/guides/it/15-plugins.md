<!-- source: e62469c39342 -->
# Scrivere un plugin

Un plugin è un pacchetto Python con un `plugin.toml`, caricato all'avvio di Navigator. Questa pagina ne costruisce uno
dal nulla fino a un comando testato; [PLUGINS.md](../../../PLUGINS.md) è il riferimento completo di ciò che un plugin
può registrare, e
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) e
[`plugins/git`](../../../plugins/git/README.md) sono plugin funzionanti.

## Partire dallo scheletro

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Da un checkout, `nav` è `./venv/bin/python -m navigator`. Il progetto che scrive:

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

Navigator lo legge senza importare il plugin, così un plugin disattivato o incompatibile non viene mai eseguito.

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

## La classe del plugin

`entry` indica una sottoclasse di [`Plugin`](../../reference/navigator/plugin.md#plugin). Tutti e tre i metodi sono
facoltativi:

- `register()` viene eseguito all'avvio, prima di qualsiasi schermata: iscriviti agli hook, registra comandi e tipi
  di finestra.
- `start(app)` viene eseguito una volta disegnato il desktop: aggiungi voci di menu e tasti.
- `stop(app)` viene eseguito all'uscita.

Tutto ciò che viene fatto tramite `self.host` (un [`Host`](../../reference/navigator/lib/plugins/README.md#host))
viene annullato quando il plugin si ferma o fallisce, quindi `stop` ha raramente qualcosa da fare.

Un plugin con un'impostazione, un comando su una voce di menu e un tasto, e un hook che rifiuta un'eliminazione:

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

Note:

- `register_command` serve per un comando che nessun widget gestisce; il gestore è
  `async def handler(app, command)`. Passa `refusal=lambda app, command: "..."` per renderlo grigio con un motivo.
- `register_keys` occupa solo i tasti liberi, e le assegnazioni dell'utente hanno la precedenza. Assegna su
  `type(app)` un tasto che funzioni ovunque, oppure su una classe di widget (`Manager`, `FileEditor`) uno che funzioni
  lì.
- Ogni nome che il plugin possiede inizia con `plugin_<id>`: sezioni delle impostazioni, tabelle, fogli di stile,
  tipi di finestra.
- Usa `navkit.i18n.tr` per ogni didascalia e distribuisci i cataloghi in `locales/`.
- Gli hook, i loro payload e quali possono ricevere un veto sono elencati in
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Le regole che ogni gestore rispetta sono quelle di Navigator stesso: gestori `async def`, niente disco né rete sul
ciclo degli eventi (`asyncio.to_thread`), una finestra di dialogo avviata con `spawn` anziché attesa.

## Markup

Un plugin può contenere componenti `.nml` (il `hello_dialog/` dello scheletro). Navigator non compila mai il markup
quando carica un plugin, quindi le metà generate vengono distribuite insieme ad esso:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Caricarlo

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Altri posti in cui Navigator cerca: `plugins/` accanto a `navigator.ini` (una directory per pacchetto di plugin), i
plugin che `nav plugin install` ha messo in `~/.local/share/navigator/plugins/`, e i pacchetti installati con un entry
point `navigator.plugins`. Un plugin che non si importa o solleva un'eccezione viene escluso, con l'errore in
`errors.log` e una notifica; non ferma mai Navigator.

## `nav plugin check`

Eseguilo prima di ogni rilascio; dovrebbe farlo anche la CI.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Ogni problema è una riga, *error* per ciò che impedisce al plugin di caricarsi o di essere elencato, *warning* per il
resto; lo stato di uscita è 1 in caso di errore.

## Testarlo

[`navigator.testing`](../../reference/navigator/testing.md) non richiede pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) mette ogni directory XDG, le impostazioni, il database e gli
hook in uno stato usa e getta, e [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) costruisce un
Navigator su un terminale finto con il plugin caricato dal vero caricatore. `run_app` avvia il plugin e lo ferma alla
fine.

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

Lo stesso, eseguito sul plugin di esempio: F8 su un file protetto viene rifiutato, e il file resta.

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

[Test](16-testing.md) tratta `run_app`, `Until` e le altre attese.

## Pubblicare

Costruisci la wheel (`python -m build`), pubblicala su PyPI o in una release di GitHub e apri una pull request che
aggiunge `plugin-index/entries/<id>.toml`; dopodiché `nav plugin install <id>` lo trova. I passi sono in
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
