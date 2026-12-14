<!-- source: 4d80a046ef86 -->
# WindowList

행이 창인 목록입니다. DOS Navigator의 `TWindowList`로, [창 관리자](window-manager-dialog.md) 안의 목록입니다. 각 행은 창의 번호와 그 `list_name()`이며, 커서가 작업할 창 위에 있으므로 나란히 맞춰 둘 별도의 목록이 필요 없습니다.

![대화 상자 안에 번호와 함께 나열된 창 세 개](../../en/widgets/shots/window-list.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

목록은 Python에서 채웁니다. `dialog.windows.show(desktop.windows())`입니다.

## Python에서

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)`는 창들을 나열하며, 새 창마다 한 번씩 `list_name()`을 묻습니다. 이름이 빈 창은 빠집니다. `selected`는 커서 아래의 창입니다.

## 프로퍼티

`WindowList`는 [ListViewer](list-viewer.md)이며, 그 `items`가 창들입니다.

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `items` | `[]` | 나열된 창들입니다. `show()`로 설정합니다. |
| `cursor` | `0` | 커서가 있는 행입니다. |
| `selected` | | 커서 아래의 창, 없으면 None입니다. |

## 이벤트와 키

| 키 | 동작 |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | 커서를 움직입니다 |
| Enter, 더블 클릭 | `ChosenEvent`를 내보내며, 그 `node`가 창입니다 |
| 1 .. 9 | 그 번호의 창을 바로 고릅니다 |

## 참고 항목

- [라이브러리 레퍼런스의 `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [창과 메뉴](../10-windows-and-menus.md)
