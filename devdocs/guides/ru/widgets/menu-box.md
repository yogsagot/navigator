<!-- source: ca7062c22550 -->
# MenuBox

Одно открытое меню: столбец пунктов в рамке, один из которых выделен, нарисованный так, как рисует его
`TMenuBox.Draw` Turbo Vision. [MenuBar](menu-bar.md) выбрасывает его под своей надписью, а [PopupMenu](popup-menu.md)
открывает его где угодно; `MenuBox` -- это то, что они рисуют, и собственных клавиш у него нет.

![Окно меню с заголовком "Edit", выделен второй пункт, один серый](../../en/widgets/shots/menu-box.svg)

Приложение редко создаёт окно меню само: оно пишет [SubMenu](menu-bar.md#submenu-menuitem-и-menuline) и
позволяет строке меню или всплывающему меню открыть его. Создайте его напрямую, чтобы нарисовать меню, которое не
получает клавиатуру, например для предпросмотра.

## В разметке

То, что показывает окно, -- это пункты `SubMenu`; само окно создаёт тот, кто его открывает:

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

## На Python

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

`MenuBox.measure(menu)` -- это `(width, height)`, которые занимает окно для *menu*: самый широкий пункт плюс шесть,
его клавиша и два пробела, но не меньше десяти; по строке на пункт и две на рамку. Окно, открытое меньшей высоты,
прокручивается, и на его рамке там, где пункты скрыты, видны `▲` и `▼`.

## Свойства

| Имя | По умолчанию | Что это |
|---|---|---|
| `menu` | `None` | Показываемое `SubMenu`; первый аргумент конструктора. |
| `current` | `-1` | Выделенный пункт, индекс в `entries()`; -1, если нет. |
| `title` | `""` | Надпись по центру верхней рамки; окно расширяется, чтобы её вместить. |
| `footer` | `""` | Надпись по центру нижней рамки. |
| `behind` | `None` | Виджет, с точки зрения которого решается, какие пункты включены. |
| `shadow` | `True` | Отбрасывает тень Turbo Vision. |

Пункт серый, когда он `disabled` или когда ничто не может выполнить его команду с точки зрения `behind`; включённый
переключатель отмечен `√`. Его части для таблицы стилей: `MenuBox::item` и `MenuBox::hotkey`, каждая с `:selected`
и `:disabled`.

## Клавиши

Нет: строка меню или всплывающее меню, открывшие его, двигают `current` и выбирают. `step(delta)`, `move(delta)` и
`page(delta)` -- то, чем они его двигают, пропуская разделители.

## См. также

- [`MenuBox` в справочнике по библиотеке](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Окна и меню](../10-windows-and-menus.md)
