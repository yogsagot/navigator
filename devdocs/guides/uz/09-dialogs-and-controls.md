<!-- source: 6b5688c2e2ed -->
# Muloqot oynalari va boshqaruv elementlari

Muloqot oynasi (dialog) -- bu [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): ramkali,
markazga joylashgan, modal quti boʻlib, unda tugmalar qatori va javob bor. Bu sahifada muloqot oynasi quriladi,
ishga tushiriladi va uning javobi oʻqiladi.

## Belgilashdagi muloqot oynasi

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

- `modal_width`/`modal_height` quti oʻlchamini belgilaydi; uni asosiy sinf markazga qoʻyadi.
- `buttons:` qatori boʻlmasa, muloqot oynasi pastda OK va Bekor tugmalarini koʻrsatadi.
- Tab boshqaruv elementlarini daraxtdagi tartibda aylanib chiqadi, muloqot oynasining oʻz tugmalari esa oxirida
  keladi. Alt+harf sarlavhasida shu harf `~` bilan belgilangan boshqaruv elementiga oʻtadi.

## Boshqaruv elementlari

| Boshqaruv elementi | Nimani saqlaydi |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` bilan qatorlarga boʻlinadi; hech qachon fokus olmaydi |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | sarlavha; undagi `~X~` harfi `link` elementiga fokus beradi |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | bir qator matn, `value`; `password: True` `*` koʻrsatadi |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | bir qatorda `Label`, `InputLine` va ixtiyoriy tarix tugmasi; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` -- bitlar toʻplami, *i*-band uchun *i*-bit |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` -- tanlangan indeks |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` chiqaradi |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` va `cursor` |

Bir qatorli boshqaruv elementlari (`Label`, `InputLine`, `Field`, `StaticText`) sukut boʻyicha bir qator
balandlikda boʻladi; ularning ostiga `height: 1` yozmang.

### Tarix

`Field` dagi `history_id` `▐↓▌` tugmasini qoʻshadi, u shu id li maydonlarga avval terilgan qatorlarni ochiladigan
roʻyxatda koʻrsatadi. OK qatorni yozib qoʻyadi, Bekor yozmaydi. Id lar -- muloqot oynalari oʻrtasida
umumiy boʻlgan oddiy satrlar:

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

Tarix oʻrniga qatʼiy roʻyxat kerak boʻlsa, maydonning `choices` xususiyatini Python dan belgilang
(`self.target.choices = ["/", "/tmp"]`).

## Tugmalar

`buttons:` muloqot oynasi qaysi tugmalar qatorini koʻrsatishini tanlaydi:

| `buttons` | Qator | Javoblar |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (sukut boʻyicha) | OK, Bekor | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Bekor, Yordam | yuqoridagidek |
| `"yes-no"` | Ha, Yoʻq | `True`, `False`; Esc -- `None` |
| `"yes-no-cancel"` | Ha, Yoʻq, Bekor | `True`, `False`, `None` |
| `"none"` | hech narsa | muloqot oynasining oʻz tugmalari nima desa |

Boshqa tugmalar uchun: `buttons: "none"` deb yozing, oʻz tugmalaringizni
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) ichiga joylang va ularni
`buttons_row` da sanab oʻting, shunda ular Tab tartibida oxirida keladi.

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

- `default: True` -- fokus qayerda boʻlishidan qatʼi nazar Enter bosadigan tugma.
- `command:` tugmani bosish hodisasini chiqarish oʻrniga, xuddi uning tugmasi kabi buyruq soʻraydigan qiladi.
- `prompt` -- tugmalar ustidagi xabar; u boʻsh boʻlmagan paytdagina koʻrinadi.

## Muloqot oynasini ishga tushirish

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) muloqot oynasini koʻrsatadi
va u yopilganda uning javobini qaytaradi. **Ishlovchi uni ishga tushiradi va qaytadi; uni hech qachon kutmaydi
(await)**, chunki ishlovchi muloqot oynasini chizishi kerak boʻlgan siklni ushlab turadi. Buni qilishga urinsangiz,
`execute()` istisno chiqaradi.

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

Xabar qutisiga oʻzining alohida hujjati kerak emas:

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

## Python da qurilgan, ekransiz ishlatiladigan muloqot oynasi

Xuddi shu narsa belgilashsiz ham ishlaydi. Muloqot oynasining bolalari oʻzlariga berilgan geometriyani saqlab
qoladi:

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

## Tekshirish

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) OK muloqot oynasini yopishidan oldin
soʻraladi. Foydalanuvchi tergan narsa bilan oynani ochiq qoldirish uchun False qaytaring; sababini oʻzingiz
ayting.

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

Yopishdan (Esc, yopish belgisi, tashqarida bosish) oldin soʻrash
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) va
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) orqali qilinadi -- bu
oynadagi xuddi oʻsha juftlik ([Oynalar va menyular](10-windows-and-menus.md#yopishdan-oldin-soʻrash) ga qarang).

Python dan [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) muloqot oynasini
shu javob bilan yopadi.

## Toʻrt qoida

- **Ishlovchi muloqot oynasini ishga tushiradi; uni kutmaydi.** `self.spawn(self.work())`, soʻng `work` ichida
  `await dialog.execute()`.
- **Muloqot oynasining geometriyasi bogʻlangan.** `width`/`height` ni emas, `modal_width`/`modal_height` ni
  belgilang: literal oʻlcham oyna koʻrsatilganda butun ekranga qayta yoziladi, asosiy sinfning bogʻlashi ustidan
  qiymat berish esa istisno chiqaradi.
- **Hosila muloqot oynasining boshqaruv elementlari daraxtda asosiy sinf tugmalaridan keyin keladi.** `Dialog` oʻz
  tugmalarini Tab tartibining oxiriga suradi; oʻz tugmalari bor muloqot oynasi ularni `buttons_row` da sanaydi.
- **Effektlar `__init__` da emas, `mounted()` da boʻladi**, chunki muloqot oynasi yopilganda olib tashlanadi va bu
  ularni yoʻq qiladi.

## Joylashuvlar

Joylashuv (layout) oʻz bolalarini joylashtiradi; ular `x`/`y`/`anchors` olmaydi. Har bir bola uslub ishoralari
bilan joy soʻraydi: `basis` (kataklar), `grow` (qolgan joydan ulush, sukut boʻyicha 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` va `StackLayout` `navml/widgets/layout/` da
joylashgan.
