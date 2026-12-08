<!-- source: 6b5688c2e2ed -->
# Pogovorna okna in kontrolniki

Pogovorno okno je [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): modalno okno z okvirjem
na sredini zaslona, z vrsto gumbov in odgovorom. Ta stran ga sestavi, zažene in prebere, kaj odgovori.

## Pogovorno okno v oznakah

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

- `modal_width`/`modal_height` določata velikost okna; osnovni razred ga postavi na sredino.
- Brez vrstice `buttons:` pogovorno okno spodaj pokaže gumba OK in *Prekliči*.
- Tab gre skozi kontrolnike v vrstnem redu drevesa, lastni gumbi pogovornega okna pridejo zadnji. Alt+črka doseže
  kontrolnik, katerega napis to črko označi z `~`.

## Kontrolniki

| Kontrolnik | Kaj hrani |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, prelomljen z `wrap: True`; nikoli ne dobi fokusa |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | napis, katerega črka `~X~` da fokus kontrolniku `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | eno vrstico besedila, `value`; `password: True` kaže `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` in neobvezen gumb zgodovine v vrsti; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` je množica bitov, bit *i* za postavko *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` je indeks izbrane postavke |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; odda `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` in `cursor` |

Enovrstični kontrolniki (`Label`, `InputLine`, `Field`, `StaticText`) so privzeto visoki eno vrstico; pod njimi ne
pišite `height: 1`.

### Zgodovina

`history_id` na kontrolniku `Field` doda gumb `▐↓▌`, ki spusti seznam vrstic, prej vpisanih v polja s tem id-jem. OK
vrstico zapiše, *Prekliči* ne. Id-ji so navadni nizi, skupni vsem pogovornim oknom:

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

Stalen seznam namesto zgodovine: nastavite polju `choices` iz Pythona (`self.target.choices = ["/", "/tmp"]`).

## Gumbi

`buttons:` izbere vrsto gumbov, ki jo pogovorno okno pokaže:

| `buttons` | Vrsta | Odgovori |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (privzeto) | OK, Prekliči | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Prekliči, Pomoč | kot zgoraj |
| `"yes-no"` | Da, Ne | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Da, Ne, Prekliči | `True`, `False`, `None` |
| `"none"` | nič | kar povedo lastni gumbi pogovornega okna |

Drugi gumbi: napišite `buttons: "none"`, postavite svoje v
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) in jih naštejte v `buttons_row`,
da v vrstnem redu tipke Tab pridejo zadnji.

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

- `default: True` je gumb, ki ga Enter pritisne, kjer koli je fokus.
- `command:` naredi, da gumb namesto klika zahteva ukaz, tako kot bi ga njegova tipka.
- `prompt` je sporočilo nad gumbi; pokaže se le, dokler ni prazno.

## Zagon pogovornega okna

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) pokaže pogovorno okno in vrne
njegov odgovor, ko se zapre. **Obravnavalnik ga zažene in se vrne; nikoli ga ne čaka z `await`**, ker obravnavalnik
drži zanko, ki bi pogovorno okno izrisala. Če to poskusite, `execute()` sproži izjemo.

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

Okno s sporočilom ne potrebuje lastnega dokumenta:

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

## Pogovorno okno, sestavljeno v Pythonu, zagnano brez zaslona

Enako deluje tudi povsem brez oznak. Otroci pogovornega okna obdržijo geometrijo, ki jo dobijo:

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

## Preverjanje vnosa

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) se vpraša, preden OK zapre pogovorno
okno. Vrnite False, da ostane odprto s tem, kar je uporabnik vpisal; zakaj, povejte sami.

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

Vprašanje pred opustitvijo (Esc, ikona za zapiranje, klik zunaj) sta
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) in
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), isti par, kot ga ima okno
(glejte [Okna in meniji](10-windows-and-menus.md#vprašanje-pred-zapiranjem)).

Iz Pythona [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) zapre pogovorno okno s
tem odgovorom.

## Štiri pravila

- **Obravnavalnik pogovorno okno zažene; nanj ne čaka.** `self.spawn(self.work())`, nato `await dialog.execute()`
  znotraj `work`.
- **Geometrija pogovornega okna je vezana.** Nastavite `modal_width`/`modal_height`, nikoli `width`/`height`:
  dobesedna velikost se ob prikazu pogovornega okna prepiše na cel zaslon, prirejanje čez vezavo osnovnega razreda pa
  sproži izjemo.
- **Kontrolniki izpeljanega pogovornega okna so v drevesu za gumbi osnovnega razreda.** `Dialog` premakne lastne gumbe
  na konec vrstnega reda tipke Tab; pogovorno okno z lastnimi gumbi jih našteje v `buttons_row`.
- **Učinki sodijo v `mounted()`, ne v `__init__`**, ker se pogovorno okno ob zaprtju odstrani, to pa jih zavrže.

## Postavitve

Postavitev razporedi svoje otroke; ti ne dobijo `x`/`y`/`anchors`. Vsak otrok zahteva prostor s slogovnimi namigi:
`basis` (celice), `grow` (delež preostanka, privzeto 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` in `StackLayout` so v `navml/widgets/layout/`.
