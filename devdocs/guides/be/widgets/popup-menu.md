<!-- source: 2dc25dfcc489 -->
# PopupMenu

Скрынка меню, адкрытая сама па сабе, дзе заўгодна, якая адказвае выбраным пунктам: `TMenuPopup` з Turbo Vision — тое, што DOS Navigator запускаў, каб прапанаваць літары дыскаў над панэллю. Яно працуе так, як дыялог: `execute()` вяртае выбраны `MenuItem` або None пры Esc.

![Усплывальнае меню з загалоўкам «Go to» і адкрытым побач падменю Recent](../../en/widgets/shots/popup-menu.svg)

Яго пунктам каманда не патрэбна: усплывальнае меню адказвае пунктам, а той, хто яго выклікаў, дзейнічае паводле яго. Пункт, які ўсё ж называе каманду, шэры, пакуль нішто не можа яе выканаць.

## У разметцы

Пункты — гэта `SubMenu`, аб'яўлены як любое меню; усплывальнае меню ствараецца і запускаецца з Python:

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

## У Python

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

Запускайце яго з задачы, якую запускае апрацоўшчык, ніколі не чакаючы (await) унутры апрацоўшчыка, і прачытайце адказ:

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

## Уласцівасці

Усе яны — аргументы канструктара: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | Па змаўчанні | Што гэта |
|---|---|---|
| `menu` | пусты `SubMenu` | Пункты. |
| `x`, `y` | `0`, `0` | Верхні левы кут скрынкі на экране; калі скрынка не змяшчаецца, яна вяртаецца на экран. |
| `current` | `-1` | Пункт, вылучаны пры адкрыцці; -1 — першы, які можна вылучыць. |
| `title`, `footer` | `""` | Подпісы ў верхняй і ніжняй рамцы скрынкі. |
| `behind` | `None` | Віджэт, з пункту гледжання якога вырашаецца, ці актыўная каманда пункта. |
| `keys` | `()` | Клавішы, якія закрываюць скрынку на вылучаным пункце; `pressed` кажа, якая, `selected` — дзе. |
| `buttons` | `("left",)` | Кнопкі мышы, якія робяць выбар; кантэкстнае меню дадае `"right"`. |
| `submenu` | `None` | `(index, current)`: падменю першай скрынкі, якое трэба адразу адкрыць, і яго пункт, які трэба вылучыць. |
| `hints` | `()` | Што паказвае радок клавіш, пакуль меню адкрыта, як пары `(label, caption)`. |
| `help_topic` | `""` | Што паказвае F1, калі вылучаны пункт не называе тэмы. |

Пасля закрыцця `selected` — індэкс пункта, які быў вылучаны, а `pressed` — клавіша з `keys`, якая яго закрыла, або None. Скрынка, вышэйшая за экран, абразаецца па ім і пракручваецца.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Up, Down, Home, End | Рух з пропускам раздзяляльнікаў і пераходам па крузе |
| PgUp, PgDn | На вышыню скрынкі, калі яна пракручваецца |
| Enter, пазначаная літара | Выбраць; падменю адкрываецца побач са сваім пунктам |
| Right, Left | Адкрыць вылучанае падменю; закрыць верхнюю скрынку |
| Esc | Закрыць верхнюю скрынку; апошняя адказвае None |
| F1 | Дапамога: `help_topic` вылучанага пункта |

Пстрычка выбірае тое, над чым кнопку адпусцілі; націсканне па-за ўсімі скрынкамі закрывае ўсплывальнае меню.

## Глядзіце таксама

- [`PopupMenu` у даведніку па бібліятэцы](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Вокны і меню](../10-windows-and-menus.md)
