<!-- source: c05477d6bb32 -->
# Button

가운데 놓인 캡션과 반 블록 그림자를 가진, 누를 수 있는 상자입니다. DOS Navigator가 그리는 Turbo Vision의 `TButton`입니다. `►`와 `◄`는 Enter가 누를 단추를 표시합니다. 눌리면 자신의 `command`를 요청하거나 클릭을 내보냅니다.

![필드 옆에 Browse 단추가 있고 그 아래에 OK와 Cancel이 있는 대화 상자](../../en/widgets/shots/button.svg)

## 마크업에서

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

단추는 두 줄 높이(앞면과 그림자)이고 앞면보다 한 열 넓습니다. `on_click:`은 한 줄짜리 핸들러입니다. 그 줄이 없으면 `id`가 있는 자식의 클릭은 Python 절반에 `on_<id>_click`으로 전달됩니다.

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python에서

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

클릭을 내보내는 대신 명령을 실행하는 단추는 그 명령을 `command=`로 받습니다. 명령 클래스나 인스턴스이며, 키나 메뉴 항목이 요청하는 것과 같은 방식으로 요청됩니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `text` | `""` | 캡션입니다. `~A~` 한 군데가 단추를 누르는 글자를 표시합니다. |
| `default` | `False` | 대화 상자 어디에서든 Enter가 이 단추를 누르는지 여부입니다. 대화 상자마다 하나입니다. |
| `command` | `None` | 눌렸을 때 요청할 명령 클래스나 인스턴스입니다. `None`이면 대신 클릭을 내보냅니다. |
| `flat` | `False` | 그림자 없이, 앞면이 사각형을 채우도록 그립니다. 줄 옆에 놓는 한 줄짜리 작은 단추입니다. |
| `down` | `False` | 눌린 모양으로 그리는지 여부입니다. 마우스나 Space로 누르고 있는 동안입니다. |

## 이벤트와 키

| 이벤트 | 시점 |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, 자신의 Alt+letter 또는 클릭으로 눌렸고 `command`가 없을 때 |

| 키 | 동작 |
|---|---|
| Enter, Space | 누릅니다. Space는 키를 뗄 때 클릭합니다 |
| Alt+letter | 대화 상자 어디에서든 키보드를 가져오고 누릅니다 |
| Left, Up, Right, Down | 같은 줄의 이웃 단추로 키보드를 옮깁니다 |

클릭은 마우스 단추를 단추 위에서 놓을 때 일어납니다. 툴팁은 단추를 누르는 키를 알려 줍니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md), [이벤트, 명령, 키](../05-events-commands-keys.md)
