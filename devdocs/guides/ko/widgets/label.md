<!-- source: b17231b80132 -->
# Label

옆에 있는 컨트롤에 속한 캡션입니다. Turbo Vision의 `TLabel`입니다. 표시된 글자를 누르거나 레이블을 클릭하면 `link`가 가리키는 컨트롤로 키보드가 옮겨 가며, 그 컨트롤이 키보드를 가진 동안 레이블이 밝게 표시됩니다.

![대화 상자 안에서 입력줄 두 개 옆에 놓인 레이블 두 개](../../en/widgets/shots/label.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link`는 같은 문서의 `id`를 받습니다. 캡션과 그 줄을 나란히 두는 경우는 흔해서 따로 위젯이 있습니다. [Field](field.md)입니다.

## Python에서

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `text` | `""` | 캡션입니다. `~A~` 한 군데가 이 레이블에 닿는 글자를 표시합니다. |
| `align` | `"left"` | `left`, `center` 또는 `right`입니다. |
| `link` | `None` | 이 캡션이 속한 컨트롤입니다. 마크업에서는 같은 문서의 `id`입니다. |

## 키

| 키 | 동작 |
|---|---|
| Alt+letter | 연결된 컨트롤로 키보드를 옮깁니다. 글자는 `~`가 표시한 것입니다 |

레이블을 클릭해도 같습니다. 레이블 자체는 키보드를 받지 않습니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
