<!-- source: 6d035ea79436 -->
# RadioButtons

선택지의 열로, 정확히 하나만 선택됩니다. Turbo Vision의 `TRadioButtons`입니다. 그 `value`는 선택된 것의 인덱스입니다. [CheckBoxes](check-boxes.md)와 마찬가지로 [Cluster](cluster.md)입니다.

![대화 상자 안의 라디오 단추 세 개, 둘째 것이 선택되어 있음](../../en/widgets/shots/radio-buttons.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python에서

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

답은 인덱스로 읽어도 되고 그 캡션으로 읽어도 됩니다.

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `items` | `[]` | 캡션들. 각각 `~A~` 글자를 둘 수 있습니다. |
| `value` | `0` | 선택된 항목의 인덱스. |
| `sel` | `0` | 키보드가 놓인 항목. 여기서는 이것을 옮기면 항목도 선택됩니다. |
| `enable_mask` | `-1` | 선택할 수 있는 항목으로, 항목마다 비트 하나. 비트를 지우면 그 항목이 회색이 됩니다. |
| `tooltips` | `[]` | 각 항목의 툴팁으로, `items`와 순서를 맞춥니다. |
| `choice` | | 선택된 캡션으로, `~` 표시는 빠집니다(읽기 전용). |

`height`에 들어가지 않는 행은 다음 열로 이어집니다.

## 키

| 키 | 동작 |
|---|---|
| Up, Down, Home, End | 이동하고, 이동한 항목을 선택 |
| Left, Right | 열이 여럿일 때 다음 열 |
| Space | 항목 선택 |
| Alt+letter, letter | 캡션이 그 글자를 표시한 항목 선택 |

클릭하면 포인터 아래의 항목이 선택됩니다.

## 참고 항목

- [라이브러리 레퍼런스의 `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
