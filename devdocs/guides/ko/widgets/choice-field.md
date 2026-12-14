<!-- source: 5cc31465d886 -->
# ChoiceField

캡션, [ChoiceLine](choice-line.md), 그리고 선택지를 펼치는 `▐↓▌` 단추를 한 줄에 둔 것입니다. 값이 고정된 목록 중 하나만 될 수 있는 [Field](field.md)입니다. 마크업만으로 된 위젯으로, 셋을 담은 `HorizontalLayout`입니다.

![대화 상자 안의 선택 필드 두 개, 소유자 "root"와 그룹 "staff"](../../en/widgets/shots/choice-field.svg)

## 마크업에서

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Python에서

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value`와 `choices`는 줄과 단추의 것에 대한 별칭이므로, 호출하는 쪽은 안으로 손을 뻗지 않고 `dialog.owner.value`로 씁니다. 별칭은 필드가 자식을 만든 뒤에야 대상에 닿으므로, 생성자 키워드 인수로 주지 말고 생성한 뒤에 설정하십시오.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `label_text` | `""` | 캡션입니다. `~A~` 글자 하나가 줄에 포커스를 줍니다. |
| `label_width` | `12` | 줄 앞에서 캡션이 차지하는 열 수입니다. |
| `value` | `""` | 줄의 텍스트입니다. `choices` 중 하나이거나 처음 넣어 준 값입니다. |
| `choices` | `[]` | 단추가 펼치는 목록입니다. |
| `key` | `""` | 필드를 채우고 거두는 페이지를 위해, 이름으로 나타낸 편집 대상입니다. |

높이는 한 줄입니다. 그 아래에 `height: 1`을 쓰지 마십시오. 자식은 `caption`, `entry`, `history`입니다.

## 키

[ChoiceLine](choice-line.md)과 같습니다. Tab, Shift+Tab, Esc, Up, Down, Alt+문자를 뺀 모든 키가 목록을 펼치고, 인쇄 가능한 키는 목록을 검색합니다. Alt와 캡션의 글자는 키보드를 줄로 옮깁니다.

## 참고 항목

- [라이브러리 레퍼런스의 `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
