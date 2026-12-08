<!-- source: 6b5688c2e2ed -->
# Dialogbokse og kontrolelementer

En dialogboks er en [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): en modal boks med ramme,
centreret, med en række knapper og et svar. Denne side bygger en, kører den og læser, hvad den svarer.

## En dialogboks i markup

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

- `modal_width`/`modal_height` giver boksen dens størrelse; basisklassen centrerer den.
- Uden en `buttons:`-linje viser dialogboksen OK og Annuller nederst.
- Tab går gennem kontrolelementerne i træets rækkefølge, dialogboksens egne knapper sidst. Alt+bogstav når det
  kontrolelement, hvis tekst markerer bogstavet med `~`.

## Kontrolelementer

| Kontrolelement | Hvad det indeholder |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, ombrudt med `wrap: True`; får aldrig fokus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | en tekst, hvis `~X~`-bogstav giver fokus til dens `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | én linje tekst, `value`; `password: True` viser `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | en `Label`, en `InputLine` og en valgfri historikknap på række; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` er et bitsæt, bit *i* for punkt *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` er indekset på det valgte |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; udsender `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` og en `cursor` |

Kontrolelementer på én række (`Label`, `InputLine`, `Field`, `StaticText`) er som standard én række høje; skriv ikke
`height: 1` under dem.

### Historik

`history_id` på et `Field` tilføjer en `▐↓▌`-knap, der folder de linjer ud, som tidligere er skrevet i felter med
samme id. OK gemmer linjen; Annuller gør ikke. Id'er er almindelige strenge, der deles mellem dialogbokse:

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

En fast liste i stedet for en historik: sæt feltets `choices` fra Python (`self.target.choices = ["/", "/tmp"]`).

## Knapper

`buttons:` vælger den række, dialogboksen viser:

| `buttons` | Række | Svar |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (standard) | OK, Annuller | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Annuller, Hjælp | som ovenfor |
| `"yes-no"` | Ja, Nej | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ja, Nej, Annuller | `True`, `False`, `None` |
| `"none"` | intet | hvad dialogboksens egne knapper end siger |

Andre knapper: skriv `buttons: "none"`, læg dine egne i en
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) og angiv dem i `buttons_row`, så
de kommer sidst i tab-rækkefølgen.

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

- `default: True` er den knap, Enter trykker på, uanset hvor fokus er.
- `command:` får knappen til at bede om en kommando, som dens tast ville, i stedet for at udsende et klik.
- `prompt` er beskeden over knapperne; den vises kun, så længe den ikke er tom.

## At køre en dialogboks

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) viser dialogboksen og
returnerer dens svar, når den lukkes. **En handler starter den og returnerer; den venter aldrig på den med await**,
fordi handleren holder den løkke, der skulle tegne dialogboksen. `execute()` rejser en undtagelse, hvis du prøver.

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

En beskedboks behøver ikke sit eget dokument:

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

## En dialogboks bygget i Python, kørt headless

Det samme virker helt uden markup. Børn af en dialogboks beholder den geometri, de får:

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

## Validering

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) spørges, før OK lukker dialogboksen.
Returnér False for at holde den åben med det, brugeren har skrevet; forklar selv hvorfor.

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

At spørge før en afvisning (Esc, lukkeikonet, et klik udenfor) er
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) og
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), det samme par, som et
vindue har (se [Vinduer og menuer](10-windows-and-menus.md#at-spørge-før-lukning)).

Fra Python lukker [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) en dialogboks
med det svar.

## Fire regler

- **En handler starter en dialogboks; den venter ikke på den.** `self.spawn(self.work())`, og så
  `await dialog.execute()` inde i `work`.
- **En dialogboks' geometri er bundet.** Sæt `modal_width`/`modal_height`, aldrig `width`/`height`: en fast størrelse
  overskrives til fuld skærm, når dialogboksen vises, og en tildeling oven på basisklassens binding rejser en
  undtagelse.
- **En afledt dialogboks' kontrolelementer kommer efter basisklassens knapper i træet.** `Dialog` flytter sine egne
  knapper til slutningen af tab-rækkefølgen; en dialogboks med egne knapper angiver dem i `buttons_row`.
- **Effekter hører hjemme i `mounted()`, ikke i `__init__`**, da en dialogboks fjernes, når den lukkes, og det
  bortskaffer dem.

## Layouts

Et layout placerer sine børn; de tager ingen `x`/`y`/`anchors`. Hvert barn beder om plads med stilhints: `basis`
(celler), `grow` (andel af det, der er tilbage, 1 som standard).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` og `StackLayout` ligger i `navml/widgets/layout/`.
