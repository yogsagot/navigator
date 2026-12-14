<!-- source: ca7062c22550 -->
# MenuBox

열린 메뉴 하나로, 테두리가 있는 항목의 열이며 그중 하나가 선택되어 있습니다. Turbo Vision의 `TMenuBox.Draw`가 그리는 그대로 그립니다. [MenuBar](menu-bar.md)는 자기 캡션 아래에 이것을 펼치고, [PopupMenu](popup-menu.md)는 아무 곳에나 이것을 엽니다. `MenuBox`는 그들이 그리는 것일 뿐이며, 자기 키는 받지 않습니다.

!["Edit"이라는 제목의 메뉴 상자, 둘째 항목이 선택되어 있고 하나는 회색](../../en/widgets/shots/menu-box.svg)

애플리케이션이 상자를 직접 만드는 일은 드뭅니다. [SubMenu](menu-bar.md#submenu-menuitem과-menuline)를 쓰고 메뉴 막대나 팝업이 그것을 열게 합니다. 미리 보기처럼 키보드를 받지 않는 메뉴를 그리려면 직접 만드십시오.

## 마크업에서

상자가 보여 주는 것은 `SubMenu`의 항목입니다. 상자 자체는 그것을 여는 쪽이 만듭니다.

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Python에서

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)`는 *menu*를 담는 상자가 차지하는 `(width, height)`입니다. 너비는 가장 넓은 항목에 여섯, 그 키, 공백 두 칸을 더한 것으로 열보다 작아지지 않으며, 높이는 항목마다 한 행에 테두리 두 행을 더한 것입니다. 그보다 짧게 연 상자는 스크롤되며, 항목이 가려진 쪽 테두리에 `▲`와 `▼`가 표시됩니다.

## 프로퍼티

| 이름 | 기본값 | 설명 |
|---|---|---|
| `menu` | `None` | 보여 주는 `SubMenu`. 생성자의 첫 인수. |
| `current` | `-1` | 선택된 항목으로, `entries()`의 인덱스. 없으면 -1. |
| `title` | `""` | 위 테두리 가운데의 캡션. 상자는 그것이 들어가도록 넓어집니다. |
| `footer` | `""` | 아래 테두리 가운데의 캡션. |
| `behind` | `None` | 어느 항목이 활성화될지를 그 관점에서 정하는 위젯. |
| `shadow` | `True` | Turbo Vision의 그림자를 드리웁니다. |

항목이 `disabled`이거나 `behind`에서 아무것도 그 명령을 실행할 수 없으면 회색으로 표시됩니다. 켜진 토글에는 `√` 표시가 붙습니다. 스타일시트용 파트는 `MenuBox::item`과 `MenuBox::hotkey`이며, 각각 `:selected`와 `:disabled`가 있습니다.

## 키

없습니다. 상자를 연 메뉴 막대나 팝업이 `current`를 옮기고 선택합니다. 그들은 `step(delta)`, `move(delta)`, `page(delta)`로 구분선을 건너뛰며 그것을 옮깁니다.

## 참고 항목

- [라이브러리 레퍼런스의 `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [창과 메뉴](../10-windows-and-menus.md)
