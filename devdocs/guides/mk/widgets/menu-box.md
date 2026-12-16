<!-- source: ca7062c22550 -->
# MenuBox

Едно отворено мени: врамена колона записи од кои еден е избран, исцртана како што ја исцртува `TMenuBox.Draw` на
Turbo Vision. [MenuBar](menu-bar.md) спушта една под својот натпис, а [PopupMenu](popup-menu.md) отвора една каде
било; `MenuBox` е она што тие го исцртуваат и не прима свои тастери.

![Кутија на менито насловена „Edit“, со избран втор запис и еден сив](../../en/widgets/shots/menu-box.svg)

Апликацијата ретко сама прави кутија: го пишува [SubMenu](menu-bar.md#submenu-menuitem-и-menuline) и остава
лента или скокачко мени да го отвори. Направете ја директно за да исцртате мени што не ја зема тастатурата, на
пример преглед.

## Во јазикот за означување

Она што кутијата го прикажува се записите на `SubMenu`; самата кутија ја прави оној што ја отвора:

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

## Во Python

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

`MenuBox.measure(menu)` е `(width, height)` што го зафаќа кутијата за *menu*: најширокиот запис плус шест, неговиот
тастер и два празни знака, никогаш под десет; по еден ред за запис и два за рамката. Кутија отворена пониска од
тоа лизга, со `▲` и `▼` на рамката каде што записите се скриени.

## Својства

| Име | Основно | Што е |
|---|---|---|
| `menu` | `None` | Прикажаното `SubMenu`; првиот аргумент на конструкторот. |
| `current` | `-1` | Избраниот запис, индекс во `entries()`; -1 за ниеден. |
| `title` | `""` | Натпис центриран во горната рамка; кутијата се проширува за да го собере. |
| `footer` | `""` | Натпис центриран во долната рамка. |
| `behind` | `None` | Виџетот од чијашто гледна точка се одлучува кои записи се овозможени. |
| `shadow` | `True` | Фрла сенка на Turbo Vision. |

Записот е сив кога е `disabled` или кога ништо не може да ја изврши неговата команда од `behind`; вклучен
префрлувач е штиклиран со `√`. Неговите делови за лист со стилови: `MenuBox::item` и `MenuBox::hotkey`, секој со
`:selected` и `:disabled`.

## Тастери

Нема: лентата или скокачкото мени што ја отворило го поместува `current` и избира. `step(delta)`, `move(delta)` и
`page(delta)` се начинот на кој тие го поместуваат, прескокнувајќи ги разделниците.

## Видете исто така

- [`MenuBox` во референцата за библиотеката](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Прозорци и менија](../10-windows-and-menus.md)
