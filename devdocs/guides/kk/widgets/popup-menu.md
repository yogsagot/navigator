<!-- source: 2dc25dfcc489 -->
# PopupMenu

Кез келген жерде өздігінен ашылатын және таңдалған жазбамен жауап беретін мәзір терезесі: Turbo Vision-ның
`TMenuPopup`, DOS Navigator панельдің үстінде диск әріптерін ұсыну үшін іске қосқан нәрсе. Ол диалог терезесі
сияқты жұмыс істейді: `execute()` таңдалған `MenuItem` элементін, ал Esc үшін None қайтарады.

![Жанында Recent ішкі мәзірі ашылған «Go to» тақырыбы бар қалқымалы мәзір](../../en/widgets/shots/popup-menu.svg)

Оның жазбаларына пәрмен қажет емес: қалқымалы мәзір элементпен жауап береді, ал шақырушы соған қарай әрекет етеді.
Пәрменді атайтын элемент оны ешнәрсе орындай алмайтын кезде сұр болады.

## Белгілеуде

Жазбалар -- кез келген мәзір сияқты жарияланатын `SubMenu`; қалқымалы мәзір Python-нан жасалып, іске қосылады:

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

## Python-да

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

Оны өңдеуіш бастайтын тапсырмадан іске қосыңыз, ешқашан өңдеуіштің ішінде күтпеңіз (await), және жауабын оқыңыз:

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

## Қасиеттер

Барлығы конструкторға тиесілі: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | Әдепкі | Бұл не |
|---|---|---|
| `menu` | бос `SubMenu` | Жазбалар. |
| `x`, `y` | `0`, `0` | Терезенің экрандағы жоғарғы сол жақ бұрышы; сыймаса, экранға қайта жылжытылады. |
| `current` | `-1` | Ашылғанда таңдалатын жазба; -1 болса, таңдауға болатын біріншісі. |
| `title`, `footer` | `""` | Терезенің үстіңгі және астыңғы жақтауындағы жазулар. |
| `behind` | `None` | Жазбаның пәрмені қосулы ма екенін өз көзқарасымен шешетін виджет. |
| `keys` | `()` | Терезені таңдалған жазбада жабатын пернелер; қайсысы екенін `pressed`, қай жерде екенін `selected` айтады. |
| `buttons` | `("left",)` | Таңдайтын тінтуір батырмалары; контекстік мәзір `"right"` қосады. |
| `submenu` | `None` | `(index, current)`: бірінші терезенің бірден ашылатын ішкі мәзірі және онда таңдалатын жазба. |
| `hints` | `()` | Ол ашық тұрғанда перне жолағы айтатыны, `(label, caption)` жұптары ретінде. |
| `help_topic` | `""` | Таңдалған жазба ешбір тақырыпты атамаған кезде F1 көрсететіні. |

Ол жабылғаннан кейін `selected` -- таңдалған болған жазбаның индексі, ал `pressed` -- оны жапқан `keys` пернесі
немесе None. Экраннан биік терезе экранға дейін қысқартылып, айналады.

## Пернелер

| Перне | Не істейді |
|---|---|
| Up, Down, Home, End | Бөлгіштерді өткізіп жіберіп және шеттен басына оралып жылжу |
| PgUp, PgDn | Терезе айналатын кезде оның биіктігіне |
| Enter, белгіленген әріп | Таңдау; ішкі мәзір өз жазбасының жанында ашылады |
| Right, Left | Таңдалған ішкі мәзірді ашу; үстіңгі терезені жабу |
| Esc | Үстіңгі терезені жабу; соңғысы None деп жауап береді |
| F1 | Анықтама: таңдалған жазбаның `help_topic` тақырыбы |

Шерту өзі босатылған жердегіні таңдайды; барлық терезелерден тыс басу қалқымалы мәзірді жабады.

## Сондай-ақ қараңыз

- [`PopupMenu` кітапхана анықтамалығында](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
