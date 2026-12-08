<!-- source: 6b5688c2e2ed -->
# Valintaikkunat ja ohjausobjektit

Valintaikkuna on [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): kehystetty, keskitetty,
modaalinen ikkuna, jossa on painikerivi ja vastaus. Tällä sivulla rakennetaan valintaikkuna, suoritetaan se ja luetaan
sen vastaus.

## Valintaikkuna merkintäkielellä

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` määräävät ikkunan koon; kantaluokka keskittää sen.
- Ilman `buttons:`-riviä valintaikkunan alareunassa näkyvät OK ja Peruuta.
- Tab kulkee ohjausobjektien läpi puun järjestyksessä, valintaikkunan omat painikkeet viimeisinä. Alt+kirjain siirtyy
  ohjausobjektiin, jonka otsikossa kyseinen kirjain on merkitty `~`-merkeillä.

## Ohjausobjektit

| Ohjausobjekti | Mitä se sisältää |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, rivitettynä asetuksella `wrap: True`; ei koskaan saa kohdistusta |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | otsikko, jonka `~X~`-kirjain siirtää kohdistuksen sen `link`-kohteeseen |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | yksi tekstirivi, `value`; `password: True` näyttää `*`-merkkejä |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` ja valinnainen historiapainike rivissä; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` on bittijoukko, bitti *i* kohdalle *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` on valitun kohdan indeksi |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; lähettää `ClickEvent`-tapahtuman |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` ja `cursor` |

Yhden rivin ohjausobjektit (`Label`, `InputLine`, `Field`, `StaticText`) ovat oletuksena yhden rivin korkuisia; älä
kirjoita niiden alle `height: 1`.

### Historia

`Field`-kentän `history_id` lisää `▐↓▌`-painikkeen, joka avaa luettelon riveistä, jotka on aiemmin kirjoitettu saman
tunnisteen kenttiin. OK tallentaa rivin, Peruuta ei. Tunnisteet ovat tavallisia merkkijonoja, jotka ovat yhteisiä
kaikille valintaikkunoille:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

Kiinteä luettelo historian sijaan: aseta kentän `choices` Pythonista (`self.target.choices = ["/", "/tmp"]`).

## Painikkeet

`buttons:` valitsee, minkä painikerivin valintaikkuna näyttää:

| `buttons` | Rivi | Vastaukset |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (oletus) | OK, Peruuta | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Peruuta, Ohje | kuten yllä |
| `"yes-no"` | Kyllä, Ei | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Kyllä, Ei, Peruuta | `True`, `False`, `None` |
| `"none"` | ei mitään | mitä tahansa valintaikkunan omat painikkeet vastaavat |

Muut painikkeet: kirjoita `buttons: "none"`, sijoita omat painikkeesi
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)-riviin ja luettele ne
`buttons_row`-ominaisuudessa, jotta ne tulevat sarkainjärjestyksessä viimeisinä.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` on painike, jota Enter painaa riippumatta siitä, missä kohdistus on.
- `command:` saa painikkeen pyytämään komentoa, kuten sen näppäin tekisi, napsautustapahtuman lähettämisen sijaan.
- `prompt` on painikkeiden yläpuolella oleva viesti; se näkyy vain, kun se ei ole tyhjä.

## Valintaikkunan suorittaminen

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) näyttää valintaikkunan ja
palauttaa sen vastauksen, kun se suljetaan. **Käsittelijä käynnistää sen ja palaa; se ei koskaan odota sitä
(`await`)**, koska käsittelijä varaa silmukan, jonka pitäisi piirtää valintaikkuna. `execute()` nostaa poikkeuksen,
jos yrität.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

Viesti-ikkuna ei tarvitse omaa dokumenttiaan:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## Pythonissa rakennettu valintaikkuna, ajettuna ilman näyttöä

Sama toimii kokonaan ilman merkintäkieltä. Valintaikkunan lapset säilyttävät niille annetun geometrian:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## Validointi

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) kysytään ennen kuin OK sulkee
valintaikkunan. Palauta False, niin ikkuna pysyy auki käyttäjän kirjoittamine tietoineen; kerro syy itse.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

Kysyminen ennen hylkäämistä (Esc, sulkemiskuvake, napsautus ikkunan ulkopuolelle) hoidetaan metodeilla
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) ja
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), samalla parilla kuin
ikkunassa (katso [Ikkunat ja valikot](10-windows-and-menus.md#kysyminen-ennen-sulkemista)).

Pythonista [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) sulkee valintaikkunan
tällä vastauksella.

## Neljä sääntöä

- **Käsittelijä käynnistää valintaikkunan; se ei odota sitä.** `self.spawn(self.work())`, ja sitten
  `await dialog.execute()` metodin `work` sisällä.
- **Valintaikkunan geometria on sidottu.** Aseta `modal_width`/`modal_height`, ei koskaan `width`/`height`: kiinteä
  koko korvataan koko näytön kokoisella, kun valintaikkuna näytetään, ja sijoitus kantaluokan sidonnan päälle nostaa
  poikkeuksen.
- **Johdetun valintaikkunan ohjausobjektit tulevat puussa kantaluokan painikkeiden jälkeen.** `Dialog` siirtää omat
  painikkeensa sarkainjärjestyksen loppuun; valintaikkuna, jolla on omat painikkeet, luettelee ne
  `buttons_row`-ominaisuudessa.
- **Efektit kuuluvat metodiin `mounted()`, eivät `__init__`-metodiin**, koska valintaikkuna poistetaan sen sulkeutuessa
  ja poistaminen hävittää ne.

## Asettelut

Asettelu sijoittaa lapsensa; niille ei anneta `x`/`y`/`anchors`-arvoja. Kukin lapsi pyytää tilaa tyylivihjeillä:
`basis` (merkkisoluina), `grow` (osuus jäljelle jäävästä tilasta, oletuksena 1).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` ja `StackLayout` ovat hakemistossa
`navml/widgets/layout/`.
