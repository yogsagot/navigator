<!-- source: 720aa5a61f92 -->
# Tapahtumat, komennot ja näppäimet

Syöte kulkee alaspäin kohdistettuun widgetiin; widgetin omat tapahtumat kulkevat siitä ylöspäin. Komento on
tapahtuma, jota käyttäjä pyytää näppäimellä, valikosta tai painikkeella, olipa näppäimistön kohdistus missä tahansa.

## Tapahtumat ja niiden käsittelijät

[`Event`](../../reference/navkit/events.md#event) on jäädytetty dataclass. Sen käsittelijän nimi johdetaan luokan
nimestä: poista `Event`, muunna loput snake_case-muotoon ja lisää eteen `on_`.

| Tapahtuma | Käsittelijä |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (oma) | `on_click` |
| `MakeDirectory` (komento) | `on_make_directory` |

Jokainen käsittelijä on `async def` ja palauttaa `True`, kun se on käsitellyt tapahtuman.

## Omien tapahtumien lähettäminen

Esittele tapahtuma, luettele se widgetin `emits`-määrityksessä ja lähetä se metodilla
[`emit()`](../../reference/navkit/widget.md#widgetemit). Tapahtuma menee ensin widgetille itselleen, sitten
jokaiselle esivanhemmalle ja lopuksi sovellukselle, ja se pysähtyy ensimmäiseen käsittelijään, joka palauttaa `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

Merkintäkieli kytkee lapsen tapahtuman metodiin lapsen id:n perusteella: `on_<id>_<event>` (katso
[`.nml`-kieli](07-nml-syntax.md)).

## Komennot

[`Command`](../../reference/navkit/commands.md#command) on tapahtuma, jolla on `title` valikkoja ja näppäinriviä
varten. Se lähetetään kohdistetusta widgetistä ulospäin, joten **komennon suorittaa lähin widget, jolla on
käsittelijä**, riippumatta siitä, kuka näppäimen sitoi.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## Näppäintaulukot

Widgetin `keys` kuvaa näppäinmääritykset komennoiksi. Kun näppäin saapuu kohdistuspolulla olevaan widgetiin, sen
taulukosta haetaan ennen sen `on_key`-metodia. Taulukot yhdistyvät luokkahierarkiassa alaspäin, ja aliluokan sidos
voittaa.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **Näppäinmääritykset** kirjoitetaan pienillä kirjaimilla, muuntonäppäimet järjestyksessä `ctrl+alt+shift+super`;
  välilyönti on `space`, `+` on `plus`. Näppäinyhdistelmäsarja (chord) on välilyönnillä erotettuja näppäimiä:
  `"ctrl+k b"`. Määritys, joka ei voi vastata mitään näppäintä, hylätään jo luokkaa luotaessa.
- **Komento, jota kukaan ei käsittele, on poissa käytöstä**, ja käytöstä poistetun komennon näppäin kulkee eteenpäin
  ikään kuin sitä ei olisi sidottu.
- **Lähin käsittelijä päättää.** Korvaa [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)
  kertoaksesi, miksi ei (harmaana näkyvä valikon kohta tai näppäinrivin kohta näyttää syyn työkaluvihjeenä);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) on `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) palauttaa päälle/pois-kytkimelle `True`/`False`, jonka
  valikko näyttää valintamerkkinä, ja kaikelle muulle `None`.
- Lue nämä reaktiivisesta tilasta: valikot ja näppäinrivi kysyvät niitä joka ruudulla.

Merkintäkielessä taulukko on juuren `keys:`-lohko:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Sovelluksen taulukko

`Application.keys` tarkistetaan ennen yhtäkään widgetiä näppäimille, joiden on toimittava kaikkialla, ja **se väistyy,
kun modaalinen ikkuna on auki**. Sovelluksen oma `on_key` näkee näppäimen tämän taulukon jälkeen ja ennen widgetejä.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## Komennon suorittaminen koodista

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) pyytää komentoa ikään kuin
sen näppäintä olisi painettu; valikon kohdat ja näppäinrivin painikkeet kutsuvat sitä.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) ja
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) vastaavat siihen, mitä valikon täytyy
näyttää.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Näppäinrivi

Navigatorin näppäinrivi luetaan sidoksista: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) on
jokainen näppäin, joka pyytää komentoa siitä kohdasta, jossa näppäimistön kohdistus nyt on, lähin ensin.
[`key_label()`](../../reference/navkit/commands.md#key_label) kirjoittaa näppäimen näytettävään muotoon, ja
[`key_for()`](../../reference/navkit/commands.md#key_for) löytää näppäimen, joka suorittaa komennon.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

Näppäinrivi näyttää siis *F3 View* -kohdan kokonaan ja *F4 Edit* -kohdan harmaana. Näppäimet, jotka widget ottaa
vastaan ilman taulukkoa (luettelon Space, tilan nuolinäppäimet), tarjotaan näppäinriville metodilla
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) `(label, caption)`-pareina. Jokainen näppäinvihje
kuuluu näppäinriville, ei koskaan ikkunan kehykseen.
