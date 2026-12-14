<!-- source: 5f9aca1879be -->
# TimeButton

시각 줄 옆의 `▐↓▌`와 그것이 펼치는 `TimePicker`입니다. 시, 분, 초를 나란히 놓고 각각의 위아래에 화살표를 둔 작은 시계 판입니다. 단추는 `time_format`에 따라 줄을 읽고, 그 시각(없으면 지금)으로 열리며, 고른 시각을 같은 표기로 다시 씁니다. [TimeField](time-field.md)는 캡션, 줄, 이 단추를 하나로 묶은 것입니다.

![09:30:00에서 선택기가 펼쳐진 시각 줄](../../en/widgets/shots/time-button.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link`는 단추가 읽고 채우는 줄을 가리킵니다. 줄에서 Alt+Down을 누르면 단추를 클릭할 때처럼 선택기가 펼쳐집니다.

## Python에서

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()`은 코드에서 선택기를 펼칩니다. `TimePicker`를 돌려주며, 줄이 시각을 받을 수 없으면 `None`을 돌려줍니다.

## TimePicker

| `TimePicker` 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `values` | `(0, 0, 0)` | 시, 분, 초로, 언제나 24시간제입니다. |
| `column` | `0` | 키가 바꾸는 것이 그중 어느 것인지입니다. 0, 1 또는 2입니다. |
| `seconds` | `True` | 초를 보여 주고 바꾸는지 여부입니다. |
| `twelve` | `False` | 시를 1부터 12로 보여 주고 마지막에 `am`/`pm` 열을 두는지 여부입니다. |

단추는 형식에 따라 `seconds`와 `twelve`를 설정합니다. `%S`가 있으면 초를, `%p`가 있으면 `am`/`pm` 열을 보여 줍니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `link` | `None` | 단추가 읽고 채우는 줄입니다. |
| `time_format` | `"%H:%M:%S"` | 줄이 시각을 쓰는 방식으로, `strftime`의 지시자로 씁니다. |

## 키

줄 안에서:

| 키 | 동작 |
|---|---|
| Alt+Down | 선택기를 펼칩니다 |
| Up, Down | 캐럿 아래 자리만큼 시각을 바꿉니다 |

선택기 안에서:

| 키 | 동작 |
|---|---|
| Left, Right, Tab, Shift+Tab | 시, 분 또는 초를 고릅니다 |
| Up, Down | 고른 것을 1씩 바꾸며, 끝에서는 처음으로 돌아갑니다 |
| PgUp, PgDn | 10씩 바꿉니다 |
| 숫자 두 개 | 값을 설정하고 다음으로 넘어갑니다 |
| N | 지금 |
| A, P | 12시간제 판에서 오전 또는 오후 |
| Enter | 고릅니다. 시각이 줄에 들어갑니다 |
| Esc | 줄을 그대로 두고 닫습니다 |

숫자를 클릭하면 그것을 고르고, `▲`나 `▼`를 클릭하면 값을 바꾸며, 숫자 위에서 휠을 돌리면 그 값을 바꿉니다.

## 참고 항목

- [라이브러리 레퍼런스의 `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
