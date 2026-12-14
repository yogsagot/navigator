<!-- source: ea6e78e6edaf -->
# DropDown

단추가 대화 상자의 줄 위로 펼치는 상자입니다. 테두리가 있고, 그림자를 드리우며, 모달로서 대화 상자 위에 놓이고, Esc나 선택, 바깥 클릭으로 다시 닫힙니다. 직접 배치하는 위젯이 아니라 라이브러리의 세 드롭다운, 곧 [HistoryList](history-list.md)(목록), [DateButton](date-button.md)의 `Calendar`(한 달), [TimeButton](time-button.md)의 `TimePicker`(시계 문자판)가 함께 쓰는 기반이며, 직접 만드는 드롭다운의 기반이기도 합니다.

![사용자 목록이 대화 상자 위로 펼쳐진 선택 필드](../../en/widgets/shots/drop-down.svg)

## 마크업에서

드롭다운은 선언하지 않습니다. 선언하는 것은 그것을 펼치는 단추입니다. 여기서는 [ChoiceField](choice-field.md)의 `▐↓▌`가 그 `choices`의 `HistoryList`를 펼칩니다.

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Python에서

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()`은 키나 줄 위의 클릭처럼 코드에서 그것을 펼칩니다.

## 직접 만드는 드롭다운

`DropDown`을 그것이 되는 뷰 다음에 믹스인으로 넣고, `pin_rect`로 화면 좌표에 배치한 뒤 애플리케이션의 `overlay`에 넘기십시오. `close()`가 그것을 닫습니다.

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `close_on_outside_click` | `True` | 바깥을 클릭하면 Esc처럼 닫히는지 여부. |
| `shadow` | `True` | 창의 그림자를 드리웁니다(클래스 속성). |

처음부터 모달입니다. 닫힐 때까지 키보드는 그 안에 머뭅니다.

## 키

| 키 | 동작 |
|---|---|
| Esc | 아무것도 고르지 않고 닫기 |
| Enter, 더블 클릭 | 선택(뷰 자체의 `choose()`) |

뷰 자체의 키가 먼저입니다. `HistoryList`는 화살표로 움직이고 입력하는 대로 검색합니다.

## 참고 항목

- [라이브러리 레퍼런스의 `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
