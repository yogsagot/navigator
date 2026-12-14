<!-- source: c5da391243bf -->
# InputLine

캐럿이 있는, 편집할 수 있는 텍스트 한 줄입니다. Turbo Vision의 `TInputLine`에 해당합니다. 대개 대화 상자 안에 놓이며, 캡션과
기록 단추를 더하는 [Field](field.md) 안에 들어가는 경우가 많습니다.

![대화 상자 안의 입력줄, "readme.txt"를 담고 있음](../../en/widgets/shots/input-line.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value`는 처음 값만 넣을 뿐 절대 바인딩하지 않습니다. 위젯이 키를 누를 때마다 값을 대입하기 때문입니다. 처음 텍스트는
Python에서(`dialog.new_name.value = "readme.txt"`) 또는 생성자 키워드 인수로 주십시오.

## Python에서

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

텍스트는 `accept()`에서, 또는 대화 상자가 응답한 뒤에 `name.value`로 다시 읽으십시오.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `value` | `""` | 텍스트. 처음 값만 넣고, 절대 바인딩하지 않습니다. |
| `max_length` | `0` | 받아들이는 가장 긴 텍스트. `0`이면 제한이 없습니다. |
| `password` | `False` | 모든 문자를 `*`로 보여 주고, 그 어느 것도 복사하지 않습니다. |

## 키

| 키 | 동작 |
|---|---|
| Left, Right, Home, End | 캐럿을 옮깁니다. Ctrl+Left/Right는 단어 단위로, Shift와 함께 누르면 선택합니다 |
| Backspace, Delete | 문자 하나 또는 선택 영역을 지웁니다 |
| Ctrl+Insert, Ctrl+C | 선택 영역을 복사합니다 |
| Shift+Insert, Ctrl+V | 붙여 넣습니다 |
| Down | 줄에 기록이 있으면 기록을 펼칩니다 |

누르면 캐럿이 포인터 아래로 가고, 끌면 선택하며, 더블 클릭하면 단어 하나를 선택합니다.

## 참고 항목

- [라이브러리 레퍼런스의 `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
