<!-- source: 6b5688c2e2ed -->
# Dialogi un vadīklas

Dialogs ir [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): ierāmēts, centrēts modāls
lodziņš ar pogu rindu un atbildi. Šajā lapā tiek uzbūvēts viens dialogs, tas tiek palaists un nolasīts, ko tas atbild.

## Dialogs iezīmēšanā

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

- `modal_width`/`modal_height` nosaka lodziņa izmēru; bāzes klase to centrē.
- Ja nav rindas `buttons:`, dialogs apakšā rāda pogas OK un Atcelt.
- Tab iet cauri vadīklām koka secībā, dialoga paša pogas pēdējās. Alt+burts sasniedz vadīklu, kuras parakstā šis
  burts ir atzīmēts ar `~`.

## Vadīklas

| Vadīkla | Ko tā satur |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, kas tiek aplauzts ar `wrap: True`; nekad nesaņem fokusu |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | paraksts, kura burts `~X~` nodod fokusu tā `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | viena teksta rinda, `value`; `password: True` rāda `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` un neobligāta vēstures poga vienā rindā; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` ir bitu kopa, bits *i* elementam *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` ir izvēlētā elementa indekss |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emitē `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` un `cursor` |

Vienas rindas vadīklas (`Label`, `InputLine`, `Field`, `StaticText`) pēc noklusējuma ir vienu rindu augstas;
nerakstiet tām `height: 1`.

### Vēsture

`history_id` laukam `Field` pievieno pogu `▐↓▌`, kas izkrīt sarakstu ar rindām, kas agrāk ierakstītas šī id
laukos. OK rindu ieraksta vēsturē, Atcelt ne. Id ir parastas virknes, kopīgas visiem dialogiem:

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

Fiksēts saraksts vēstures vietā: iestatiet lauka `choices` no Python (`self.target.choices = ["/", "/tmp"]`).

## Pogas

`buttons:` izvēlas, kādu pogu rindu dialogs rāda:

| `buttons` | Rinda | Atbildes |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (noklusējums) | OK, Atcelt | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Atcelt, Palīdzība | kā iepriekš |
| `"yes-no"` | Jā, Nē | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Jā, Nē, Atcelt | `True`, `False`, `None` |
| `"none"` | nekas | to, ko saka dialoga paša pogas |

Citas pogas: rakstiet `buttons: "none"`, ielieciet savas pogas
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) un uzskaitiet tās `buttons_row`,
lai tās tabulēšanas secībā būtu pēdējās.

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

- `default: True` ir poga, ko Enter nospiež neatkarīgi no tā, kur ir fokuss.
- `command:` liek pogai pieprasīt komandu, kā to darītu tās taustiņš, nevis emitēt klikšķi.
- `prompt` ir ziņojums virs pogām; tas redzams tikai tad, kad nav tukšs.

## Dialoga palaišana

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) parāda dialogu un atgriež
tā atbildi, kad tas aizveras. **Apstrādātājs to palaiž un atgriežas; tas to nekad negaida ar `await`**, jo
apstrādātājs aizņem ciklu, kuram būtu jāzīmē dialogs. `execute()` izraisa izņēmumu, ja to mēģināt.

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

Ziņojuma lodziņam nav vajadzīgs savs dokuments:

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

## Dialogs, uzbūvēts Python, palaists bez ekrāna

Tas pats darbojas arī bez jebkādas iezīmēšanas. Dialoga bērni patur tiem doto ģeometriju:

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

## Validācija

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) tiek jautāts, pirms OK aizver dialogu.
Atgrieziet False, lai dialogs paliktu atvērts ar lietotāja ierakstīto; iemeslu pasakiet paši.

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

Jautāšana pirms aizvēršanas bez atbildes (Esc, aizvēršanas ikona, klikšķis ārpusē) ir
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) un
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) — tas pats pāris, kas ir
logam (sk. [Logi un izvēlnes](10-windows-and-menus.md#jautāšana-pirms-aizvēršanas)).

No Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) aizver dialogu ar šo
atbildi.

## Četri noteikumi

- **Apstrādātājs dialogu palaiž; tas to negaida.** `self.spawn(self.work())`, un tad `await dialog.execute()`
  iekš `work`.
- **Dialoga ģeometrija ir piesaistīta.** Iestatiet `modal_width`/`modal_height`, nekad `width`/`height`: burtiski
  dots izmērs, dialogu parādot, tiek pārrakstīts uz visu ekrānu, un piešķiršana pāri bāzes klases piesaistei
  izraisa izņēmumu.
- **Atvasināta dialoga vadīklas kokā ir aiz bāzes klases pogām.** `Dialog` pārvieto savas pogas uz tabulēšanas
  secības beigām; dialogs ar savām pogām tās uzskaita `buttons_row`.
- **Efekti pieder `mounted()`, nevis `__init__`**, jo dialogs, aizveroties, tiek noņemts, un tas tos likvidē.

## Izkārtojumi

Izkārtojums izvieto savus bērnus; tiem nav `x`/`y`/`anchors`. Katrs bērns pieprasa vietu ar stila norādēm: `basis`
(šūnas), `grow` (daļa no atlikušā, pēc noklusējuma 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` un `StackLayout` atrodas `navml/widgets/layout/`.
