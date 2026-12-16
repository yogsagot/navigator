<!-- source: ca34f140d756 -->
# MenuBar

Մենյուների շարքը էկրանի վերևում. Turbo Vision-ի `TMenuBar`-ը։ F10-ը կամ Alt+տառը բացում է մենյուն (ներքև)։ Նրա մենյուները [SubMenu-ներ](#submenu-menuitem-և-menuline) են. յուրաքանչյուրը պահում է կետեր, բաժանիչներ և հետագա ենթամենյուներ։

![Մենյուի գոտի՝ իր File մենյուն բացված](../../en/widgets/shots/menu-bar.svg)

## Նշագրման մեջ

Մենյուները գրվում են որպես ծառ։ Ներտողային ձևը յուրաքանչյուր գրառում պահում է մեկ տողում.

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Յուրաքանչյուր ենթամենյուի տվեք `id`. դրանով է Python-ը գտնում այն (`main_menu.window`)։ File-ի կետերը դեռ հրաման չեն նշում, ուստի մոխրագույն են. յուրաքանչյուրին տվեք այն հրամանի `command=`-ը, որը ձեր հավելվածը մշակում է, ինչպես անում է ստորև բերված Python օրինակը։

## Python-ում

`MenuBar`-ը և `SubMenu`-ն ունեն նույն մեթոդները մենյուներ կառուցելու և փոխելու համար։ Խարիսխը (`before=`, `after=`) գրառում է, նրա անգլերեն մակագրությունն առանց ալիքանշանների (~), կամ հրաման։

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

Կետը միացված է, քանի դեռ հավելվածում ինչ-որ բան կարող է գործարկել նրա հրամանը. `commands:` բլոկ, կամ `on_<command>` մշակիչ ֆոկուսում գտնվող վիջեթի կամ նրա ծնողներից մեկի վրա։

Գրառումները կարելի է փոխել հավելվածի աշխատելու ընթացքում.

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem և MenuLine

| Վիջեթ | Ինչ է այն | Նրա տողերը |
|---|---|---|
| `SubMenu` | Մենյուի տուփ՝ գոտու վրա կամ մեկ այլ մենյուի ներսում | `text`, `id`, `tooltip`, `help_topic`. `after`/`before`, երբ պատուհանն այն ավելացնում է գոտուն |
| `MenuItem` | Մեկ գրառում, որը հրաման է խնդրում | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Բաժանիչ | ոչ մի |

- Կետը, որի հրամանը հիմա ոչինչ չի կարող գործարկել, մոխրագույն է. մենյուի գոտում առանց `command`-ի կետը միշտ մոխրագույն է (դրա փոխարեն [PopupMenu](popup-menu.md)-ն է պատասխանում դրանով)։
- `key`-ը ցույց է տրվում միայն այն ժամանակ, երբ ոչ մի ստեղների աղյուսակ չի կցում հրամանը. կցված ստեղնը կարդացվում է կցումից։
- Կետի կողքի ✓-ն հրամանի `checks()`-ն է. `ticked: True`-ն այն նշում է անկախ դրանից։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| F10 | Բացել առաջին մենյուն |
| Alt+տառ | Բացել այն մենյուն, որի մակագրությունը նշում է այդ տառը |
| Left, Right | Հարևան մենյուն |
| Up, Down, Home, End | Շարժվել բաց մենյուում |
| Enter, տառ | Գործարկել ընդգծված կամ նշված կետը |
| Esc | Փակել մենյուն |

## Տե՛ս նաև

- [`MenuBar` գրադարանի տեղեկատուում](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
