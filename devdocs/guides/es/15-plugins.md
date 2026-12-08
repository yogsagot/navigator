<!-- source: e62469c39342 -->
# Escribir un complemento

Un complemento es un paquete de Python con un `plugin.toml`, que se carga cuando arranca Navigator. Esta página
construye uno desde cero hasta un comando con pruebas; [PLUGINS.md](../../../PLUGINS.md) es la referencia completa de
lo que un complemento puede registrar, y
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) y
[`plugins/git`](../../../plugins/git/README.md) son complementos que funcionan.

## Partir del esqueleto

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Desde una copia del repositorio, `nav` es `./venv/bin/python -m navigator`. El proyecto que escribe:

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

Navigator lo lee sin importar el complemento, de modo que un complemento desactivado o incompatible nunca se ejecuta.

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

## La clase del complemento

`entry` nombra una subclase de [`Plugin`](../../reference/navigator/plugin.md#plugin). Los tres métodos son
opcionales:

- `register()` se ejecuta al arrancar, antes de cualquier pantalla: suscribirse a hooks, registrar comandos y tipos de
  ventana.
- `start(app)` se ejecuta una vez pintado el escritorio: añadir elementos de menú y teclas.
- `stop(app)` se ejecuta a la salida.

Todo lo que se hace a través de `self.host` (un [`Host`](../../reference/navigator/lib/plugins/README.md#host)) se
deshace cuando el complemento se detiene o falla, así que `stop` rara vez tiene trabajo.

Un complemento con un ajuste, un comando en un elemento de menú y una tecla, y un hook que rechaza una eliminación:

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

- `register_command` es para un comando que ningún widget maneja; el manejador es `async def handler(app, command)`.
  Pase `refusal=lambda app, command: "..."` para mostrarlo en gris con un motivo.
- `register_keys` rellena solo teclas libres, y las asignaciones del propio usuario prevalecen. Asigne sobre
  `type(app)` una tecla que funcione en todas partes, o sobre una clase de widget (`Manager`, `FileEditor`) una que
  funcione allí.
- Todo nombre que posee el complemento empieza por `plugin_<id>`: secciones de ajustes, tablas, hojas de estilos,
  tipos de ventana.
- Use `navkit.i18n.tr` para cada texto e incluya los catálogos en `locales/`.
- Los hooks, sus datos y cuáles se pueden vetar se enumeran en
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Las reglas que cumple todo manejador son las de Navigator: manejadores `async def`, nada de disco ni de red en el
bucle (`asyncio.to_thread`), un cuadro de diálogo se inicia con `spawn` en vez de esperarlo.

## Marcado

Un complemento puede contener componentes `.nml` (el `hello_dialog/` del esqueleto). Navigator nunca compila el
marcado al cargar un complemento, así que las mitades generadas se distribuyen con él:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Cargarlo

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Otros lugares donde busca Navigator: `plugins/` junto a `navigator.ini` (un directorio por paquete de complemento),
los complementos que `nav plugin install` ha puesto en `~/.local/share/navigator/plugins/` y los paquetes instalados
con un punto de entrada `navigator.plugins`. Un complemento que no se puede importar o que lanza una excepción se deja
fuera, con el error en `errors.log` y una notificación emergente; nunca detiene Navigator.

## `nav plugin check`

Ejecútelo antes de cada publicación; la CI también debería hacerlo.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Cada problema es una línea, *error* para lo que impide que el complemento se cargue o aparezca en el índice,
*warning* para el resto; el código de salida es 1 cuando hay un error.

## Probarlo

[`navigator.testing`](../../reference/navigator/testing.md) no necesita pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) pone todos los directorios XDG, los ajustes, la base de datos
y los hooks en un estado desechable, y [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) construye un
Navigator sobre un terminal falso con el complemento cargado por el cargador real. `run_app` arranca el complemento y
lo detiene al final.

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

Lo mismo, ejecutado contra el complemento de ejemplo: F8 sobre un archivo protegido se rechaza, y el archivo se
queda.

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

[Pruebas](16-testing.md) trata `run_app`, `Until` y las demás esperas.

## Publicar

Construya el paquete wheel (`python -m build`), publíquelo en PyPI o en una versión de GitHub y abra una pull request
que añada `plugin-index/entries/<id>.toml`; después `nav plugin install <id>` lo encuentra. Los pasos están en
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
