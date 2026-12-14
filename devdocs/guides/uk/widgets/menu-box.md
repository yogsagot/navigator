<!-- source: ca7062c22550 -->
# MenuBox

Одне відкрите меню: стовпець пунктів у рамці, з одним вибраним, намальований так, як його малює `TMenuBox.Draw`
Turbo Vision. [MenuBar](menu-bar.md) розгортає таке вікно під своїм надписом, а [PopupMenu](popup-menu.md) відкриває
його будь-де; `MenuBox` -- це те, що вони малюють, і власних клавіш він не має.

![Вікно меню із заголовком «Edit», другий пункт вибрано, один сірий](../../en/widgets/shots/menu-box.svg)

Застосунок рідко створює вікно меню сам: він пише [SubMenu](menu-bar.md#submenu-menuitem-і-menuline) і дає
рядку меню або спливному меню відкрити його. Створіть його безпосередньо, щоб намалювати меню, яке не бере
клавіатуру, наприклад попередній перегляд.

## У розмітці

Те, що показує вікно, -- це пункти `SubMenu`; саме вікно створює той, хто його відкриває:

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

## У Python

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

`MenuBox.measure(menu)` -- це `(width, height)`, які займає вікно для *menu*: найширший пункт плюс шість, його
клавіша й два пробіли, але не менше десяти; по рядку на пункт і два на рамку. Вікно, відкрите нижчим, прокручується,
з `▲` і `▼` на рамці там, де пункти приховано.

## Властивості

| Назва | Типово | Що це |
|---|---|---|
| `menu` | `None` | Показане `SubMenu`; перший аргумент конструктора. |
| `current` | `-1` | Вибраний пункт, індекс у `entries()`; -1 -- жодного. |
| `title` | `""` | Надпис по центру верхньої рамки; вікно розширюється, щоб його вмістити. |
| `footer` | `""` | Надпис по центру нижньої рамки. |
| `behind` | `None` | Віджет, з погляду якого вирішується, які пункти доступні. |
| `shadow` | `True` | Відкидає тінь Turbo Vision. |

Пункт сірий, коли він `disabled` або коли з `behind` ніщо не може виконати його команду; увімкнений перемикач
позначено `√`. Його частини для таблиці стилів: `MenuBox::item` і `MenuBox::hotkey`, кожна з `:selected` і
`:disabled`.

## Клавіші

Немає: рядок меню або спливне меню, яке його відкрило, рухає `current` і робить вибір. `step(delta)`, `move(delta)`
і `page(delta)` -- це те, чим вони його рухають, пропускаючи розділювачі.

## Див. також

- [`MenuBox` у довіднику бібліотеки](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Вікна та меню](../10-windows-and-menus.md)
