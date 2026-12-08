<!-- source: e62469c39342 -->
# Հավելում գրելը

Հավելումը `plugin.toml` ֆայլ ունեցող Python փաթեթ է, որը բեռնվում է Navigator-ի գործարկման ժամանակ։ Այս էջը մեկ
հավելում կառուցում է զրոյից մինչև թեստավորված հրաման. [PLUGINS.md](../../../PLUGINS.md) ֆայլը լիարժեք տեղեկատու է
այն մասին, թե ինչ կարող է գրանցել հավելումը, իսկ
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) և
[`plugins/git`](../../../plugins/git/README.md) աշխատող հավելումներ են։

## Սկսեք կմախքից

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Պահոցի պատճենից `nav` հրամանը `./venv/bin/python -m navigator` է։ Այն նախագիծը, որը գրում է հրամանը.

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

Navigator-ը կարդում է այն՝ առանց հավելումը ներմուծելու, ուստի անջատված կամ անհամատեղելի հավելումը երբեք չի
գործարկվում։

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

## Հավելման դասը

`entry` դաշտը անվանում է [`Plugin`](../../reference/navigator/plugin.md#plugin) դասի ենթադաս։ Բոլոր երեք մեթոդներն
ընտրովի են.

- `register()` մեթոդն աշխատում է գործարկման ժամանակ՝ ցանկացած էկրանից առաջ. բաժանորդագրվեք հուկերին, գրանցեք
  հրամաններ և պատուհանների տեսակներ։
- `start(app)` մեթոդն աշխատում է, երբ աշխատասեղանն արդեն նկարված է. ավելացրեք մենյուի կետեր և ստեղներ։
- `stop(app)` մեթոդն աշխատում է դուրս գալիս։

Այն ամենը, ինչ արվում է `self.host` օբյեկտի (որը [`Host`](../../reference/navigator/lib/plugins/README.md#host) է)
միջոցով, հետ է շրջվում, երբ հավելումը կանգնում է կամ ձախողվում, ուստի `stop` մեթոդը հազվադեպ է անելիք ունենում։

Հավելում՝ կարգավորումով, մենյուի կետի և ստեղնի վրա հրամանով, և հուկով, որը մերժում է ջնջումը.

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

Նշումներ.

- `register_command` մեթոդը նախատեսված է այն հրամանի համար, որը ոչ մի վիջեթ չի մշակում. մշակիչն է
  `async def handler(app, command)`։ Փոխանցեք `refusal=lambda app, command: "..."`՝ այն պատճառով մոխրագույն
  դարձնելու համար։
- `register_keys` մեթոդը լրացնում է միայն ազատ ստեղները, և օգտատիրոջ սեփական կցումները հաղթում են։ Կցեք
  `type(app)` դասին այն ստեղնի համար, որն աշխատում է ամենուր, կամ վիջեթի դասին (`Manager`, `FileEditor`)՝ այն
  ստեղնի համար, որն աշխատում է այնտեղ։
- Հավելմանը պատկանող յուրաքանչյուր անուն սկսվում է `plugin_<id>` նախածանցով. կարգավորումների բաժիններ, աղյուսակներ,
  ոճերի աղյուսակներ, պատուհանների տեսակներ։
- Յուրաքանչյուր մակագրության համար օգտագործեք `navkit.i18n.tr` ֆունկցիան և կատալոգները տրամադրեք `locales/`
  թղթապանակում։
- Հուկերը, դրանց տվյալները և թե որոնց կարելի է վետո դնել, թվարկված են
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) ֆայլում։

Այն կանոնները, որոնց հետևում է յուրաքանչյուր մշակիչ, Navigator-ի սեփականն են. `async def` մշակիչներ, ոչ մի
սկավառակ կամ ցանց ցիկլում (`asyncio.to_thread`), երկխոսության պատուհանը սկսվում է `spawn` մեթոդով, այլ ոչ թե
սպասվում։

## Նշագրում

Հավելումը կարող է պարունակել `.nml` բաղադրիչներ (կմախքի `hello_dialog/` թղթապանակը)։ Navigator-ը հավելումը
բեռնելիս երբեք նշագրում չի կոմպիլյացնում, ուստի գեներացված կեսերը տրամադրվում են դրա հետ միասին.

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Բեռնումը

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Այլ տեղեր, որտեղ Navigator-ը փնտրում է. `plugins/` թղթապանակը `navigator.ini` ֆայլի կողքին (մեկ թղթապանակ
յուրաքանչյուր հավելման փաթեթի համար), այն հավելումները, որոնք `nav plugin install` հրամանը դրել է
`~/.local/share/navigator/plugins/` թղթապանակում, և տեղադրված փաթեթները, որոնք ունեն `navigator.plugins` մուտքի
կետ։ Հավելումը, որը չի ներմուծվում կամ բացառություն է նետում, դուրս է թողնվում, իսկ սխալը գրվում է `errors.log`
ֆայլում և ցուցադրվում ծանուցմամբ. այն երբեք չի կանգնեցնում Navigator-ը։

## `nav plugin check`

Գործարկեք այն յուրաքանչյուր թողարկումից առաջ. CI-ը նույնպես պետք է գործարկի։

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Յուրաքանչյուր խնդիր մեկ տող է. *error*՝ այն բանի համար, ինչը խանգարում է հավելման բեռնմանը կամ ցուցակում
հայտնվելուն, *warning*՝ մնացածի համար. սխալի դեպքում ելքի կարգավիճակը 1 է։

## Հավելման թեստավորումը

[`navigator.testing`](../../reference/navigator/testing.md) մոդուլին pytest պետք չէ։
[`Sandbox`](../../reference/navigator/testing.md#sandbox) դասը բոլոր XDG թղթապանակները, կարգավորումները, տվյալների
բազան և հուկերը դնում է ժամանակավոր վիճակի մեջ, իսկ [`plugin_app()`](../../reference/navigator/testing.md#plugin_app)
ֆունկցիան կառուցում է Navigator կեղծ տերմինալի վրա՝ հավելումը բեռնված իրական բեռնիչով։ `run_app` ֆունկցիան
գործարկում է հավելումը և վերջում կանգնեցնում այն։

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

Նույնը՝ գործարկված օրինակային հավելման վրա. F8-ը պաշտպանված ֆայլի վրա մերժվում է, և ֆայլը մնում է։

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

[Թեստավորում](16-testing.md) էջը նկարագրում է `run_app`, `Until` և մյուս սպասումները։

## Հրապարակումը

Կառուցեք wheel-ը (`python -m build`), հրապարակեք այն PyPI-ում կամ GitHub-ի թողարկումում և բացեք pull request, որն
ավելացնում է `plugin-index/entries/<id>.toml` ֆայլը. դրանից հետո `nav plugin install <id>` հրամանը գտնում է այն։
Քայլերը նկարագրված են [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) ֆայլում։
