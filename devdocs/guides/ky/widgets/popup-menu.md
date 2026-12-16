<!-- source: 2dc25dfcc489 -->
# PopupMenu

Өз алдынча, каалаган жерде ачылып, тандалган пункт менен жооп берген меню кутучасы: Turbo Vision'дун `TMenuPopup`, DOS
Navigator панелдин үстүндө диск тамгаларын сунуштоо үчүн иштеткен нерсе. Ал диалог сыяктуу иштейт: `execute()`
тандалган `MenuItem` кайтарат, же Esc үчүн None.

![«Go to» деп аталган калкып чыгуучу меню, анын Recent субменюсу жанында ачык](../../en/widgets/shots/popup-menu.svg)

Анын пункттарына буйрук керек эмес: калкып чыгуучу меню пункттун өзү менен жооп берет, ал эми чакыруучу аны боюнча иш
кылат. Буйрукту атаган пункт аны эч нерсе аткара албаган учурда боз болот.

## Белгилөөдө

Пункттар — каалаган меню сыяктуу жарыяланган `SubMenu`; калкып чыгуучу меню Python'дон түзүлүп, иштетилет:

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

## Python'до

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

Аны иштеткич баштаган тапшырмадан иштетиңиз, эч качан иштеткичтин ичинде күтпөңүз, жана жоопту окуңуз:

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

## Касиеттер

Баары конструктордуку: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | Демейки | Эмне |
|---|---|---|
| `menu` | бош `SubMenu` | Пункттар. |
| `x`, `y` | `0`, `0` | Кутучанын экрандагы жогорку сол бурчу; батпай калса, кайра экранга жылдырылат. |
| `current` | `-1` | Ачылганда тандалган пункт; -1 болсо, тандала ала турган биринчиси. |
| `title`, `footer` | `""` | Кутучанын жогорку жана төмөнкү рамкасындагы аталыштар. |
| `behind` | `None` | Пункттун буйругу иштетилгенин анын көз карашы чечкен виджет. |
| `keys` | `()` | Кутучаны тандалган пунктта жапкан баскычтар; `pressed` кайсынысы, `selected` кайсы жерде экенин айтат. |
| `buttons` | `("left",)` | Тандаган чычкан баскычтары; контексттик меню `"right"` кошот. |
| `submenu` | `None` | `(index, current)`: биринчи кутучанын дароо ачыла турган субменюсу жана анда тандала турган пункт. |
| `hints` | `()` | Ал ачык турганда баскыч тилкеси эмне көрсөтөт, `(label, caption)` жуптары катары. |
| `help_topic` | `""` | Тандалган пункт эч бир теманы атабаганда F1 эмнени көрсөтөт. |

Ал жабылгандан кийин `selected` — тандалып турган пункттун индекси, `pressed` — аны жапкан `keys` баскычы, же None.
Экрандан бийик кутуча экранга чейин кесилет жана жылдырылат.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Up, Down, Home, End | Жылуу, бөлгүчтөрдү өткөрүп, четтен айланып |
| PgUp, PgDn | Кутуча жылдырылганда, анын бийиктигиндей |
| Enter, белгиленген тамга | Тандоо; субменю өз пунктунун жанында ачылат |
| Right, Left | Тандалган субменюну ачуу; үстүңкү кутучаны жабуу |
| Esc | Үстүңкү кутучаны жабуу; акыркысы None менен жооп берет |
| F1 | Жардам: тандалган пункттун `help_topic` |

Чыкылдатуу баскыч коё берилген пунктту тандайт; бардык кутучалардын сыртында басуу калкып чыгуучу менюну жабат.

## Ошондой эле караңыз

- [`PopupMenu` китепкананын маалымдамасында](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
