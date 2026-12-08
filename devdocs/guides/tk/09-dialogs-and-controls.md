<!-- source: 6b5688c2e2ed -->
# Dialog penjireleri we dolandyryş elementleri

Dialog penjiresi [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)-dyr: çarçuwaly, ortada
duran, modal penjire, onuň bir hatar düwmesi we bir jogaby bar. Bu sahypa birini gurýar, işledýär we onuň näme
jogap berýändigini okaýar.

## Belgilemede dialog penjiresi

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

- `modal_width`/`modal_height` penjiräniň ölçegini berýär; esasy klas ony ortada ýerleşdirýär.
- `buttons:` setiri bolmasa, dialog penjiresi aşakda OK we *Bes et* düwmelerini görkezýär.
- Tab dolandyryş elementleriniň üstünden agaçdaky tertip boýunça geçýär, dialog penjiresiniň öz düwmeleri iň
  soňunda. Alt+harp ýazgysynda şol harpy `~` bilen bellän dolandyryş elementine geçirýär.

## Dolandyryş elementleri

| Dolandyryş elementi | Näme saklaýar |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` bilen setirlere bölünýär; hiç haçan fokus almaýar |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | `~X~` harpy öz `link`-ine fokus berýän ýazgy |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | bir setir tekst, `value`; `password: True` `*` görkezýär |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | bir hatarda `Label`, `InputLine` we hökman däl taryh düwmesi; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` bitler toplumy, *i* elemente *i* bit |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` saýlanan indeks |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` ugradýar |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` we `cursor` |

Bir hatarly dolandyryş elementleri (`Label`, `InputLine`, `Field`, `StaticText`) bellenen ýagdaýda bir hatar
beýiklikde bolýar; olaryň aşagynda `height: 1` ýazmaň.

### Taryh

`Field`-däki `history_id` `▐↓▌` düwmesini goşýar, ol şol id-li meýdanlara öň ýazylan setirleri açyp görkezýär. OK
setiri ýatda saklaýar; *Bes et* saklamaýar. Id-ler dialog penjireleriniň arasynda umumy bolan adaty setirlerdir:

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

Taryhyň ýerine üýtgemeýän sanaw: meýdanyň `choices`-ini Python-dan beriň (`self.target.choices = ["/", "/tmp"]`).

## Düwmeler

`buttons:` dialog penjiresiniň görkezýän düwmeler hataryny saýlaýar:

| `buttons` | Hatar | Jogaplar |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (bellenen) | OK, Bes et | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Bes et, Kömek | ýokardaky ýaly |
| `"yes-no"` | Hawa, Ýok | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Hawa, Ýok, Bes et | `True`, `False`, `None` |
| `"none"` | hiç zat | dialog penjiresiniň öz düwmeleri näme diýse, şol |

Başga düwmeler: `buttons: "none"` ýazyň, öz düwmeleriňizi
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)-a goýuň we olary `buttons_row`-da
sanaň, şonda olar Tab tertibinde iň soňda bolar.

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

- `default: True` fokus nirede bolsa-da Enter basýan düwmedir.
- `command:` düwmä basylanda basyş wakasyny ugratmagyň ýerine, şol buýrugyň düwmesiniň edişi ýaly, buýrugy soraýar.
- `prompt` düwmeleriň üstündäki habar; ol diňe boş däl wagty görünýär.

## Dialog penjiresini işletmek

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) dialog penjiresini görkezýär
we ol ýapylanda onuň jogabyny gaýtarýar. **Işleýji ony başladýar we gaýdyp gelýär; hiç haçan ony garaşmaýar
(`await` etmeýär)**, sebäbi işleýji dialog penjiresini çyzmaly sikli eýeläp saklaýar. Synanyşsaňyz, `execute()`
kadadan çykma döredýär.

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

Habar penjiresine öz aýratyn resminamasy gerek däl:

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

## Python-da gurlan, ekransyz işledilýän dialog penjiresi

Hiç hili belgilemesiz hem şol bir zat işleýär. Dialog penjiresiniň çagalary özlerine berlen geometriýany saklaýar:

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

## Barlag

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) OK dialog penjiresini ýapmazdan öň
soralýar. Ulanyjynyň ýazany bilen penjiräni açyk saklamak üçin False gaýtaryň; sebäbini özüňiz aýdyň.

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

Ýapmazdan (Esc, ýapmak nyşany, daşyna basmak) öň soramak
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) we
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) arkaly edilýär, penjiräniňki
bilen şol bir jübüt (seret: [Penjireler we menýular](10-windows-and-menus.md#ýapmazdan-öň-soramak)).

Python-dan [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) dialog penjiresini şol
jogap bilen ýapýar.

## Dört düzgün

- **Işleýji dialog penjiresini başladýar; ony garaşmaýar.** `self.spawn(self.work())`, soňra `work`-yň içinde
  `await dialog.execute()`.
- **Dialog penjiresiniň geometriýasy baglanan.** `modal_width`/`modal_height` beriň, hiç haçan `width`/`height`
  däl: anyk ölçeg dialog penjiresi görkezilende doly ekrana çalşyrylýar, esasy klasyň baglamasynyň üstünden baha
  bermek bolsa kadadan çykma döredýär.
- **Miras alnan dialog penjiresiniň dolandyryş elementleri agaçda esasy klasyň düwmelerinden soň gelýär.** `Dialog`
  öz düwmelerini Tab tertibiniň ahyryna geçirýär; öz düwmeleri bolan dialog penjiresi olary `buttons_row`-da sanaýar.
- **Effektler `__init__`-de däl-de, `mounted()`-de bolmaly**, sebäbi dialog penjiresi ýapylanda aýrylýar we bu
  olary ýok edýär.

## Ýerleşişler

Ýerleşiş öz çagalaryny ýerleşdirýär; olar `x`/`y`/`anchors` almaýar. Her çaga stil maslahatlary bilen ýer soraýar:
`basis` (öýjükler), `grow` (galan ýerden paýy, bellenen ýagdaýda 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` we `StackLayout` `navml/widgets/layout/`-da ýerleşýär.
