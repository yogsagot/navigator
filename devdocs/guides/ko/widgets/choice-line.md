<!-- source: ff1567019586 -->
# ChoiceLine

입력하는 줄이 아니라 고르는 줄입니다. 그 텍스트는 정해진 목록에서만 올 수 있으며, 옆의 `▐↓▌` 단추가 그 목록을 펼칩니다. 모양과 포커스를 받는 방식은 [InputLine](input-line.md)과 같으므로 오타가 생길 수 없습니다. 대부분의 대화 상자는 캡션과 단추를 더해 주는 [ChoiceField](choice-field.md)를 통해 이것을 씁니다.

!["root"가 들어 있는 선택 줄과 그 펼침 단추](../../en/widgets/shots/choice-line.svg)

## 마크업에서

목록은 단추의 것으로, `choices`를 받아 줄에 연결된 `History`입니다.

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python에서

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()`은 코드에서 목록을 펼치고, `owner.value`가 선택된 값입니다.

## 프로퍼티

`ChoiceLine`은 [InputLine](input-line.md)의 프로퍼티에 아무것도 더하지 않습니다. `value`는 텍스트로, 단추의 `choices` 중 하나이거나 처음에 채워 넣은 값입니다. 목록은 연결된 `History`의 `choices`입니다.

## 키

| 키 | 동작 |
|---|---|
| 아래 키를 뺀 모든 키, Enter 포함 | 목록을 펼칩니다. 인쇄 가능한 키는 목록의 검색도 시작하므로 `ro`를 치면 `root`에 닿습니다 |
| Tab, Shift+Tab, Esc, Alt+letter | 대화 상자에 맡깁니다 |
| Up, Down | 대화 상자에 맡깁니다 |

클릭해도 목록이 펼쳐지며, 붙여넣기는 거부됩니다. 펼친 목록에서 Enter나 더블 클릭은 그 항목을 고르고, Esc는 줄을 그대로 둡니다.

## 참고 항목

- [라이브러리 레퍼런스의 `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
