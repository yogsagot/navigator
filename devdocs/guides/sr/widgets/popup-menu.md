<!-- source: 2dc25dfcc489 -->
# PopupMenu

Оквир менија отворен самостално, било где, који одговара изабраном ставком: `TMenuPopup` из Turbo Vision-а, оно
што је DOS Navigator покретао да понуди слова уређаја преко панела. Ради као дијалог: `execute()` враћа изабрани
`MenuItem` или None за Esc.

![Искачући мени насловљен „Go to“ са отвореним подменијем Recent поред њега](../../en/widgets/shots/popup-menu.svg)

Његовим ставкама није потребна наредба: искачући мени одговара ставком, а позивалац поступа по њој. Ставка која
ипак наводи наредбу је засивљена док ништа не може да је изврши.

## У означавању

Ставке су `SubMenu`, декларисан као сваки мени; искачући мени се прави и покреће из Python-а:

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

## У Python-у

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

Покрените га из задатка који руковалац покрене, никада са await унутар руковаоца, и прочитајте одговор:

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

## Својства

Сва припадају конструктору: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | Подразумевано | Шта је |
|---|---|---|
| `menu` | празан `SubMenu` | Ставке. |
| `x`, `y` | `0`, `0` | Горњи леви угао оквира на екрану; враћа се на екран ако не би стао. |
| `current` | `-1` | Ставка изабрана при отварању; -1 за прву која то може бити. |
| `title`, `footer` | `""` | Натписи у горњој и доњој ивици оквира. |
| `behind` | `None` | Виџет са чијег гледишта се одлучује да ли је наредба ставке омогућена. |
| `keys` | `()` | Тастери који затварају оквир на изабраној ставци; `pressed` каже који, `selected` где. |
| `buttons` | `("left",)` | Тастери миша који бирају; контекстни мени додаје `"right"`. |
| `submenu` | `None` | `(index, current)`: подмени првог оквира који се одмах отвара и његова ставка која се бира. |
| `hints` | `()` | Шта трака тастера приказује док је мени отворен, као парови `(label, caption)`. |
| `help_topic` | `""` | Шта F1 приказује када изабрана ставка не наводи тему. |

Пошто се затвори, `selected` је индекс ставке која је била изабрана, а `pressed` тастер из `keys` који га је
затворио, или None. Оквир виши од екрана се скраћује на њега и помера се.

## Тастери

| Тастер | Шта ради |
|---|---|
| Up, Down, Home, End | Кретање, уз прескакање разделника и прелазак у круг |
| PgUp, PgDn | За висину оквира, када се помера |
| Enter, означено слово | Бира; подмени се отвара поред своје ставке |
| Right, Left | Отвара изабрани подмени; затвара горњи оквир |
| Esc | Затвара горњи оквир; последњи одговара са None |
| F1 | Помоћ: `help_topic` изабране ставке |

Клик бира оно над чим је тастер отпуштен; притисак изван свих оквира затвара искачући мени.

## Видети такође

- [`PopupMenu` у референтном приручнику библиотеке](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Прозори и менији](../10-windows-and-menus.md)
