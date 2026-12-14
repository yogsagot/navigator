<!-- source: 150e2eb92d86 -->
# Spacer

빈 공간입니다. 자기 영역을 배경으로만 채우고 그 밖에는 아무것도 하지 않는 위젯입니다. 레이아웃 안에서는 남은 공간을
차지해 이웃들을 서로 떼어 놓습니다. 여기서는 단추 행에서 *Help*를 왼쪽에, *OK*와 *Cancel*을 오른쪽에 둡니다.

![단추가 떨어져 있는 대화 상자: 왼쪽에 Help, 오른쪽에 OK와 Cancel](../../en/widgets/shots/spacer.svg)

## 마크업에서

단추들은 자기 너비(`basis`)를 요청하고 나머지에서 몫을 받지 않습니다(`grow: 0`). 스페이서는 아무것도 말하지 않으므로
늘어납니다.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Python에서

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## 프로퍼티

자체 프로퍼티는 없습니다. 결정된 스타일의 배경으로 그려지므로, 스타일시트 규칙이나 `inline_style`로 색을 칠할 수
있습니다. 레이아웃 안에서는 다른 자식과 마찬가지로 `basis`와 `grow` 힌트를 받습니다(따로 지정하지 않으면 `grow`는 1).

`Spacer`는 Python만으로 작성되었습니다. `render`를 가진 평범한 `Widget` 하위 클래스이며, 마크업 절반이 없습니다.
Python만으로 된 컴포넌트의 가장 작은 예입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [컴포넌트](../08-components.md)
