<!-- source: ca34f140d756 -->
# MenuBar

화면 맨 위를 따라 놓인 메뉴의 줄로, Turbo Vision의 `TMenuBar`입니다. F10이나 Alt+문자로 메뉴를 펼칩니다. 그 메뉴들은 [SubMenu](#submenu-menuitem과-menuline)이며, 각각 항목, 구분선, 그리고 다시 하위 메뉴를 담습니다.

![File 메뉴가 펼쳐진 메뉴 막대](../../en/widgets/shots/menu-bar.svg)

## 마크업에서

메뉴는 트리로 씁니다. 인라인 형식에서는 각 항목이 한 줄에 들어갑니다.

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

모든 하위 메뉴에 `id`를 주십시오. Python에서 그것을 찾는 방법입니다(`main_menu.window`). File 항목들은 아직 명령을 지정하지 않았으므로 회색으로 표시됩니다. 아래 Python 예제처럼 각각에 애플리케이션이 처리하는 명령의 `command=`를 주십시오.

## Python에서

`MenuBar`와 `SubMenu`는 메뉴를 만들고 바꾸는 같은 메서드를 공유합니다. 기준(`before=`, `after=`)은 항목, 물결표를 뺀 그 영어 캡션, 또는 명령입니다.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

항목은 애플리케이션 안의 무언가가 그 명령을 실행할 수 있는 동안 활성화됩니다. `commands:` 블록이나, 포커스를 가진 위젯 또는 그 부모 중 하나의 `on_<command>` 핸들러가 그것입니다.

항목은 애플리케이션이 실행되는 동안에도 바꿀 수 있습니다.

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem과 MenuLine

| 위젯 | 설명 | 그 줄 |
|---|---|---|
| `SubMenu` | 메뉴 막대 위나 다른 메뉴 안의 메뉴 상자 | `text`, `id`, `tooltip`, `help_topic`; 창이 그것을 메뉴 막대에 더할 때는 `after`/`before` |
| `MenuItem` | 명령 하나를 요청하는 항목 하나 | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | 구분선 | 없음 |

- 지금 아무것도 그 명령을 실행할 수 없는 항목은 회색으로 표시됩니다. `command`가 없는 항목은 메뉴 막대에서 늘 회색입니다(대신 [PopupMenu](popup-menu.md)가 그 항목으로 답합니다).
- `key`는 어떤 키 테이블도 그 명령을 바인딩하지 않은 동안에만 표시됩니다. 바인딩된 키는 바인딩에서 읽어 옵니다.
- 항목 옆의 ✓는 명령의 `checks()`입니다. `ticked: True`는 그와 상관없이 표시합니다.

## 키

| 키 | 동작 |
|---|---|
| F10 | 첫 메뉴 펼치기 |
| Alt+letter | 캡션이 그 글자를 표시한 메뉴 펼치기 |
| Left, Right | 이웃한 메뉴 |
| Up, Down, Home, End | 열린 메뉴 안에서 이동 |
| Enter, 글자 | 강조된 항목이나 표시된 항목 실행 |
| Esc | 메뉴 닫기 |

## 참고 항목

- [라이브러리 레퍼런스의 `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [창과 메뉴](../10-windows-and-menus.md)
