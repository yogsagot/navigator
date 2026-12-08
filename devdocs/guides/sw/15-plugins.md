<!-- source: e62469c39342 -->
# Kuandika programu-jalizi

Programu-jalizi ni kifurushi cha Python chenye `plugin.toml`, kinachopakiwa Navigator inapoanza. Ukurasa huu
unajenga moja kutoka mwanzo hadi amri iliyojaribiwa; [PLUGINS.md](../../../PLUGINS.md) ndiyo marejeo kamili ya kile
programu-jalizi inaweza kusajili, na
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) na
[`plugins/git`](../../../plugins/git/README.md) ni programu-jalizi zinazofanya kazi.

## Anza kutoka kwa kiunzi

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Kutoka kwa nakala ya hazina (checkout), `nav` ni `./venv/bin/python -m navigator`. Mradi unaoandikwa:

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

Navigator huisoma bila kuingiza (import) programu-jalizi, hivyo programu-jalizi iliyozimwa au isiyooana haiendeshwi
kamwe.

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

## Darasa la programu-jalizi

`entry` hutaja darasa dogo (subclass) la [`Plugin`](../../reference/navigator/plugin.md#plugin). Mbinu zote tatu ni
za hiari:

- `register()` huendeshwa mwanzoni, kabla ya skrini yoyote: jisajili kwa hook, sajili amri na aina za madirisha.
- `start(app)` huendeshwa mara eneo-kazi limechorwa: ongeza vipengee vya menyu na vitufe.
- `stop(app)` huendeshwa wakati wa kutoka.

Kila kitu kinachofanywa kupitia `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host))
hutenduliwa programu-jalizi inaposimama au kushindwa, hivyo `stop` mara chache huwa na kazi ya kufanya.

Programu-jalizi yenye mpangilio, amri kwenye kipengee cha menyu na kitufe, na hook inayokataa ufutaji:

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

Maelezo:

- `register_command` ni kwa amri ambayo hakuna wijeti inayoishughulikia; kishughulikiaji ni
  `async def handler(app, command)`. Pitisha `refusal=lambda app, command: "..."` ili kuifanya kijivu pamoja na
  sababu.
- `register_keys` hujaza vitufe vilivyo huru tu, na njia za mkato za mtumiaji mwenyewe hushinda. Funga kwenye
  `type(app)` kwa kitufe kinachofanya kazi kila mahali, au kwenye darasa la wijeti (`Manager`, `FileEditor`) kwa
  kimoja kinachofanya kazi hapo.
- Kila jina ambalo programu-jalizi inamiliki huanza na `plugin_<id>`: sehemu za mipangilio, majedwali, laha za
  mitindo, aina za madirisha.
- Tumia `navkit.i18n.tr` kwa kila manukuu na usafirishe katalogi katika `locales/`.
- Hook, payload zao na zipi zinaweza kukataliwa (veto) zimeorodheshwa katika
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Kanuni ambazo kila kishughulikiaji hufuata ni za Navigator yenyewe: vishughulikiaji vya `async def`, hakuna diski
wala mtandao kwenye kitanzi (`asyncio.to_thread`), kisanduku cha mazungumzo kinachoanzishwa kwa `spawn` badala ya
kusubiriwa.

## Markup

Programu-jalizi inaweza kushikilia vijenzi vya `.nml` (`hello_dialog/` ya kiunzi). Navigator haikusanyi markup kamwe
inapopakia programu-jalizi, hivyo nusu zilizozalishwa husafirishwa pamoja nayo:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Kuipakia

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Mahali pengine Navigator hutafuta: `plugins/` kando ya `navigator.ini` (folda moja kwa kila kifurushi cha
programu-jalizi), programu-jalizi ambazo `nav plugin install` iliweka katika `~/.local/share/navigator/plugins/`, na
vifurushi vilivyosakinishwa vyenye entry point ya `navigator.plugins`. Programu-jalizi inayoshindwa kuingizwa au
inayotupa hitilafu huachwa nje, na hitilafu ikiwa katika `errors.log` pamoja na toast; kamwe haisimamishi Navigator.

## `nav plugin check`

Iendeshe kabla ya kila toleo; CI inapaswa kufanya hivyo pia.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Kila tatizo ni mstari, *error* kwa kile kinachozuia programu-jalizi kupakiwa au kuorodheshwa, *warning* kwa
mengine; hali ya kutoka ni 1 kukiwa na error.

## Kuijaribu

[`navigator.testing`](../../reference/navigator/testing.md) haihitaji pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) huweka kila folda ya XDG, mipangilio, hifadhidata na hook
katika hali ya kutupwa, na [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) hujenga Navigator kwenye
terminali bandia pamoja na programu-jalizi iliyopakiwa na kipakiaji halisi. `run_app` huanzisha programu-jalizi na
kuisimamisha mwishoni.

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

Hilohilo, likiendeshwa dhidi ya programu-jalizi ya mfano: F8 kwenye faili iliyolindwa hukataliwa, na faili inabaki.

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

[Majaribio](16-testing.md) inashughulikia `run_app`, `Until` na visubirio vingine.

## Kuchapisha

Jenga wheel (`python -m build`), ichapishe kwenye PyPI au toleo la GitHub, na fungua pull request inayoongeza
`plugin-index/entries/<id>.toml`; kisha `nav plugin install <id>` huipata. Hatua zimo katika
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
