<!-- source: 9a294b3f4fbf -->
# DateField

캡션, 날짜를 담는 줄, 그리고 날짜를 고를 달력을 펼치는 `▐↓▌` 단추로 이루어집니다. [Field](field.md)의 일종으로,
기록 단추가 [DateButton](date-button.md)입니다. 줄은 `date_format`이 정한 자리에 숫자가 들어가는
[MaskedLine](masked-line.md)입니다.

![대화 상자 안에서 15-03-2026을 담고 있는 날짜 필드](../../en/widgets/shots/date-field.svg)

## 마크업에서

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

[Field](field.md)와 달리 `DateField`에는 자체 높이가 없으므로 `height: 1`을 쓰십시오. `value`는 줄의 텍스트이며
`date_format`의 표기를 따릅니다. Python에서 값을 넣고(`dialog.due.value = "15-03-2026"`) 같은 방식으로 다시 읽으십시오.
`datetime.datetime.strptime(value, format)`이 그것을 날짜로 바꿉니다.

## Python에서

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `label_text` | `""` | 캡션. `~A~` 구간이 하나 있습니다. |
| `label_width` | `12` | 줄이 시작되기 전에 캡션이 차지하는 열 수. |
| `date_format` | `"%d-%m-%Y"` | 줄이 날짜를 표기하는 방식. `strftime`의 지시자로 씁니다. |
| `value` | `""` | 줄의 텍스트(그 `MaskedLine`의 `value`의 별칭). |

자식에는 id가 있습니다. `caption`([Label](label.md)), `entry`([MaskedLine](masked-line.md)), `picker`
([DateButton](date-button.md))입니다.

## 키

| 키 | 동작 |
|---|---|
| 숫자 | 형식이 정한 자리에 덮어 입력됩니다 |
| Up, Down | 캐럿 아래 자리만큼 날짜를 바꿉니다: 하루나 열흘, 한 달이나 열 달, 한 해에서 천 년까지 |
| Alt+Down | 달력을 펼칩니다 |
| Alt+letter | 캡션에 표시된 글자가 줄에 포커스를 줍니다 |

바꾸기는 달력처럼 올림됩니다. `31-10-2026`에 하루를 더하면 `01-11-2026`입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
