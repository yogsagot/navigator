<!-- source: e62469c39342 -->
# Escribir un complemento

Un complemento é un paquete de Python cun `plugin.toml`, que se carga cando arranca Navigator. Esta páxina constrúe
un desde cero ata unha orde con probas; [PLUGINS.md](../../../PLUGINS.md) é a referencia completa do que pode
rexistrar un complemento, e
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) e
[`plugins/git`](../../../plugins/git/README.md) son complementos que funcionan.

## Partir do esqueleto

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Desde unha copia do repositorio, `nav` é `./venv/bin/python -m navigator`. O proxecto que escribe:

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

Navigator leo sen importar o complemento, así que un complemento desactivado ou incompatible nunca se executa.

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

## A clase do complemento

`entry` nomea unha subclase de [`Plugin`](../../reference/navigator/plugin.md#plugin). Os tres métodos son
opcionais:

- `register()` execútase ao inicio, antes de que haxa pantalla: subscribirse a hooks, rexistrar ordes e tipos de
  xanela.
- `start(app)` execútase cando o escritorio xa está pintado: engadir entradas de menú e teclas.
- `stop(app)` execútase á saída.

Todo o que se fai a través de `self.host` (un [`Host`](../../reference/navigator/lib/plugins/README.md#host))
desfaise cando o complemento se detén ou falla, así que `stop` raramente ten traballo.

Un complemento cun axuste, unha orde nunha entrada de menú e nunha tecla, e un hook (gancho) que rexeita unha
eliminación:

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

Notas:

- `register_command` é para unha orde que ningún widget manexa; o manexador é `async def handler(app, command)`.
  Pase `refusal=lambda app, command: "..."` para poñela en gris cun motivo.
- `register_keys` só ocupa teclas libres, e os atallos de teclado do propio usuario prevalecen. Vincule en
  `type(app)` unha tecla que funcione en todas partes, ou nunha clase de widget (`Manager`, `FileEditor`) unha que
  funcione alí.
- Todo nome que posúe o complemento comeza por `plugin_<id>`: seccións de configuración, táboas, follas de estilos,
  tipos de xanela.
- Use `navkit.i18n.tr` para cada título e inclúa os catálogos en `locales/`.
- Os hooks, os seus datos e cales se poden vetar están listados en
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

As regras que cumpre todo manexador son as do propio Navigator: manexadores `async def`, nada de disco nin rede no
bucle (`asyncio.to_thread`), e unha caixa de diálogo iníciase con `spawn` en vez de esperar por ela.

## Marcado

Un complemento pode conter compoñentes `.nml` (o `hello_dialog/` do esqueleto). Navigator nunca compila o marcado
cando carga un complemento, así que as metades xeradas distribúense con el:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Cargalo

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Outros lugares onde busca Navigator: `plugins/` xunto a `navigator.ini` (un directorio por paquete de complemento),
os complementos que `nav plugin install` puxo en `~/.local/share/navigator/plugins/`, e os paquetes instalados cun
punto de entrada `navigator.plugins`. Un complemento que non se pode importar ou que lanza unha excepción quédase
fóra, co erro en `errors.log` e unha notificación; nunca detén Navigator.

## `nav plugin check`

Execúteo antes de cada versión; a integración continua tamén debería.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Cada problema é unha liña, *error* para o que impide que o complemento se cargue ou se liste, *warning* para o resto;
o código de saída é 1 se hai un erro.

## Probalo

[`navigator.testing`](../../reference/navigator/testing.md) non necesita pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) pon todos os directorios XDG, a configuración, a base de
datos e os hooks nun estado desbotable, e [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) constrúe
un Navigator sobre un terminal falso co complemento cargado polo cargador real. `run_app` inicia o complemento e
deteno ao final.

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

O mesmo, executado co complemento de exemplo: F8 sobre un ficheiro protexido rexéitase, e o ficheiro queda.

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

[Probas](16-testing.md) trata `run_app`, `Until` e as outras esperas.

## Publicar

Constrúa a wheel (`python -m build`), publíquea en PyPI ou nunha versión de GitHub, e abra unha pull request que
engada `plugin-index/entries/<id>.toml`; despois `nav plugin install <id>` atópao. Os pasos están en
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
