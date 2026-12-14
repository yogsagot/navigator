<!-- source: 579f523063ca -->
# GridLayout

같은 크기의 칸에 자식을 놓는 레이아웃으로, 가로로 정해진 열 수만큼 채우고 행 단위로 채워 나갑니다. 자기 자신은 아무것도 그리지 않고 자식을 배치할 뿐이므로, 여기서는 대화 상자 안에서 단추로 된 키패드를 담은 모습으로 보여 줍니다.

![3×3 격자에 단추 아홉 개가 있는 대화 상자](../../en/widgets/shots/grid-layout.svg)

## 마크업에서

자식에는 `x`, `y`, 크기를 주지 않습니다. 레이아웃이 각 자식에 칸을 하나씩 줍니다. 레이아웃 자체는 대화 상자의 다른 자식처럼 배치합니다.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python에서

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

나중에 추가한 자식(`keys.add(...)`)이나 숨긴 자식(`button.visible = False`)이 있으면 나머지가 다시 배치됩니다. 숨긴 자식은 칸을 받지 않습니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `columns` | `1` | 한 행의 칸 수. 행은 보이는 자식에 필요한 만큼 생깁니다. |
| `spacing` | `0` | 두 열 사이, 그리고 두 행 사이의 빈 칸 수. |

모든 열의 너비가 같고 모든 행의 높이가 같습니다. 나눗셈에서 남는 칸은 마지막 열과 행에 돌아갑니다. 병합(span)도, 열마다 다른 크기도 없으며, 자식의 `basis`와 `grow` 힌트는 무시됩니다.

## 참고 항목

- [라이브러리 레퍼런스의 `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md#레이아웃)
