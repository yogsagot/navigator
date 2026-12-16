<!-- source: 2dc25dfcc489 -->
# PopupMenu

Қуттии менюе, ки мустақилона, дар ҳар ҷое кушода мешавад ва бо банди интихобшуда ҷавоб медиҳад: `TMenuPopup`-и Turbo Vision, ки DOS Navigator онро барои пешниҳод кардани ҳарфҳои дискҳо бар панел иҷро мекард. Он мисли равзанаи гуфтугӯ иҷро мешавад: `execute()` `MenuItem`-и интихобшударо бармегардонад ё барои Esc None.

![Менюи пайдошаванда бо унвони "Go to" ва зерменюи Recent-и он, ки дар паҳлӯяш кушода шудааст](../../en/widgets/shots/popup-menu.svg)

Бандҳои он ба фармон ниёз надоранд: менюи пайдошаванда бо банд ҷавоб медиҳад ва даъваткунанда мувофиқи он амал мекунад. Банде, ки фармонеро ном мебарад, то он даме хокистарӣ аст, ки ҳеҷ чиз онро иҷро карда натавонад.

## Дар нишонагузорӣ

Бандҳо `SubMenu` мебошанд, ки мисли ҳар меню эълон мешавад; менюи пайдошаванда аз Python сохта ва иҷро карда мешавад:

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

## Дар Python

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

Онро аз вазифае иҷро кунед, ки коркардкунанда оғоз мекунад, ҳеҷ гоҳ дар дохили коркардкунанда интизор накунед (await), ва ҷавобро хонед:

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

## Хосиятҳо

Ҳамаашон аз они конструктор мебошанд: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | Пешфарз | Чист |
|---|---|---|
| `menu` | `SubMenu`-и холӣ | Бандҳо. |
| `x`, `y` | `0`, `0` | Кунҷи чапи болои қуттӣ дар экран; агар ҷой нагирад, ба экран баргардонида мешавад. |
| `current` | `-1` | Банде, ки ҳангоми кушодан интихоб шудааст; -1 барои аввалине, ки метавонад бошад. |
| `title`, `footer` | `""` | Навиштаҷот дар чаҳорчӯбаи боло ва поёни қуттӣ. |
| `behind` | `None` | Виҷете, ки нуқтаи назари он муайян мекунад, ки оё фармони банд фаъол аст. |
| `keys` | `()` | Тугмаҳое, ки қуттиро дар банди интихобшуда мепӯшанд; `pressed` мегӯяд, ки кадомаш, `selected` дар куҷо. |
| `buttons` | `("left",)` | Тугмаҳои муш, ки интихоб мекунанд; менюи контекстӣ `"right"`-ро илова мекунад. |
| `submenu` | `None` | `(index, current)`: зерменюи қуттии якум, ки дарҳол кушода мешавад, ва банди он, ки интихоб мешавад. |
| `hints` | `()` | Он чи лавҳаи тугмаҳо то кушода будани он мегӯяд, ҳамчун ҷуфтҳои `(label, caption)`. |
| `help_topic` | `""` | Он чи F1 нишон медиҳад, вақте ки банди интихобшуда ягон мавзӯъро ном намебарад. |

Пас аз пӯшиданаш `selected` индекси банди интихобшуда ва `pressed` тугмаи `keys` аст, ки онро пӯшидааст, ё None. Қуттие, ки аз экран баландтар аст, ба андозаи он бурида мешавад ва варақ мезанад.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Up, Down, Home, End | Ҳаракат мекунад, аз ҷудокунандаҳо мегузарад ва давр мезанад |
| PgUp, PgDn | Ба баландии қуттӣ, вақте ки он варақ мезанад |
| Enter, ҳарфи қайдшуда | Интихоб; зерменю дар паҳлӯи банди худ кушода мешавад |
| Right, Left | Зерменюи интихобшударо мекушояд; қуттии болоиро мепӯшад |
| Esc | Қуттии болоиро мепӯшад; охирин None ҷавоб медиҳад |
| F1 | Ёрӣ: `help_topic`-и банди интихобшуда |

Зер кардан он чизеро интихоб мекунад, ки тугма бар он раҳо мешавад; пахш кардан берун аз ҳамаи қуттиҳо менюи пайдошавандаро мепӯшад.

## Инчунин нигаред

- [`PopupMenu` дар маълумотномаи китобхона](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
