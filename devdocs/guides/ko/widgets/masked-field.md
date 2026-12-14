<!-- source: 36b89890519f -->
# MaskedField

캡션과 [MaskedLine](masked-line.md)이 나란히 놓인 것입니다. 정해진 자리에 숫자만 들어가고 그 밖에는 아무것도 들어가지
않습니다. [Field](field.md)와 같은 모양이지만 기록 단추가 없습니다.

![대화 상자 안에서 시각을 담고 있는 마스크 필드](../../en/widgets/shots/masked-field.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python에서

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value`는 안쪽 줄(`field.entry.value`)에 양방향으로 닿습니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `value` | `""` | 줄의 텍스트(`entry.value`의 별칭). |
| `label_text` | `""` | 캡션. `~A~` 구간이 하나 있습니다. |
| `label_width` | `12` | 줄이 시작되기 전에 캡션이 차지하는 열 수. |
| `mask` | `""` | 모양: `9`는 숫자 자리, 그 밖의 문자는 그대로 쓰이는 리터럴. |
| `base` | `10` | 한 자리가 받는 숫자, `0`부터 `base - 1`까지. |
| `page_keys` | `True` | PgUp과 PgDn이 줄을 10씩 바꿀지, 아니면 바깥으로 넘길지 여부. |
| `key` | `""` | 필드가 편집하는 대상의 이름. 필드에 값을 넣고 거두어들이는 페이지가 씁니다. |

부분에는 id가 있습니다. `caption`(`Label`)과 `entry`(`MaskedLine`)입니다.

## 키

Alt+문자는 키보드를 줄로 옮깁니다. 그 밖의 모든 키는 [MaskedLine](masked-line.md)의 것입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
