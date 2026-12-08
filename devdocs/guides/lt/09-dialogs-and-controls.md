<!-- source: 6b5688c2e2ed -->
# Dialogo langai ir valdymo elementai

Dialogo langas yra [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): įrėmintas, ekrano centre
esantis modalinis langas su mygtukų eilute ir atsakymu. Šiame puslapyje toks langas sukuriamas, paleidžiamas ir
perskaitomas jo atsakymas.

## Dialogo langas žymėjime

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

- `modal_width`/`modal_height` nustato lango dydį; bazinė klasė jį centruoja.
- Be eilutės `buttons:` dialogo langas apačioje rodo mygtukus *OK* ir *Atšaukti*.
- Tab eina per valdymo elementus medžio tvarka, paties dialogo lango mygtukai paskutiniai. Alt+raidė pasiekia
  valdymo elementą, kurio antraštėje ta raidė pažymėta `~`.

## Valdymo elementai

| Valdymo elementas | Ką jis laiko |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, laužomas su `wrap: True`; niekada negauna fokuso |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | antraštė, kurios raidė `~X~` perkelia fokusą į jos `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | viena teksto eilutė, `value`; `password: True` rodo `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` ir nebūtinas istorijos mygtukas vienoje eilutėje; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` yra bitų aibė, bitas *i* punktui *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` yra pasirinkto punkto indeksas |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; siunčia `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` ir `cursor` |

Vienos eilutės valdymo elementai (`Label`, `InputLine`, `Field`, `StaticText`) pagal nutylėjimą yra vienos eilutės
aukščio; nerašykite jiems `height: 1`.

### Istorija

`history_id` lauke `Field` prideda mygtuką `▐↓▌`, kuris išskleidžia eilutes, anksčiau įvestas į to paties id laukus.
*OK* eilutę įrašo, *Atšaukti* -- ne. Id yra paprastos eilutės, bendros visiems dialogo langams:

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

Fiksuotas sąrašas vietoj istorijos: nustatykite lauko `choices` iš Python (`self.target.choices = ["/", "/tmp"]`).

## Mygtukai

`buttons:` parenka, kurią eilutę dialogo langas rodo:

| `buttons` | Eilutė | Atsakymai |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (numatytoji) | OK, Atšaukti | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Atšaukti, Pagalba | kaip aukščiau |
| `"yes-no"` | Taip, Ne | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Taip, Ne, Atšaukti | `True`, `False`, `None` |
| `"none"` | nieko | tai, ką sako paties dialogo lango mygtukai |

Kiti mygtukai: parašykite `buttons: "none"`, savo mygtukus sudėkite į
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) ir išvardykite juos
`buttons_row`, kad jie būtų paskutiniai tabuliavimo tvarkoje.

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

- `default: True` yra mygtukas, kurį paspaudžia Enter, kad ir kur būtų fokusas.
- `command:` priverčia mygtuką paprašyti komandos, kaip tai padarytų jo klavišas, užuot siuntus paspaudimą.
- `prompt` yra pranešimas virš mygtukų; jis rodomas tik tol, kol nėra tuščias.

## Dialogo lango paleidimas

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) parodo dialogo langą ir
grąžina jo atsakymą, kai šis užveriamas. **Apdorojimo funkcija jį paleidžia ir grįžta; ji niekada jo nelaukia
(`await`)**, nes apdorojimo funkcija laiko užimtą ciklą, kuris turėtų dialogo langą nupiešti. Jei bandysite,
`execute()` iškels išimtį.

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

Pranešimo langui nereikia atskiro dokumento:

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

## Dialogo langas, sukurtas Python kalba, paleistas be ekrano

Tas pats veikia ir visai be žymėjimo. Dialogo lango vaikai išlaiko jiems duotą geometriją:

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

## Tikrinimas

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) klausiamas prieš *OK* užveriant dialogo
langą. Grąžinkite False, kad langas liktų atidarytas su tuo, ką naudotojas įvedė; priežastį pasakykite patys.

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

Klausimas prieš atmetimą (Esc, uždarymo ženklelis, spustelėjimas už lango) yra
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) ir
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) -- ta pati pora, kurią
turi langas (žr. [Langai ir meniu](10-windows-and-menus.md#klausimas-prieš-užveriant)).

Iš Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) užveria dialogo langą
su tuo atsakymu.

## Keturios taisyklės

- **Apdorojimo funkcija dialogo langą paleidžia, bet jo nelaukia.** `self.spawn(self.work())`, o
  `await dialog.execute()` -- funkcijos `work` viduje.
- **Dialogo lango geometrija yra susieta.** Nustatykite `modal_width`/`modal_height`, niekada `width`/`height`:
  konkretus dydis rodant dialogo langą perrašomas į viso ekrano, o priskyrimas per bazinės klasės susiejimą iškelia
  išimtį.
- **Išvestinio dialogo lango valdymo elementai medyje eina po bazinės klasės mygtukų.** `Dialog` perkelia savo
  mygtukus į tabuliavimo tvarkos pabaigą; dialogo langas su savais mygtukais išvardija juos `buttons_row`.
- **Efektai dedami į `mounted()`, ne į `__init__`**, nes užveriamas dialogo langas pašalinamas, o tai juos sunaikina.

## Išdėstymai

Išdėstymas pats išdėlioja savo vaikus; jiems nereikia `x`/`y`/`anchors`. Kiekvienas vaikas vietos prašo stiliaus
nuorodomis: `basis` (langeliai), `grow` (likusios vietos dalis, pagal nutylėjimą 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` ir `StackLayout` yra kataloge `navml/widgets/layout/`.
