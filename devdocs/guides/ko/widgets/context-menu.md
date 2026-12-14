<!-- source: cb0792a55b81 -->
# ContextMenu

위젯 자신의 메뉴로, 사용자가 가리키는 곳에서 열립니다. 오른쪽 클릭, Menu 키 또는 Shift+F10입니다. 원본과 다른 점입니다. DOS Navigator와 Turbo Vision에는 없었습니다. 두 부분으로 됩니다. `ContextMenu`는 그것이 속한 위젯의 자식으로 선언되는 [SubMenu](menu-bar.md#submenu-menuitem과-menuline)로, 메뉴 막대에는 결코 들어가지 않습니다. `ContextMenuHost`는 그 메뉴를 [PopupMenu](popup-menu.md)로 열고 고른 명령을 호스트에서 실행하는 믹스인입니다.

![창 안의 목록, 한 행 위에 컨텍스트 메뉴가 열려 있음](../../en/widgets/shots/context-menu.svg)

## 마크업에서

[Window](window.md)에는 믹스인이 필요 없습니다. 그 `local_menu`가 열리는 메뉴입니다. 거기에 `ContextMenu` 자식을 지정하거나, 메뉴 막대도 보여 주는 `SubMenu`를 지정하면 둘이 하나의 목록이 됩니다.

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

[InputLine](input-line.md)에는 자체 *잘라내기*, *복사*, *붙여넣기*, *지우기*, *모두 선택*이 있습니다.

## Python에서

다른 위젯은 `ContextMenuHost`를 믹스인으로 넣고 `ContextMenu` 자식을 가집니다.

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

고른 명령은 키보드를 가진 위젯이 아니라 호스트에서 실행되므로, 호스트의 `on_*` 핸들러와 `commands:`가 응답합니다.

## 훅

호스트는 다음을 오버라이드할 수 있으며, 각각 기본 동작이 있습니다.

| 메서드 | 기본값 | 설명 |
|---|---|---|
| `context_menu()` | 처음으로 보이는 `ContextMenu` 자식 | 지금 보여 줄 메뉴, 없으면 None입니다. 포인터 아래에 무엇이 있는지에 따라 메뉴를 만들려면 오버라이드하십시오. |
| `prepare_context(x, y)` | 아무것도 하지 않음 | 상자가 열리기 전에 호스트 자신의 커서를 클릭한 곳으로 옮깁니다. |
| `context_point()` | 캐럿 아래, 없으면 `(1, 1)` | 키보드로 열 때 상자가 열리는 곳입니다. |
| `context_focus` | `True` | 메뉴를 열면 호스트가 키보드를 가지는지 여부입니다. |

오른쪽 단추에 다른 의미를 주는 호스트는 클릭에 대해 `context_menu()`에서 None을 돌려줍니다.

다른 코드는 `contribute(HostClass, add)`로 한 클래스의 모든 호스트에 항목을 더하며, 여기서 `add(host, menu)`가 항목을 더합니다. 더한 항목은 상자가 닫힐 때 다시 빠지고, `withdraw()`는 기여를 거둬들입니다.

## 키

| 키 | 동작 |
|---|---|
| 오른쪽 클릭 | 포인터 위치에서 준비한 다음 그 자리에서 메뉴를 엽니다 |
| Menu, Shift+F10 | `ShowContextMenu` 명령입니다. `context_point()`에서 메뉴를 엽니다 |

상자 안에서는 키가 [PopupMenu](popup-menu.md)의 것이며, 오른쪽 단추로도 고를 수 있습니다.

## 참고 항목

- [라이브러리 레퍼런스의 `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [창과 메뉴](../10-windows-and-menus.md)
