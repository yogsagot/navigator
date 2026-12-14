<!-- source: ae6b7e0dd26f -->
# ButtonRow

대화 상자 자신의 단추 행입니다. 모든 단추가 같은 너비로, 두 칸씩 떨어져 가운데에 놓입니다. 대화 상자가 그렇지 않으면 직접
배치해야 할 단추들을 배치하는 [HorizontalLayout](horizontal-layout.md)입니다.

![Replace, Skip, Cancel 세 단추로 된 자체 단추 행이 있는 대화 상자](../../en/widgets/shots/button-row.svg)

## 마크업에서

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"`은 대화 상자 자신의 OK와 Cancel을 없앱니다. 대신 `buttons_row`가 이 단추들을 나열하므로, 대화 상자 자신의
단추처럼 탭 순서에서 마지막에 옵니다.

## Python에서

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `button_width` | `11` | 각 단추가 받는 칸 수(겉면과 표시에 9칸, 그림자에 1칸, 여백에 1칸). `0`이면 각 단추의 크기를 캡션에 맞춥니다. |
| `spacing` | `2` | 두 단추 사이의 칸 수. |
| `justify` | `"center"` | 행이 놓이는 위치. 아무것도 늘어나지 않으므로 단추는 가운데에 머뭅니다. |

행은 따로 지정하지 않으면 두 줄 높이입니다. 자식이 자신의 `style:`에 쓴 `basis`(와 `grow`)가 `button_width`보다
우선하며, 숨겨진 단추는 자리를 내주어 나머지가 가운데에 머물게 합니다.

## 참고 항목

- [라이브러리 레퍼런스의 `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
