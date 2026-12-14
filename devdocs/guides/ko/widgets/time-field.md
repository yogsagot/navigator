<!-- source: 2238d4e7a151 -->
# TimeField

캡션, 시각을 담는 줄, 그리고 시계 문자판을 펼쳐 거기서 시각을 고르게 하는 `▐↓▌` 단추입니다. 기록 단추가 [TimeButton](time-button.md)인 [Field](field.md)입니다. 줄은 `time_format`이 정하는 자리에 숫자가 들어가는 [MaskedLine](masked-line.md)입니다.

![대화 상자 안에서 09:30:00을 담고 있는 시각 필드](../../en/widgets/shots/time-field.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

[DateField](date-field.md)와 마찬가지로 `TimeField`에는 자기 높이가 없습니다. `height: 1`을 쓰십시오. `value`는 `time_format`의 표기로 된 줄의 텍스트입니다. 필드를 만든 뒤에 설정하십시오.

12시간 형식(`%I:%M %p`)은 `am`/`pm`으로 읽고 씁니다. `%S`가 없는 형식은 문자판에서도 초를 뺍니다.

## Python에서

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `label_text` | `""` | 캡션으로, `~A~` 하나를 담습니다. |
| `label_width` | `12` | 줄이 시작되기 전에 캡션이 차지하는 열 수. |
| `time_format` | `"%H:%M:%S"` | 줄이 시각을 표기하는 방식으로, `strftime`의 지시자로 씁니다. |
| `value` | `""` | 줄의 텍스트(그 `MaskedLine`의 `value`의 별칭). |

자식들에는 id가 있습니다. `caption`([Label](label.md)), `entry`([MaskedLine](masked-line.md)), `picker`([TimeButton](time-button.md))입니다.

## 키

| 키 | 동작 |
|---|---|
| 숫자 | 형식이 정한 자리에 덮어써서 입력 |
| Up, Down | 캐럿 아래 자리만큼 시각을 올리거나 내림. 하루를 넘으면 처음으로 돌아갑니다 |
| Alt+Down | 시계 문자판 펼치기 |
| Alt+letter | 캡션의 표시된 글자로 줄에 포커스 |

올리고 내림은 시계처럼 자리올림이 됩니다. `23:59:30`에 1분을 더하면 `00:00:30`입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
