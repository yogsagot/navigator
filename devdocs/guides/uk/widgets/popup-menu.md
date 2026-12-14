<!-- source: 2dc25dfcc489 -->
# PopupMenu

Вікно меню, відкрите саме по собі, будь-де, яке відповідає вибраним пунктом: `TMenuPopup` Turbo Vision, те, що DOS
Navigator запускав, щоб запропонувати літери дисків над панеллю. Воно працює так, як діалог: `execute()` повертає
вибраний `MenuItem` або None для Esc.

![Спливне меню із заголовком «Go to» і відкритим поруч підменю Recent](../../en/widgets/shots/popup-menu.svg)

Його пунктам команда не потрібна: спливне меню відповідає пунктом, а викликач діє відповідно. Пункт, який таки
називає команду, сірий, поки ніщо не може її виконати.

## У розмітці

Пункти -- це `SubMenu`, оголошене як будь-яке меню; спливне меню створюють і запускають із Python:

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

Запускайте його із завдання, яке запускає обробник, ніколи не очікуючи (await) всередині обробника, і прочитайте
відповідь:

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

## Властивості

Усі вони -- аргументи конструктора: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | Типово | Що це |
|---|---|---|
| `menu` | порожнє `SubMenu` | Пункти. |
| `x`, `y` | `0`, `0` | Верхній лівий кут вікна на екрані; якщо вікно не вміщається, його зсувають назад на екран. |
| `current` | `-1` | Пункт, вибраний під час відкриття; -1 -- перший, який можна вибрати. |
| `title`, `footer` | `""` | Надписи у верхній і нижній рамці вікна. |
| `behind` | `None` | Віджет, з погляду якого вирішується, чи доступна команда пункту. |
| `keys` | `()` | Клавіші, що закривають вікно на вибраному пункті; `pressed` каже, яка саме, `selected` -- де. |
| `buttons` | `("left",)` | Кнопки миші, що роблять вибір; контекстне меню додає `"right"`. |
| `submenu` | `None` | `(index, current)`: підменю першого вікна, яке відкривається одразу, і його пункт, який слід вибрати. |
| `hints` | `()` | Що каже рядок клавіш, поки меню відкрите, як пари `(label, caption)`. |
| `help_topic` | `""` | Що показує F1, коли вибраний пункт не називає теми. |

Після закриття `selected` -- індекс пункту, який був вибраний, а `pressed` -- клавіша з `keys`, що його закрила, або
None. Вікно, вище за екран, обрізається до нього й прокручується.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Up, Down, Home, End | Рух із пропуском розділювачів і переходом по колу |
| PgUp, PgDn | На висоту вікна, коли воно прокручується |
| Enter, позначена літера | Вибрати; підменю відкривається поруч зі своїм пунктом |
| Right, Left | Відкрити вибране підменю; закрити верхнє вікно |
| Esc | Закрити верхнє вікно; останнє відповідає None |
| F1 | Довідка: `help_topic` вибраного пункту |

Клацання вибирає те, над чим кнопку відпущено; натискання поза всіма вікнами закриває спливне меню.

## Див. також

- [`PopupMenu` у довіднику бібліотеки](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Вікна та меню](../10-windows-and-menus.md)
