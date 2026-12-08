<!-- source: 6b5688c2e2ed -->
# 대화 상자와 컨트롤

대화 상자는 [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)입니다. 테두리가 있고 가운데에 놓이는 모달 상자로, 단추 한 줄과 응답을 가집니다. 이 페이지에서는 대화 상자를 하나 만들고, 실행하고, 그 응답을 읽습니다.

## 마크업으로 만든 대화 상자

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

- `modal_width`/`modal_height`가 상자의 크기를 정하고, 기반 클래스가 상자를 가운데에 놓습니다.
- `buttons:` 줄이 없으면 대화 상자는 아래쪽에 확인과 취소를 보여 줍니다.
- Tab은 트리 순서대로 컨트롤을 돌고, 대화 상자 자체의 단추는 마지막에 옵니다. Alt+글자는 캡션에서 그 글자를 `~`로 표시한 컨트롤로 갑니다.

## 컨트롤

| 컨트롤 | 담는 것 |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True`이면 줄 바꿈됨; 포커스를 받지 않음 |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | `~X~` 글자가 `link`에 포커스를 주는 캡션 |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | 텍스트 한 줄, `value`; `password: True`이면 `*`를 보여 줌 |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | 한 줄에 놓인 `Label`, `InputLine`, 선택적인 기록 단추; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value`는 비트 집합이며 비트 *i*가 항목 *i*에 해당 |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value`는 선택된 인덱스 |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent`를 내보냄 |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items`와 `cursor` |

한 줄짜리 컨트롤(`Label`, `InputLine`, `Field`, `StaticText`)은 기본으로 높이가 한 줄입니다. 이런 컨트롤에는 `height: 1`을 쓰지 마십시오.

### 기록

`Field`의 `history_id`는 `▐↓▌` 단추를 더합니다. 이 단추는 같은 id의 필드에 이전에 입력한 줄들을 펼쳐 보여 줍니다. 확인은 그 줄을 기록하고, 취소는 기록하지 않습니다. id는 대화 상자 사이에서 공유되는 평범한 문자열입니다.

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

기록 대신 고정된 목록을 쓰려면 Python에서 필드의 `choices`를 설정합니다(`self.target.choices = ["/", "/tmp"]`).

## 단추

`buttons:`는 대화 상자가 보여 줄 단추 줄을 고릅니다.

| `buttons` | 단추 줄 | 응답 |
|---|---|---|
| `"ok"` | 확인 | `accept()` |
| `"ok-cancel"` (기본값) | 확인, 취소 | `accept()`, `None` |
| `"ok-cancel-help"` | 확인, 취소, 도움말 | 위와 같음 |
| `"yes-no"` | 예, 아니요 | `True`, `False`; Esc는 `None` |
| `"yes-no-cancel"` | 예, 아니요, 취소 | `True`, `False`, `None` |
| `"none"` | 없음 | 대화 상자 자체의 단추가 응답하는 것 |

다른 단추를 쓰려면 `buttons: "none"`이라고 쓰고, 자신의 단추를 [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)에 넣은 다음 `buttons_row`에 나열합니다. 그러면 그 단추들이 탭 순서에서 마지막에 옵니다.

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

- `default: True`인 단추는 포커스가 어디에 있든 Enter가 누르는 단추입니다.
- `command:`가 있으면 단추는 클릭을 내보내는 대신, 자기 키가 그러듯이 명령을 요청합니다.
- `prompt`는 단추 위에 나오는 메시지이며, 비어 있지 않을 때만 보입니다.

## 대화 상자 실행하기

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute)는 대화 상자를 보여 주고, 대화 상자가 닫히면 그 응답을 반환합니다. **핸들러는 대화 상자를 시작하고 반환할 뿐, 결코 기다리지(await) 않습니다.** 핸들러가 대화 상자를 그려야 할 루프를 붙잡고 있기 때문입니다. 그렇게 하려고 하면 `execute()`가 예외를 발생시킵니다.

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

메시지 상자에는 별도의 문서가 필요 없습니다.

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

## Python으로 만들어 헤드리스로 실행하는 대화 상자

마크업 없이도 똑같이 됩니다. 대화 상자의 자식은 주어진 지오메트리를 그대로 유지합니다.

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

## 검증

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid)는 확인이 대화 상자를 닫기 전에 호출됩니다. False를 반환하면 사용자가 입력한 내용과 함께 대화 상자가 그대로 남습니다. 이유는 직접 알려 주어야 합니다.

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

닫기(Esc, 닫기 아이콘, 바깥 클릭) 전에 묻는 것은 [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask)와 [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close)가 맡습니다. 창이 가진 것과 같은 한 쌍입니다([창과 메뉴](10-windows-and-menus.md#닫기-전에-묻기) 참조).

Python에서는 [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose)가 그 응답으로 대화 상자를 닫습니다.

## 네 가지 규칙

- **핸들러는 대화 상자를 시작할 뿐, 기다리지 않습니다.** `self.spawn(self.work())`로 시작하고, `work` 안에서 `await dialog.execute()`를 합니다.
- **대화 상자의 지오메트리는 바인딩됩니다.** `width`/`height`가 아니라 `modal_width`/`modal_height`를 설정하십시오. 리터럴 크기는 대화 상자가 표시될 때 전체 화면으로 덮어쓰이고, 기반 클래스의 바인딩 위에 대입하면 예외가 발생합니다.
- **파생된 대화 상자의 컨트롤은 트리에서 기반 클래스의 단추 뒤에 옵니다.** `Dialog`는 자기 단추를 탭 순서의 끝으로 옮깁니다. 자신의 단추를 가진 대화 상자는 그것들을 `buttons_row`에 나열합니다.
- **이펙트는 `__init__`이 아니라 `mounted()`에 둡니다.** 대화 상자는 닫힐 때 제거되고, 그때 이펙트가 정리되기 때문입니다.

## 레이아웃

레이아웃은 자식을 배치하므로, 자식은 `x`/`y`/`anchors`를 받지 않습니다. 각 자식은 스타일 힌트로 공간을 요청합니다. `basis`(셀 수), `grow`(남은 공간의 몫, 기본값 1)입니다.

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout`, `StackLayout`은 `navml/widgets/layout/`에 있습니다.
