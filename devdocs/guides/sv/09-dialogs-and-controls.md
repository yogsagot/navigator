<!-- source: 6b5688c2e2ed -->
# Dialogrutor och kontroller

En dialogruta är en [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): en inramad, centrerad,
modal ruta med en rad knappar och ett svar. Den här sidan bygger en, kör den och läser vad den svarar.

## En dialogruta i märkspråket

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

- `modal_width`/`modal_height` anger rutans storlek; basklassen centrerar den.
- Utan en `buttons:`-rad visar dialogrutan OK och Avbryt längst ned.
- Tab går igenom kontrollerna i trädets ordning, dialogrutans egna knappar sist. Alt+bokstav når den kontroll vars
  rubrik markerar den bokstaven med `~`.

## Kontroller

| Kontroll | Vad den innehåller |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, radbruten med `wrap: True`; får aldrig fokus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | en rubrik vars `~X~`-bokstav ger fokus åt dess `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | en rad text, `value`; `password: True` visar `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | en `Label`, en `InputLine` och en valfri historikknapp på en rad; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` är en bitmängd, bit *i* för alternativ *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` är index för det valda |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; skickar `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` och en `cursor` |

Enradskontroller (`Label`, `InputLine`, `Field`, `StaticText`) är som standard en rad höga; skriv inte `height: 1`
under dem.

### Historik

`history_id` på ett `Field` lägger till en `▐↓▌`-knapp som fäller ut de rader som tidigare skrivits i fält med det
id:t. OK sparar raden; Avbryt gör det inte. Id:n är vanliga strängar som delas mellan dialogrutor:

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

En fast lista i stället för en historik: sätt fältets `choices` från Python (`self.target.choices = ["/", "/tmp"]`).

## Knappar

`buttons:` väljer vilken rad dialogrutan visar:

| `buttons` | Rad | Svar |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (standard) | OK, Avbryt | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Avbryt, Hjälp | som ovan |
| `"yes-no"` | Ja, Nej | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ja, Nej, Avbryt | `True`, `False`, `None` |
| `"none"` | inget | det som dialogrutans egna knappar säger |

Andra knappar: skriv `buttons: "none"`, lägg dina egna i en
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) och räkna upp dem i
`buttons_row`, så att de kommer sist i tabbordningen.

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

- `default: True` är den knapp som Enter trycker på var fokus än är.
- `command:` gör att knappen begär ett kommando, som dess tangent skulle göra, i stället för att skicka ett klick.
- `prompt` är meddelandet ovanför knapparna; det visas bara så länge det inte är tomt.

## Att köra en dialogruta

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) visar dialogrutan och
returnerar dess svar när den stängs. **En hanterare startar den och returnerar; den väntar aldrig på den med await**,
eftersom hanteraren håller den loop som skulle rita dialogrutan. `execute()` kastar ett undantag om du försöker.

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

En meddelanderuta behöver inget eget dokument:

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

## En dialogruta byggd i Python, körd utan skärm

Samma sak fungerar helt utan märkspråk. En dialogrutas barn behåller den geometri de får:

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

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) tillfrågas innan OK stänger
dialogrutan. Returnera False för att låta den stå kvar med det användaren skrev; säg själv varför.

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

Att fråga innan dialogrutan avfärdas (Esc, stängningsikonen, ett klick utanför) sköts av
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) och
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), samma par som ett
fönster har (se [Fönster och menyer](10-windows-and-menus.md#att-fråga-innan-stängning)).

Från Python stänger [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) en dialogruta
med det svaret.

## Fyra regler

- **En hanterare startar en dialogruta; den väntar inte på den.** `self.spawn(self.work())`, och sedan
  `await dialog.execute()` inuti `work`.
- **En dialogrutas geometri är bunden.** Sätt `modal_width`/`modal_height`, aldrig `width`/`height`: en angiven
  storlek skrivs över till helskärm när dialogrutan visas, och en tilldelning över basklassens bindning kastar ett
  undantag.
- **En härledd dialogrutas kontroller kommer efter basklassens knappar i trädet.** `Dialog` flyttar sina egna knappar
  sist i tabbordningen; en dialogruta med egna knappar räknar upp dem i `buttons_row`.
- **Effekter hör hemma i `mounted()`, inte i `__init__`**, eftersom en dialogruta tas bort när den stängs, vilket
  kasserar dem.

## Layouter

En layout placerar sina barn; de tar inga `x`/`y`/`anchors`. Varje barn ber om utrymme med stiltips: `basis`
(celler), `grow` (andel av det som blir över, 1 som standard).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` och `StackLayout` finns i `navml/widgets/layout/`.
