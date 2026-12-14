<!-- source: 2dc25dfcc489 -->
# PopupMenu

혼자서 아무 곳에나 열리고, 선택된 항목으로 답하는 메뉴 상자입니다. Turbo Vision의 `TMenuPopup`이며, DOS Navigator가 패널 위에 드라이브 문자를 내놓을 때 실행하던 것입니다. 대화 상자처럼 실행됩니다. `execute()`는 선택된 `MenuItem`을, Esc이면 None을 돌려줍니다.

!["Go to"라는 제목의 팝업, 그 옆에 Recent 하위 메뉴가 열려 있음](../../en/widgets/shots/popup-menu.svg)

그 항목에는 명령이 필요 없습니다. 팝업은 항목으로 답하고, 호출한 쪽이 그에 따라 동작합니다. 명령을 지정한 항목은 아무것도 그 명령을 실행할 수 없는 동안 회색으로 표시됩니다.

## 마크업에서

항목은 `SubMenu`로, 여느 메뉴처럼 선언합니다. 팝업은 Python에서 만들고 실행합니다.

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Python에서

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

핸들러 안에서 await하지 말고 핸들러가 시작하는 태스크에서 실행한 뒤, 답을 읽으십시오.

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## 프로퍼티

모두 생성자의 인수입니다: `PopupMenu(menu, x, y, *, ...)`.

| 인수 | 기본값 | 설명 |
|---|---|---|
| `menu` | 빈 `SubMenu` | 항목. |
| `x`, `y` | `0`, `0` | 화면에서 상자의 왼쪽 위 모서리. 들어가지 않으면 화면 안으로 되돌려 놓습니다. |
| `current` | `-1` | 열릴 때 선택되는 항목. -1이면 선택할 수 있는 첫 항목. |
| `title`, `footer` | `""` | 상자의 위와 아래 테두리의 캡션. |
| `behind` | `None` | 항목의 명령이 활성화되는지를 그 관점에서 정하는 위젯. |
| `keys` | `()` | 선택된 항목에서 상자를 닫는 키. `pressed`가 어느 키인지, `selected`가 어디서인지 알려 줍니다. |
| `buttons` | `("left",)` | 선택하는 마우스 단추. 컨텍스트 메뉴는 `"right"`를 더합니다. |
| `submenu` | `None` | `(index, current)`: 첫 상자에서 곧바로 열 하위 메뉴와, 그 안에서 선택할 항목. |
| `hints` | `()` | 열려 있는 동안 키 막대에 표시할 내용으로, `(label, caption)` 쌍. |
| `help_topic` | `""` | 선택된 항목이 항목을 지정하지 않을 때 F1이 보여 주는 것. |

닫힌 뒤 `selected`는 선택되어 있던 항목의 인덱스이고, `pressed`는 상자를 닫은 `keys`의 키이며, 없으면 None입니다. 화면보다 높은 상자는 화면에 맞게 잘리고 스크롤됩니다.

## 키

| 키 | 동작 |
|---|---|
| Up, Down, Home, End | 구분선을 건너뛰고 끝에서 처음으로 돌아가며 이동 |
| PgUp, PgDn | 스크롤되는 상자에서 상자 높이만큼 |
| Enter, 표시된 글자 | 선택. 하위 메뉴는 그 항목 옆에 열립니다 |
| Right, Left | 선택된 하위 메뉴 열기, 맨 위 상자 닫기 |
| Esc | 맨 위 상자 닫기. 마지막 상자는 None으로 답합니다 |
| F1 | 도움말: 선택된 항목의 `help_topic` |

클릭은 단추를 놓은 곳의 것을 선택합니다. 모든 상자 바깥을 누르면 팝업이 닫힙니다.

## 참고 항목

- [라이브러리 레퍼런스의 `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [창과 메뉴](../10-windows-and-menus.md)
