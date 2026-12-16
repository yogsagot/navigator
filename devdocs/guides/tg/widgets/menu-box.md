<!-- source: ca7062c22550 -->
# MenuBox

Як менюи кушода: сутуни чаҳорчӯбадори бандҳо, ки яке аз онҳо интихоб шудааст, ҳамон тавр кашида мешавад, ки `TMenuBox.Draw`-и Turbo Vision мекашад. [MenuBar](menu-bar.md) онро зери навиштаҷоти худ мекушояд ва [PopupMenu](popup-menu.md) дар ҳар ҷое; `MenuBox` он чизест, ки онҳо мекашанд, ва худаш ягон тугма намегирад.

![Қуттии меню бо унвони "Edit", банди дуюм интихобшуда ва яке хокистарӣ](../../en/widgets/shots/menu-box.svg)

Барнома кам худаш қуттӣ месозад: он [SubMenu](menu-bar.md#submenu-menuitem-ва-menuline)-ро менависад ва мегузорад, ки навор ё менюи пайдошаванда онро кушояд. Барои кашидани менюе, ки клавиатураро намегирад, масалан пешнамоиш, онро бевосита созед.

## Дар нишонагузорӣ

Он чи қуттӣ нишон медиҳад, бандҳои `SubMenu` мебошанд; худи қуттиро касе месозад, ки онро мекушояд:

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

## Дар Python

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

`MenuBox.measure(menu)` ин `(width, height)`-е мебошад, ки қуттӣ барои *menu* мегирад: банди паҳнтарин ҷамъи шаш, тугмаи он ва ду фосила, ҳеҷ гоҳ камтар аз даҳ; барои ҳар банд як сатр ва ду сатр барои чаҳорчӯба. Қуттие, ки аз ин кӯтоҳтар кушода шудааст, варақ мезанад ва дар чаҳорчӯбааш дар ҷое, ки бандҳо пинҳонанд, `▲` ва `▼` дорад.

## Хосиятҳо

| Ном | Пешфарз | Чист |
|---|---|---|
| `menu` | `None` | `SubMenu`-и нишондодашуда; аргументи якуми конструктор. |
| `current` | `-1` | Банди интихобшуда, индекс дар `entries()`; -1 барои ҳеҷ кадом. |
| `title` | `""` | Навиштаҷот дар маркази чаҳорчӯбаи боло; қуттӣ барои ҷой додани он паҳн мешавад. |
| `footer` | `""` | Навиштаҷот дар маркази чаҳорчӯбаи поён. |
| `behind` | `None` | Виҷете, ки нуқтаи назари он муайян мекунад, кадом бандҳо фаъоланд. |
| `shadow` | `True` | Сояи Turbo Vision-ро меандозад. |

Банд вақте хокистарӣ аст, ки `disabled` бошад ё аз `behind` ҳеҷ чиз фармони онро иҷро карда натавонад; гузаргоҳе, ки фаъол аст, бо `√` қайд мешавад. Қисмҳои он барои ҷадвали услубҳо: `MenuBox::item` ва `MenuBox::hotkey`, ҳар кадом бо `:selected` ва `:disabled`.

## Тугмаҳо

Ҳеҷ кадом: навор ё менюи пайдошавандае, ки онро кушодааст, `current`-ро ҳаракат медиҳад ва интихоб мекунад. `step(delta)`, `move(delta)` ва `page(delta)` роҳҳое мебошанд, ки онҳо онро ҳаракат медиҳанд ва аз ҷудокунандаҳо мегузаранд.

## Инчунин нигаред

- [`MenuBox` дар маълумотномаи китобхона](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
