<!-- source: 6b5688c2e2ed -->
# Casete de dialog și controale

O casetă de dialog este un [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): o casetă modală,
încadrată și centrată, cu un rând de butoane și un răspuns. Această pagină construiește una, o rulează și citește ce
răspunde.

## O casetă de dialog în marcaj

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

- `modal_width`/`modal_height` dau dimensiunea casetei; clasa de bază o centrează.
- Fără o linie `buttons:`, caseta de dialog afișează OK și *Anulare*, în partea de jos.
- Tab trece prin controale în ordinea din arbore, iar butoanele proprii ale casetei de dialog vin ultimele. Alt+literă
  ajunge la controlul a cărui etichetă marchează litera respectivă cu `~`.

## Controale

| Control | Ce conține |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, încadrat pe rânduri cu `wrap: True`; nu primește niciodată focusul |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | o etichetă a cărei literă `~X~` mută focusul pe `link`-ul ei |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | o linie de text, `value`; `password: True` afișează `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | un `Label`, un `InputLine` și un buton de istoric opțional pe un rând; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` este un set de biți, bitul *i* pentru elementul *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` este indexul ales |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emite `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` și un `cursor` |

Controalele de un rând (`Label`, `InputLine`, `Field`, `StaticText`) au implicit înălțimea de un rând; nu scrieți
`height: 1` sub ele.

### Istoric

`history_id` pe un `Field` adaugă un buton `▐↓▌` care deschide lista liniilor tastate anterior în câmpurile cu acel
id. OK înregistrează linia; *Anulare* nu. Id-urile sunt șiruri simple, comune tuturor casetelor de dialog:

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

O listă fixă în locul unui istoric: setați `choices` al câmpului din Python (`self.target.choices = ["/", "/tmp"]`).

## Butoane

`buttons:` alege rândul pe care îl afișează caseta de dialog:

| `buttons` | Rând | Răspunsuri |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (implicit) | OK, Anulare | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Anulare, Ajutor | ca mai sus |
| `"yes-no"` | Da, Nu | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Da, Nu, Anulare | `True`, `False`, `None` |
| `"none"` | nimic | ce spun butoanele proprii ale casetei de dialog |

Alte butoane: scrieți `buttons: "none"`, puneți-le pe ale dumneavoastră într-un
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) și enumerați-le în
`buttons_row`, ca să vină ultimele în ordinea de tabulare.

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

- `default: True` este butonul pe care îl apasă Enter, oriunde s-ar afla focusul.
- `command:` face ca butonul să ceară o comandă, cum ar face tasta ei, în loc să emită un clic.
- `prompt` este mesajul de deasupra butoanelor; se afișează doar cât timp nu este gol.

## Rularea unei casete de dialog

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) afișează caseta de dialog și
returnează răspunsul ei când se închide. **Un handler o pornește și revine; nu o așteaptă niciodată cu `await`**,
pentru că handlerul ține bucla care ar desena caseta de dialog. `execute()` ridică o excepție dacă încercați.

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

O casetă de mesaj nu are nevoie de un document propriu:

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

## O casetă de dialog construită în Python, rulată fără ecran

Același lucru funcționează și fără niciun marcaj. Copiii unei casete de dialog păstrează geometria pe care o primesc:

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

## Validare

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) este întrebat înainte ca OK să închidă
caseta de dialog. Returnați False ca să o păstrați deschisă cu ce a tastat utilizatorul; spuneți dumneavoastră de ce.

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

Întrebarea dinaintea unei renunțări (Esc, pictograma de închidere, un clic în afară) înseamnă
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) și
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), aceeași pereche pe care o
are o fereastră (vedeți [Ferestre și meniuri](10-windows-and-menus.md#întrebarea-dinaintea-închiderii)).

Din Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) închide o casetă de
dialog cu acel răspuns.

## Patru reguli

- **Un handler pornește o casetă de dialog; nu o așteaptă.** `self.spawn(self.work())`, apoi
  `await dialog.execute()` în interiorul lui `work`.
- **Geometria unei casete de dialog este legată.** Setați `modal_width`/`modal_height`, niciodată `width`/`height`: o
  dimensiune literală este suprascrisă cu ecranul întreg când caseta de dialog este afișată, iar atribuirea peste
  legarea clasei de bază ridică o excepție.
- **Controalele unei casete de dialog derivate vin după butoanele clasei de bază în arbore.** `Dialog` își mută
  butoanele proprii la sfârșitul ordinii de tabulare; o casetă de dialog cu butoane proprii le enumeră în
  `buttons_row`.
- **Efectele merg în `mounted()`, nu în `__init__`**, deoarece o casetă de dialog este eliminată când se închide, iar
  asta le elimină și pe ele.

## Aranjări

O aranjare (layout) își așază copiii; aceștia nu primesc `x`/`y`/`anchors`. Fiecare copil cere spațiu prin indicii de
stil: `basis` (celule), `grow` (partea din ce rămâne, implicit 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` și `StackLayout` se află în `navml/widgets/layout/`.
