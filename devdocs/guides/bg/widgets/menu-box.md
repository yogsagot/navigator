<!-- source: ca7062c22550 -->
# MenuBox

Едно отворено меню: колона от записи в рамка, един от които е избран, нарисувана така, както я рисува
`TMenuBox.Draw` на Turbo Vision. [MenuBar](menu-bar.md) отваря такава под надписа си, а [PopupMenu](popup-menu.md)
отваря такава където и да е; `MenuBox` е това, което те рисуват, и няма собствени клавиши.

![Кутия на меню със заглавие „Edit“, вторият запис е избран, а един е сив](../../en/widgets/shots/menu-box.svg)

Приложението рядко създава кутия само: то пише [SubMenu](menu-bar.md#submenu-menuitem-и-menuline) и оставя лента
или изскачащо меню да я отвори. Създайте такава директно, за да нарисувате меню, което не приема клавиатурата,
например за преглед.

## В маркирането

Това, което кутията показва, са записите на `SubMenu`; самата кутия се създава от този, който я отваря:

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

## В Python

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

`MenuBox.measure(menu)` е `(width, height)`, който заема кутия за *menu*: най-широкият запис плюс шест, клавишът му
и два интервала, никога под десет; по ред на запис и два за рамката. Кутия, отворена по-ниска от това, се превърта,
с `▲` и `▼` в рамката там, където има скрити записи.

## Свойства

| Име | По подразбиране | Какво е |
|---|---|---|
| `menu` | `None` | Показаното `SubMenu`; първият аргумент на конструктора. |
| `current` | `-1` | Избраният запис, индекс в `entries()`; -1 за никой. |
| `title` | `""` | Надпис, центриран в горната рамка; кутията се разширява, за да го побере. |
| `footer` | `""` | Надпис, центриран в долната рамка. |
| `behind` | `None` | Уиджетът, от чиято гледна точка се решава кои записи са активни. |
| `shadow` | `True` | Хвърля сянката на Turbo Vision. |

Записът е сив, когато е `disabled` или нищо не може да изпълни командата му от `behind`; включен превключвател е
отметнат с `√`. Частите ѝ за стиловия лист: `MenuBox::item` и `MenuBox::hotkey`, всяка с `:selected` и `:disabled`.

## Клавиши

Няма: лентата или изскачащото меню, които са я отворили, местят `current` и избират. `step(delta)`, `move(delta)` и
`page(delta)` са начините, по които я местят, като прескачат разделителите.

## Вижте също

- [`MenuBox` в справочника на библиотеката](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
