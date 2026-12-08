<!-- source: e62469c39342 -->
# Escrevendo um plugin

Um plugin é um pacote Python com um `plugin.toml`, carregado quando o Navigator inicia. Esta página constrói um do
zero até um comando testado; [PLUGINS.md](../../../PLUGINS.md) é a referência completa do que um plugin pode
registrar, e
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) e
[`plugins/git`](../../../plugins/git/README.md) são plugins que funcionam.

## Comece pelo esqueleto

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Numa cópia do repositório, `nav` é `./venv/bin/python -m navigator`. O projeto que ele cria:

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

O Navigator o lê sem importar o plugin, de modo que um plugin desativado ou incompatível nunca roda.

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

## A classe do plugin

`entry` indica uma subclasse de [`Plugin`](../../reference/navigator/plugin.md#plugin). Os três métodos são
opcionais:

- `register()` roda na inicialização, antes de qualquer tela: inscreva-se em hooks, registre comandos e tipos de
  janela.
- `start(app)` roda assim que a área de trabalho é desenhada: adicione itens de menu e teclas.
- `stop(app)` roda na saída.

Tudo o que é feito por meio de `self.host` (um [`Host`](../../reference/navigator/lib/plugins/README.md#host)) é
desfeito quando o plugin para ou falha, então `stop` raramente tem algo a fazer.

Um plugin com uma configuração, um comando num item de menu e numa tecla, e um hook que recusa uma exclusão:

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

Observações:

- `register_command` é para um comando que nenhum widget trata; o tratador é `async def handler(app, command)`.
  Passe `refusal=lambda app, command: "..."` para deixá-lo acinzentado com um motivo.
- `register_keys` preenche só as teclas livres, e os atalhos de teclado do próprio usuário prevalecem. Vincule em
  `type(app)` para uma tecla que funcione em qualquer lugar, ou numa classe de widget (`Manager`, `FileEditor`) para
  uma que funcione ali.
- Todo nome que pertence ao plugin começa com `plugin_<id>`: seções de configurações, tabelas, folhas de estilos,
  tipos de janela.
- Use `navkit.i18n.tr` para todo rótulo e inclua catálogos em `locales/`.
- Os hooks, seus payloads e quais deles podem ser vetados estão listados em
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

As regras que todo tratador segue são as do próprio Navigator: tratadores `async def`, nada de disco ou rede no loop
(`asyncio.to_thread`), um diálogo iniciado com `spawn` em vez de aguardado.

## Marcação

Um plugin pode conter componentes `.nml` (o `hello_dialog/` do esqueleto). O Navigator nunca compila marcação ao
carregar um plugin, então as metades geradas vão junto com ele:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Carregando o plugin

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Outros lugares onde o Navigator procura: `plugins/` ao lado de `navigator.ini` (um diretório por pacote de plugin),
os plugins que `nav plugin install` colocou em `~/.local/share/navigator/plugins/` e os pacotes instalados com um
entry point `navigator.plugins`. Um plugin que falha ao ser importado ou lança uma exceção fica de fora, com o erro em
`errors.log` e uma notificação; ele nunca para o Navigator.

## `nav plugin check`

Execute-o antes de cada lançamento; a CI também deveria.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Cada problema é uma linha, *error* para o que impede o plugin de carregar ou de ser listado, *warning* para o resto;
o status de saída é 1 quando há um erro.

## Testando o plugin

[`navigator.testing`](../../reference/navigator/testing.md) não precisa do pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) põe todos os diretórios XDG, as configurações, o banco de
dados e os hooks num estado descartável, e [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) cria um
Navigator num terminal falso com o plugin carregado pelo carregador de verdade. `run_app` inicia o plugin e o para no
fim.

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

O mesmo, executado com o plugin de exemplo: F8 num arquivo protegido é recusado, e o arquivo fica.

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

[Testes](16-testing.md) cobre `run_app`, `Until` e as outras esperas.

## Publicando

Gere o wheel (`python -m build`), publique-o no PyPI ou numa release do GitHub e abra um pull request que adicione
`plugin-index/entries/<id>.toml`; então `nav plugin install <id>` o encontra. Os passos estão em
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
