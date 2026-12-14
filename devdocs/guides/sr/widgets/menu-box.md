<!-- source: ca7062c22550 -->
# MenuBox

Један отворен мени: уоквирена колона ставки од којих је једна изабрана, исцртана онако како је исцртава
`TMenuBox.Draw` из Turbo Vision-а. [MenuBar](menu-bar.md) спушта један испод свог натписа, а
[PopupMenu](popup-menu.md) отвара један било где; `MenuBox` је оно што они исцртавају и нема сопствених тастера.

![Оквир менија насловљен „Edit“, друга ставка изабрана, а једна засивљена](../../en/widgets/shots/menu-box.svg)

Апликација ретко сама прави оквир: она пише [SubMenu](menu-bar.md#submenu-menuitem-и-menuline) и препушта траци
или искачућем менију да га отвори. Направите га непосредно да бисте исцртали мени који не прима тастатуру, на
пример преглед.

## У означавању

Оно што оквир приказује су ставке неког `SubMenu`; сам оквир прави онај ко га отвара:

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

## У Python-у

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

`MenuBox.measure(menu)` је `(width, height)` које заузима оквир за *menu*: најшира ставка плус шест, њен тастер и два
размака, никада испод десет; по један ред за сваку ставку и два за оквир. Оквир отворен нижи од тога се помера, са
`▲` и `▼` на оквиру тамо где су ставке скривене.

## Својства

| Име | Подразумевано | Шта је |
|---|---|---|
| `menu` | `None` | Приказани `SubMenu`; први аргумент конструктора. |
| `current` | `-1` | Изабрана ставка, индекс у `entries()`; -1 ако ниједна. |
| `title` | `""` | Натпис центриран у горњој ивици оквира; оквир се шири да би га сместио. |
| `footer` | `""` | Натпис центриран у доњој ивици оквира. |
| `behind` | `None` | Виџет са чијег гледишта се одлучује које су ставке омогућене. |
| `shadow` | `True` | Баца сенку као у Turbo Vision-у. |

Ставка је засивљена када је `disabled` или када ништа не може да изврши њену наредбу са гледишта `behind`;
укључени прекидач је означен са `√`. Његови делови за табелу стилова: `MenuBox::item` и `MenuBox::hotkey`, сваки са
`:selected` и `:disabled`.

## Тастери

Нема их: трака или искачући мени који га је отворио помера `current` и бира. `step(delta)`, `move(delta)` и
`page(delta)` су начини на које га померају, прескачући разделнике.

## Видети такође

- [`MenuBox` у референтном приручнику библиотеке](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Прозори и менији](../10-windows-and-menus.md)
