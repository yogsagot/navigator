<!-- source: c5561b764015 -->
# HorizontalLayout

자식들을 왼쪽에서 오른쪽으로 나란히 놓으며, 각 자식의 높이는 레이아웃과 같습니다. 레이아웃이 모든 자식의 너비를 정하므로 자식들은 `x`, `width`, `anchors`를 받지 않습니다. 각 자식은 스타일 힌트 `basis`와 `grow`로 자리를 요청합니다. 레이아웃은 스스로 아무것도 그리지 않습니다.

![검색 행: 레이블, 나머지를 차지하는 입력줄, 단추](../../en/widgets/shots/horizontal-layout.svg)

## 마크업에서

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

대화 상자를 늘리면 입력줄만 커집니다. 아무것도 말하지 않은 자식은 `grow: 1`이며, 남은 자리를 형제들과 똑같이 나눕니다. 스타일시트 규칙으로 클래스 전체에 한 번에 지정할 수도 있습니다: `Dialog Button { basis: 10; grow: 0 }`.

모든 자식의 높이는 레이아웃과 같습니다. 이 행은 높이가 하나이므로 단추는 `flat`입니다. 단추의 그림자에는 두 번째 행이 필요하기 때문입니다.

## Python에서

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

이미 만들어진 위젯에는 `merge_style({"basis": 10, "grow": 0})`이 가진 스타일에 힌트를 더합니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `spacing` | `0` | 보이는 두 자식 사이의 빈 셀 수. |
| `justify` | `"start"` | `start`, `center`, `end`: 어떤 자식도 커지지 않고 행을 채우지 못할 때 자식들이 놓이는 곳. |

각 자식은 레이아웃이 읽는 스타일 힌트 두 개를 가집니다.

| 힌트 | 기본값 | 설명 |
|---|---|---|
| `basis` | `0` | 자식이 요청하는 셀 수. 순서대로 먼저 주어집니다. |
| `grow` | `1` | 모든 basis를 준 뒤 남은 자리에서의 가중치. `0`이면 basis 크기를 유지합니다. |

숨긴 자식은 자리도 간격도 받지 않습니다. 자식의 스타일을 바꾸거나 자식을 숨기면 나머지가 다시 배치됩니다.

## 참고 항목

- [라이브러리 레퍼런스의 `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md#레이아웃)
