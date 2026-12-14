<!-- source: 2dc25dfcc489 -->
# PopupMenu

Окно меню, открытое само по себе, где угодно, и отвечающее выбранным пунктом: `TMenuPopup` Turbo Vision -- то, что
DOS Navigator запускал, чтобы предложить буквы дисков поверх панели. Оно работает так же, как диалог: `execute()`
возвращает выбранный `MenuItem` или None при Esc.

![Всплывающее меню с заголовком "Go to" и открытым рядом подменю Recent](../../en/widgets/shots/popup-menu.svg)

Его пунктам не нужна команда: всплывающее меню отвечает пунктом, а действует вызывающий код. Пункт, который всё же
называет команду, серый, пока ничто не может её выполнить.

## В разметке

Пункты -- это `SubMenu`, объявленное, как любое меню; само всплывающее меню создаётся и запускается из Python:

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

## На Python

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

Запускайте его из задачи, которую запускает обработчик, а не ожидайте внутри обработчика, и читайте ответ:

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

## Свойства

Все они -- аргументы конструктора: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | По умолчанию | Что это |
|---|---|---|
| `menu` | пустое `SubMenu` | Пункты. |
| `x`, `y` | `0`, `0` | Левый верхний угол окна на экране; сдвигается обратно на экран, если не помещается. |
| `current` | `-1` | Пункт, выделенный при открытии; -1 -- первый, который может быть выделен. |
| `title`, `footer` | `""` | Надписи на верхней и нижней рамке окна. |
| `behind` | `None` | Виджет, с точки зрения которого решается, включена ли команда пункта. |
| `keys` | `()` | Клавиши, закрывающие окно на выделенном пункте; `pressed` говорит, какая, `selected` -- где. |
| `buttons` | `("left",)` | Кнопки мыши, которые выбирают; контекстное меню добавляет `"right"`. |
| `submenu` | `None` | `(index, current)`: подменю первого окна, которое открывается сразу, и выделяемый в нём пункт. |
| `hints` | `()` | Что говорит строка клавиш, пока меню открыто, в виде пар `(label, caption)`. |
| `help_topic` | `""` | Что показывает F1, когда выделенный пункт не называет темы. |

После закрытия `selected` -- индекс пункта, который был выделен, а `pressed` -- клавиша из `keys`, закрывшая его,
или None. Окно выше экрана обрезается по нему и прокручивается.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Up, Down, Home, End | Перемещение, с пропуском разделителей и переходом по кругу |
| PgUp, PgDn | На высоту окна, когда оно прокручивается |
| Enter, отмеченная буква | Выбрать; подменю открывается рядом со своим пунктом |
| Right, Left | Открыть выделенное подменю; закрыть верхнее окно |
| Esc | Закрыть верхнее окно; последнее отвечает None |
| F1 | Справка: `help_topic` выделенного пункта |

Щелчок выбирает то, над чем кнопка отпущена; нажатие вне всех окон закрывает всплывающее меню.

## См. также

- [`PopupMenu` в справочнике по библиотеке](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Окна и меню](../10-windows-and-menus.md)
