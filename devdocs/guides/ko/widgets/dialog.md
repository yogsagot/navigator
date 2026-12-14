<!-- source: 1cf80c3f3072 -->
# Dialog

테두리가 있고 화면 가운데에 놓이는 모달 상자로, 단추 행과 응답을 가집니다. Turbo Vision의 `TDialog`에 해당합니다. 이
쇼룸의 다른 컨트롤은 대개 대화 상자 안에 놓입니다. 대화 상자는 단추가 있는 [Modal](modal.md)입니다.

![파일을 삭제할지 묻는 대화 상자, Yes와 No 단추가 있음](../../en/widgets/shots/dialog.svg)

## 마크업에서

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Python에서

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## 실행하고 응답 읽기

`execute(app)`는 대화 상자를 보여 주고, 대화 상자가 닫히면 응답합니다. 핸들러는 절대 이것을 await하지 않습니다. 그것을
await하는 태스크를 시작합니다. 그렇지 않으면 프레임 루프가 교착 상태에 빠집니다.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

무엇을 응답하는지는 단추 행에 따라 다릅니다. OK는 `accept()`가 반환하는 값을 응답합니다.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `title` | `""` | 위쪽 테두리의 캡션. |
| `buttons` | `"ok-cancel"` | 단추 행: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` 또는 `none`. |
| `prompt` | `""` | 단추 위에 놓이는 한 줄의 텍스트. |
| `modal_width`, `modal_height` | `50`, `10` | 요청하는 크기. 가운데에 놓입니다. |
| `first_focus` | `None` | 키보드가 처음 가는 컨트롤. |
| `help_topic` | `""` | 키보드가 이 안에 있는 동안 F1이 보여 주는 것. |
| `closable` | `True` | `[■]` 모서리를 그리고 그것으로 닫을지 여부. |
| `close_on_outside_click` | `False` | 바깥을 클릭하면 Esc처럼 취소할지 여부. |
| `buttons_row` | 자체 단추 행 | 대화 상자 자신의 단추로, 탭 순서에서 마지막입니다. 직접 단추를 나열하려면 `buttons: "none"`을 쓰십시오. |

| 응답 | 단추 행 |
|---|---|
| `accept()` / `None` | OK / Cancel 또는 Esc |
| `True` / `False` / `None` | Yes / No / Cancel 또는 Esc |

## 키

| 키 | 동작 |
|---|---|
| Tab, Shift+Tab | 다음 또는 이전 컨트롤. 대화 상자의 단추가 마지막에 옵니다 |
| Alt+letter | 캡션에서 그 글자를 `~`로 표시한 컨트롤 |
| Enter | 기본 단추(OK, Yes) |
| Esc | 취소: 대화 상자가 `None`을 응답합니다 |

## 참고 항목

- [라이브러리 레퍼런스의 `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
