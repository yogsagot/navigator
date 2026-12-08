<!-- source: 6b5688c2e2ed -->
# Dialoogvensters en besturingselementen

Een dialoogvenster is een [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): een omkaderd,
gecentreerd, modaal venster met een rij knoppen en een antwoord. Op deze pagina bouwen we er een, voeren we het uit en
lezen we wat het antwoordt.

## Een dialoogvenster in opmaak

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

- `modal_width`/`modal_height` bepalen de grootte van het venster; de basisklasse centreert het.
- Zonder regel `buttons:` toont het dialoogvenster OK en Annuleren, onderaan.
- Tab loopt door de besturingselementen in de volgorde van de boom, de eigen knoppen van het dialoogvenster als
  laatste. Alt+letter bereikt het besturingselement waarvan het opschrift die letter met `~` markeert.

## Besturingselementen

| Besturingselement | Wat het bevat |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, afgebroken met `wrap: True`; krijgt nooit de focus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | een opschrift waarvan de letter `~X~` de focus naar zijn `link` brengt |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | één regel tekst, `value`; `password: True` toont `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | een `Label`, een `InputLine` en een optionele geschiedenisknop op één rij; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` is een bitverzameling, bit *i* voor item *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` is de index van de keuze |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; zendt `ClickEvent` uit |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` en een `cursor` |

Besturingselementen van één rij (`Label`, `InputLine`, `Field`, `StaticText`) zijn standaard één rij hoog; schrijf er
geen `height: 1` onder.

### Geschiedenis

`history_id` op een `Field` voegt een knop `▐↓▌` toe die de regels openklapt die eerder in velden met die id zijn
getypt. OK legt de regel vast; Annuleren niet. Id's zijn gewone strings, gedeeld tussen dialoogvensters:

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

Een vaste lijst in plaats van een geschiedenis: stel de `choices` van het veld in vanuit Python
(`self.target.choices = ["/", "/tmp"]`).

## Knoppen

`buttons:` kiest de rij die het dialoogvenster toont:

| `buttons` | Rij | Antwoorden |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (standaard) | OK, Annuleren | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Annuleren, Help | als hierboven |
| `"yes-no"` | Ja, Nee | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ja, Nee, Annuleren | `True`, `False`, `None` |
| `"none"` | niets | wat de eigen knoppen van het dialoogvenster zeggen |

Andere knoppen: schrijf `buttons: "none"`, zet uw eigen knoppen in een
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) en noem ze in `buttons_row`,
zodat ze als laatste in de tabvolgorde komen.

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

- `default: True` is de knop die Enter indrukt, waar de focus ook staat.
- `command:` laat de knop om een opdracht vragen, zoals zijn toets dat zou doen, in plaats van een klik uit te zenden.
- `prompt` is de melding boven de knoppen; die wordt alleen getoond zolang hij niet leeg is.

## Een dialoogvenster uitvoeren

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) toont het dialoogvenster en
geeft zijn antwoord terug wanneer het sluit. **Een handler start het en keert terug; hij wacht er nooit op (await)**,
want de handler houdt de lus vast die het dialoogvenster zou tekenen. `execute()` werpt een exceptie op als u het
probeert.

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

Een meldingsvenster heeft geen eigen document nodig:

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

## Een dialoogvenster in Python gebouwd, headless uitgevoerd

Hetzelfde werkt helemaal zonder opmaak. Kinderen van een dialoogvenster houden de geometrie die ze krijgen:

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

## Validatie

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) wordt gevraagd voordat OK het
dialoogvenster sluit. Geef False terug om het open te houden met wat de gebruiker heeft getypt; zeg zelf waarom.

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

Vragen vóór het wegklikken (Esc, het sluitpictogram, een klik erbuiten) doen
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) en
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), hetzelfde paar dat een
venster heeft (zie [Vensters en menu's](10-windows-and-menus.md#vragen-vóór-het-sluiten)).

Vanuit Python sluit [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) een
dialoogvenster met dat antwoord.

## Vier regels

- **Een handler start een dialoogvenster; hij wacht er niet op.** `self.spawn(self.work())`, en dan
  `await dialog.execute()` binnen `work`.
- **De geometrie van een dialoogvenster is gebonden.** Stel `modal_width`/`modal_height` in, nooit `width`/`height`:
  een letterlijke grootte wordt bij het tonen van het dialoogvenster overschreven tot schermvullend, en toewijzen over
  de binding van de basisklasse werpt een exceptie op.
- **De besturingselementen van een afgeleid dialoogvenster komen in de boom na de knoppen van zijn basisklasse.**
  `Dialog` verplaatst zijn eigen knoppen naar het einde van de tabvolgorde; een dialoogvenster met eigen knoppen noemt
  ze in `buttons_row`.
- **Effecten horen in `mounted()`, niet in `__init__`**, want een dialoogvenster wordt verwijderd wanneer het sluit,
  en dat ruimt ze op.

## Lay-outs

Een lay-out plaatst zijn kinderen; die krijgen geen `x`/`y`/`anchors`. Elk kind vraagt ruimte met stijlhints: `basis`
(cellen), `grow` (aandeel in wat overblijft, standaard 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` en `StackLayout` staan in `navml/widgets/layout/`.
