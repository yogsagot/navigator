<!-- source: 61af99a2ba22 -->
# VerticalLayout

자식들을 위에서 아래로 차례로 쌓으며, 각 자식의 너비는 레이아웃과 같습니다. 레이아웃이 모든 자식의 높이를 정하므로 자식들은 `y`, `height`, `anchors`를 받지 않습니다. 각 자식은 스타일 힌트 `basis`와 `grow`로 자리를 요청합니다. 레이아웃은 스스로 아무것도 그리지 않습니다.

![레이블이 붙은 입력줄들의 열과, 그 아래쪽 끝의 단추 행](../../en/widgets/shots/vertical-layout.svg)

## 마크업에서

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

빈 레이블을 빼면 모든 자식이 고정된 basis와 `grow: 0`을 가지며, 빈 레이블이 남은 자리를 차지합니다. 대화 상자를 키워도 단추는 아래쪽 끝에 머뭅니다. 레이아웃 안에 레이아웃을 두는 것이 행과 열로 상자를 짜는 방법입니다.

## Python에서

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `spacing` | `0` | 보이는 두 자식 사이의 빈 행 수. |
| `justify` | `"start"` | `start`, `center`, `end`: 어떤 자식도 커지지 않고 열을 채우지 못할 때 자식들이 놓이는 곳. |

각 자식은 레이아웃이 읽는 스타일 힌트 두 개를 가집니다.

| 힌트 | 기본값 | 설명 |
|---|---|---|
| `basis` | `0` | 자식이 요청하는 행 수. 순서대로 먼저 주어집니다. |
| `grow` | `1` | 모든 basis를 준 뒤 남은 자리에서의 가중치. `0`이면 basis 크기를 유지합니다. |

숨긴 자식은 자리도 간격도 받지 않으므로, 하나를 숨기면 틈이 메워집니다. 남은 행이 없는 자식은 앞의 자식들을 밀어내지 않고 높이가 0으로 잘립니다.

## 참고 항목

- [라이브러리 레퍼런스의 `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md#레이아웃)
