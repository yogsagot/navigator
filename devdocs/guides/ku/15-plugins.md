<!-- source: e62469c39342 -->
# Nivîsandina pêvekekê

Pêvek pakêteke Python e bi `plugin.toml`-ekê, ku dema Navigator dest pê dike tê barkirin. Ev rûpel yekê ji nebûnê heta fermaneke ceribandî ava dike; [PLUGINS.md](../../../PLUGINS.md) referansa tevahî ya tiştên ku pêvekek dikare tomar bike (register) e, û [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) û [`plugins/git`](../../../plugins/git/README.md) pêvekên ku dixebitin in.

## Ji îskeletê dest pê bike

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Di checkouteke koda çavkaniyê de, `nav` `./venv/bin/python -m navigator` e. Projeya ku dinivîse:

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

Navigator wê bêyî importkirina pêvekê dixwîne, ji ber vê pêvekeke neçalak an ne-lihevhatî tu caran naxebite.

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

## Class-a pêvekê

`entry` subclass-eke [`Plugin`](../../reference/navigator/plugin.md#plugin) bi nav dike. Her sê metod vebijarkî ne:

- `register()` di destpêkê de dixebite, berî her dîmenderekê: li hookan abone bibe, ferman û cureyên paceyan tomar bike.
- `start(app)` dema sermaseya karê hat xêz kirin dixebite: tomarên menuyê û bişkojkan zêde bike.
- `stop(app)` dema derketinê dixebite.

Her tiştê ku bi rêya `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)-ek) tê kirin, dema pêvek radiweste an têk diçe tê betal kirin, ji ber vê `stop` kêm caran karekî wê heye.

Pêvekek bi mîhengekê, fermanekê li ser tomareke menuyê û bişkojkekê, û hookek ku jêbirinekê red dike:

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

Têbînî:

- `register_command` ji bo fermanekê ye ku tu widget wê bi rê ve nabe; handler `async def handler(app, command)` e. `refusal=lambda app, command: "..."` bide da ku ew bi sedemekê gewr bibe.
- `register_keys` tenê bişkojkên vala tije dike, û girêdanên bikarhêner bi xwe ser dikevin. Ji bo bişkojkeke ku li her derê dixebite li ser `type(app)` girê bide, an ji bo yekê ku tenê li wir dixebite li ser class-eke widgetê (`Manager`, `FileEditor`).
- Her navê ku pêvek xwediyê wê ye bi `plugin_<id>` dest pê dike: beşên mîhengan, tablo, pelên şêwazan (stylesheets), cureyên paceyan.
- Ji bo her sernavî `navkit.i18n.tr` bi kar bîne û katalogan di `locales/` de bi pêvekê re bişîne.
- Hook, payloadên wan û kîjan ji wan dikarin werin veto kirin di [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) de hatine rêzkirin.

Qaydeyên ku her handler diparêze yên Navigator bi xwe ne: handlerên `async def`, ne dîsk û ne tor li ser xeleka bûyeran (`asyncio.to_thread`), diyalogek bi `spawn` tê destpêkirin, ne bi await.

## Nîşankirin

Pêvekek dikare pêkhateyên `.nml` bigire (`hello_dialog/`-a îskeletê). Navigator dema pêvekekê bar dike tu caran nîşankirinê compile nake, ji ber vê nîvên çêkirî (generated) bi wê re tên şandin:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Barkirina wê

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Cihên din ku Navigator lê dinêre: `plugins/` li kêleka `navigator.ini` (ji bo her pakêta pêvekê peldankek), pêvekên ku `nav plugin install` xistine `~/.local/share/navigator/plugins/`, û pakêtên sazkirî yên ku entry pointa wan a `navigator.plugins` heye. Pêvekek ku importa wê têk diçe an îstîsnayekê davêje tê derxistin, bi çewtiyê di `errors.log` de û bi toastekê; ew tu caran Navigator ranawestîne.

## `nav plugin check`

Berî her weşanekê wê bixebitîne; divê CI jî wisa bike.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Her pirsgirêk rêzek e: *error* ji bo tiştê ku nahêle pêvek bê barkirin an di lîsteyê de bê nîşandan, *warning* ji bo yên mayî; heke errorek hebe, rewşa derketinê (exit status) 1 e.

## Ceribandina wê

[`navigator.testing`](../../reference/navigator/testing.md) ne hewceyî pytest e. [`Sandbox`](../../reference/navigator/testing.md#sandbox) her peldanka XDG, mîhengan, danegehê û hookan dixe rewşeke demkî ya ku paşê tê avêtin, û [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) Navigatorekê li ser termînaleke derewîn (fake) ava dike, bi pêveka ku barkerê rastîn bar kiriye. `run_app` pêvekê dide destpêkirin û di dawiyê de radiwestîne.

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

Heman tişt, li ser pêveka mînak: F8 li ser pelekî parastî tê red kirin, û pel dimîne.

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

[Ceribandin](16-testing.md) `run_app`, `Until` û awayên din ên li bendê mayînê vedigire.

## Weşandin

Wheel ava bike (`python -m build`), wê li PyPI an di weşaneke GitHub de biweşîne, û pull requesteke ku `plugin-index/entries/<id>.toml` zêde dike veke; paşê `nav plugin install <id>` wê dibîne. Gav di [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) de ne.
