<!-- source: e62469c39342 -->
# Laajennuksen kirjoittaminen

Laajennus on Python-paketti, jossa on `plugin.toml` ja joka ladataan Navigatorin käynnistyessä. Tämä sivu rakentaa
laajennuksen tyhjästä testatuksi komennoksi asti; [PLUGINS.md](../../../PLUGINS.md) on täydellinen viite siitä, mitä
laajennus voi rekisteröidä, ja [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py)
sekä [`plugins/git`](../../../plugins/git/README.md) ovat toimivia laajennuksia.

## Aloita rungosta

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Lähdekoodikopiossa `nav` on `./venv/bin/python -m navigator`. Projekti, jonka se kirjoittaa:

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

Navigator lukee sen tuomatta laajennusta, joten pois käytöstä otettu tai yhteensopimaton laajennus ei koskaan
suoritu.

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

## Laajennusluokka

`entry` nimeää [`Plugin`](../../reference/navigator/plugin.md#plugin)-aliluokan. Kaikki kolme metodia ovat
valinnaisia:

- `register()` ajetaan käynnistyksessä ennen ensimmäistäkään näyttöä: tilaa koukut, rekisteröi komennot ja
  ikkunatyypit.
- `start(app)` ajetaan, kun työpöytä on piirretty: lisää valikon kohdat ja näppäimet.
- `stop(app)` ajetaan lopetettaessa.

Kaikki, mikä tehdään `self.host`-olion (eli [`Host`](../../reference/navigator/lib/plugins/README.md#host)) kautta,
perutaan, kun laajennus pysähtyy tai epäonnistuu, joten `stop`-metodilla on harvoin tekemistä.

Laajennus, jolla on asetus, komento valikon kohdassa ja näppäimessä sekä koukku, joka kieltäytyy poistosta:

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

Huomioita:

- `register_command` on komennolle, jota mikään widget ei käsittele; käsittelijä on `async def handler(app, command)`.
  Anna `refusal=lambda app, command: "..."`, niin komento näkyy harmaana syyn kera.
- `register_keys` täyttää vain vapaat näppäimet, ja käyttäjän omat näppäinsidokset voittavat. Sido `type(app)`:iin
  näppäin, joka toimii kaikkialla, tai widget-luokkaan (`Manager`, `FileEditor`) näppäin, joka toimii siellä.
- Jokainen laajennuksen omistama nimi alkaa `plugin_<id>`-etuliitteellä: asetusosiot, taulut, tyylitiedostot, ikkunatyypit.
- Käytä `navkit.i18n.tr`:ää jokaiselle otsikolle ja toimita käännösluettelot hakemistossa `locales/`.
- Koukut, niiden sisällöt ja se, mitkä niistä voi estää, on lueteltu tiedostossa [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Säännöt, joita jokainen käsittelijä noudattaa, ovat Navigatorin omat: `async def` -käsittelijät, ei levyä eikä verkkoa
silmukassa (`asyncio.to_thread`), valintaikkuna käynnistetään `spawn`-kutsulla eikä sitä odoteta.

## Merkintäkieli

Laajennuksessa voi olla `.nml`-komponentteja (rungon `hello_dialog/`). Navigator ei koskaan käännä merkintää ladatessaan
laajennusta, joten generoidut puoliskot toimitetaan sen mukana:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Lataaminen

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Muut paikat, joista Navigator etsii: `plugins/` `navigator.ini`:n vieressä (hakemisto kutakin laajennuspakettia
kohden), laajennukset, jotka `nav plugin install` on asentanut hakemistoon `~/.local/share/navigator/plugins/`, sekä
asennetut paketit, joilla on `navigator.plugins`-sisääntulokohta (entry point). Laajennus, jonka tuonti epäonnistuu
tai joka nostaa poikkeuksen, jätetään pois, virhe kirjataan `errors.log`-tiedostoon ja näytetään ilmoitus; se ei
koskaan pysäytä Navigatoria.

## `nav plugin check`

Aja se ennen jokaista julkaisua; myös CI:n kannattaa ajaa se.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Jokainen ongelma on yksi rivi: *error* sille, mikä estää laajennuksen lataamisen tai listaamisen, *warning* muulle;
paluuarvo on 1, jos löytyy virhe.

## Testaaminen

[`navigator.testing`](../../reference/navigator/testing.md) ei tarvitse pytestiä.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) panee jokaisen XDG-hakemiston, asetukset, tietokannan ja
koukut kertakäyttöiseen tilaan, ja [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) rakentaa
Navigatorin valepäätteelle laajennus oikealla lataajalla ladattuna. `run_app` käynnistää laajennuksen ja pysäyttää sen
lopussa.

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

Sama esimerkkilaajennusta vastaan ajettuna: F8 suojatun tiedoston kohdalla torjutaan, ja tiedosto säilyy.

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

[Testaus](16-testing.md) käsittelee `run_app`-funktion, `Until`-ehdon ja muut odotukset.

## Julkaiseminen

Rakenna wheel-paketti (`python -m build`), julkaise se PyPI:ssä tai GitHub-julkaisussa ja avaa pull request, joka lisää
tiedoston `plugin-index/entries/<id>.toml`; sen jälkeen `nav plugin install <id>` löytää sen. Vaiheet ovat tiedostossa
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
