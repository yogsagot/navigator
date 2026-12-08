<!-- source: 6b5688c2e2ed -->
# Dialogbokser og kontroller

En dialogboks er en [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): en modal boks med ramme,
sentrert, med en rad knapper og et svar. Denne siden bygger en, kjører den og leser hva den svarer.

## En dialogboks i markering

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

- `modal_width`/`modal_height` gir boksen størrelse; baseklassen sentrerer den.
- Uten en `buttons:`-linje viser dialogboksen OK og Avbryt nederst.
- Tab går gjennom kontrollene i treets rekkefølge, med dialogboksens egne knapper sist. Alt+bokstav når kontrollen
  hvis tekst markerer den bokstaven med `~`.

## Kontroller

| Kontroll | Hva den holder |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, brutt over flere linjer med `wrap: True`; får aldri fokus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | en etikett der `~X~`-bokstaven gir fokus til `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | én linje tekst, `value`; `password: True` viser `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | en `Label`, en `InputLine` og en valgfri historikkknapp på en rad; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` er et bitsett, bit *i* for element *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` er indeksen som er valgt |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; sender `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` og en `cursor` |

Kontroller på én rad (`Label`, `InputLine`, `Field`, `StaticText`) er én rad høye som standard; ikke skriv `height: 1`
under dem.

### Historikk

`history_id` på et `Field` legger til en `▐↓▌`-knapp som slår ned linjene som tidligere er skrevet i felt med den id-en.
OK lagrer linjen; Avbryt gjør det ikke. Id-ene er vanlige strenger som deles mellom dialogbokser:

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

En fast liste i stedet for historikk: sett feltets `choices` fra Python (`self.target.choices = ["/", "/tmp"]`).

## Knapper

`buttons:` velger raden dialogboksen viser:

| `buttons` | Rad | Svar |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (standard) | OK, Avbryt | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Avbryt, Hjelp | som over |
| `"yes-no"` | Ja, Nei | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ja, Nei, Avbryt | `True`, `False`, `None` |
| `"none"` | ingenting | det dialogboksens egne knapper sier |

Andre knapper: skriv `buttons: "none"`, legg dine egne i en
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) og list dem opp i `buttons_row`,
så de kommer sist i tab-rekkefølgen.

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

- `default: True` er knappen Enter trykker, uansett hvor fokuset er.
- `command:` får knappen til å be om en kommando, slik tasten dens ville gjort, i stedet for å sende et klikk.
- `prompt` er meldingen over knappene; den vises bare så lenge den ikke er tom.

## Å kjøre en dialogboks

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) viser dialogboksen og
returnerer svaret når den lukkes. **En behandler starter den og returnerer; den venter aldri på den med await**, fordi
behandleren holder løkken som skulle tegnet dialogboksen. `execute()` kaster et unntak hvis du prøver.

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

En meldingsboks trenger ikke et eget dokument:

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

## En dialogboks bygd i Python, kjørt uten skjerm

Det samme virker helt uten markering. Barna til en dialogboks beholder geometrien de får:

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

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) blir spurt før OK lukker dialogboksen.
Returner False for å holde den oppe med det brukeren skrev; si selv hvorfor.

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

Å spørre før boksen avvises (Esc, lukkeikonet, et klikk utenfor) er
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) og
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), det samme paret et vindu
har (se [Vinduer og menyer](10-windows-and-menus.md#å-spørre-før-lukking)).

Fra Python lukker [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) en dialogboks
med det svaret.

## Fire regler

- **En behandler starter en dialogboks; den venter ikke på den.** `self.spawn(self.work())`, deretter
  `await dialog.execute()` inne i `work`.
- **Geometrien til en dialogboks er bundet.** Sett `modal_width`/`modal_height`, aldri `width`/`height`: en fast
  størrelse blir overskrevet til hele skjermen når dialogboksen vises, og å tilordne over baseklassens binding kaster
  et unntak.
- **Kontrollene i en avledet dialogboks kommer etter baseklassens knapper i treet.** `Dialog` flytter sine egne knapper
  til slutten av tab-rekkefølgen; en dialogboks med egne knapper lister dem opp i `buttons_row`.
- **Effekter hører hjemme i `mounted()`, ikke i `__init__`**, siden en dialogboks fjernes når den lukkes, og det
  rydder bort effektene.

## Oppsett

Et oppsett (layout) plasserer barna sine; de tar ingen `x`/`y`/`anchors`. Hvert barn ber om plass med stilhint: `basis`
(celler), `grow` (andel av det som er igjen, 1 som standard).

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
