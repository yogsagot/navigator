<!-- source: 6b5688c2e2ed -->
# Харилцах цонх ба удирдлагын элементүүд

Харилцах цонх бол [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) юм: хүрээтэй, төвд
байрладаг, модаль цонх бөгөөд доороо нэг эгнээ товчтой, хаагдахдаа хариу буцаадаг. Энэ хуудсанд нэг харилцах цонхыг
бүтээж, ажиллуулж, түүний хариуг уншина.

## Тэмдэглэгээн дэх харилцах цонх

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

- `modal_width`/`modal_height` нь цонхны хэмжээг тогтооно; үндсэн класс нь түүнийг төвд байрлуулна.
- `buttons:` мөр байхгүй бол харилцах цонх доод хэсэгтээ OK ба *Болих* товчийг харуулна.
- Tab нь удирдлагын элементүүдээр модны дарааллаар явж, харилцах цонхны өөрийн товчнууд хамгийн сүүлд ирнэ.
  Alt+үсэг нь тайлбартаа тухайн үсгийг `~`-ээр тэмдэглэсэн удирдлагын элемент рүү шилжинэ.

## Удирдлагын элементүүд

| Удирдлагын элемент | Юуг агуулдаг |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` бол мөр шилжүүлнэ; хэзээ ч фокус авахгүй |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | тайлбар; түүний `~X~` үсэг нь `link`-ийг фокуслана |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | нэг мөр текст, `value`; `password: True` бол `*` харуулна |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | нэг мөрөнд `Label`, `InputLine` ба заавал биш түүхийн товч; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` нь битийн олонлог, *i* дугаар зүйлд *i* дугаар бит |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` нь сонгосон индекс |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` илгээнэ |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` ба `cursor` |

Нэг мөрт удирдлагын элементүүд (`Label`, `InputLine`, `Field`, `StaticText`) анхдагчаар нэг мөр өндөртэй; тэдгээрийн
дор `height: 1` бичих шаардлагагүй.

### Түүх

`Field` дээрх `history_id` нь `▐↓▌` товч нэмдэг бөгөөд тэр нь ижил id-тай талбаруудад өмнө нь бичсэн мөрүүдийг
унжуулж харуулна. OK мөрийг хадгална; *Болих* хадгалахгүй. Id нь харилцах цонхнуудын хооронд хуваалцдаг энгийн мөр
юм:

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

Түүхийн оронд тогтмол жагсаалт хэрэгтэй бол талбарын `choices`-ийг Python-оос тохируулна
(`self.target.choices = ["/", "/tmp"]`).

## Товчнууд

`buttons:` нь харилцах цонхны харуулах товчны эгнээг сонгоно:

| `buttons` | Эгнээ | Хариу |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (анхдагч) | OK, Болих | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Болих, Тусламж | дээрхтэй адил |
| `"yes-no"` | Тийм, Үгүй | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Тийм, Үгүй, Болих | `True`, `False`, `None` |
| `"none"` | юу ч үгүй | харилцах цонхны өөрийн товчнуудын хэлсэн хариу |

Өөр товч хэрэгтэй бол: `buttons: "none"` гэж бичээд өөрийн товчнуудаа
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) дотор байрлуулж, `buttons_row`
дээр жагсаана; ингэснээр тэдгээр нь Tab-ын дараалалд хамгийн сүүлд ирнэ.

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

- `default: True` бол фокус хаана ч байсан Enter дарахад дарагдах товч юм.
- `command:` нь товчийг дарах үйл явдал илгээхийн оронд өөрийн товч шиг тушаал хүсэхэд хүргэнэ.
- `prompt` нь товчнуудын дээрх мессеж; хоосон биш үед л харагдана.

## Харилцах цонх ажиллуулах

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) нь харилцах цонхыг
харуулж, хаагдах үед түүний хариуг буцаана. **Боловсруулагч түүнийг эхлүүлээд буцна; хэзээ ч түүнийг await хийхгүй**,
учир нь харилцах цонхыг зурах ёстой давталтыг боловсруулагч барьж байдаг. Оролдвол `execute()` онцгой тохиолдол
(exception) үүсгэнэ.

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

Мессежийн цонхонд тусдаа баримт бичиг хэрэггүй:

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

## Python-оор бүтээсэн, дэлгэцгүй ажилладаг харилцах цонх

Ижил зүйл тэмдэглэгээгүйгээр ч ажиллана. Харилцах цонхны хүүхэд элементүүд өгсөн геометрээ хадгална:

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

## Шалгалт

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid)-ийг OK харилцах цонхыг хаахаас өмнө
асууна. Хэрэглэгчийн бичсэнийг хэвээр нь үлдээн цонхыг нээлттэй байлгахын тулд False буцаана уу; шалтгааныг нь өөрөө хэлнэ үү.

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

Хаахаас (Esc, хаах дүрс, гадна талд дарах) өмнө асуух нь
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) ба
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) бөгөөд цонхонд байдаг
ижил хос юм ([Цонх ба цэс](10-windows-and-menus.md#хаахаас-өмнө-асуух)-ийг үзнэ үү).

Python-оос [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) нь харилцах цонхыг
тэр хариутайгаар хаана.

## Дөрвөн дүрэм

- **Боловсруулагч харилцах цонхыг эхлүүлдэг; түүнийг хүлээдэггүй.** `self.spawn(self.work())`, дараа нь `work`
  дотор `await dialog.execute()`.
- **Харилцах цонхны геометр холбогдсон байдаг.** `width`/`height` биш, `modal_width`/`modal_height`-ийг тохируулна уу:
  шууд бичсэн хэмжээ нь цонхыг харуулах үед бүтэн дэлгэцээр дарагдаж, үндсэн классын холболтын дээр утга оноох нь
  онцгой тохиолдол үүсгэнэ.
- **Удамшсан харилцах цонхны удирдлагын элементүүд модонд үндсэн классын товчнуудын дараа ирнэ.** `Dialog` өөрийн
  товчнуудыг Tab-ын дарааллын төгсгөлд шилжүүлдэг; өөрийн товчтой харилцах цонх тэдгээрийг `buttons_row` дээр
  жагсаана.
- **Эффектүүд `__init__` биш, `mounted()` дотор байна**, учир нь харилцах цонх хаагдахдаа хасагддаг бөгөөд энэ нь
  тэдгээрийг устгадаг.

## Байрлал

Байрлал (layout) нь хүүхэд элементүүдээ өөрөө байрлуулна; тэд `x`/`y`/`anchors` авахгүй. Хүүхэд бүр загварын
зөвлөмжөөр зай хүснэ: `basis` (нүд), `grow` (үлдсэн зайн хувь, анхдагчаар 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` ба `StackLayout` нь `navml/widgets/layout/` дотор
байна.
