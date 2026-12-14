<!-- source: ca34f140d756 -->
# MenuBar

Redak izbornika uz vrh zaslona: `TMenuBar` iz Turbo Visiona. F10 ili Alt+slovo otvara izbornik. Njegovi izbornici
su [SubMenu](#submenu-menuitem-i-menuline); svaki sadrži stavke, razdjelnike i daljnje podizbornike.

![Traka izbornika s otvorenim izbornikom File](../../en/widgets/shots/menu-bar.svg)

## U označavanju

Izbornici se pišu kao stablo. Umetnuti oblik drži svaku stavku u jednom retku:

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

Svakom podizborniku dajte `id`: po njemu ga Python pronalazi (`main_menu.window`).
Stavke izbornika File još ne navode naredbu, pa se prikazuju zasivljeno: svakoj dajte `command=` naredbe koju vaša
aplikacija obrađuje, kao što to čini primjer u Pythonu u nastavku.

## U Pythonu

`MenuBar` i `SubMenu` dijele iste metode za izgradnju i mijenjanje izbornika. Sidro (`before=`, `after=`) je stavka,
njezin engleski natpis bez tilda ili naredba.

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

Stavka je omogućena dok nešto u aplikaciji može izvršiti njezinu naredbu: blok `commands:` ili rukovatelj
`on_<command>` na widgetu u fokusu ili nekom od njegovih roditelja.

Stavke se mogu mijenjati dok aplikacija radi:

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

## SubMenu, MenuItem i MenuLine

| Widget | Što je | Njegovi retci |
|---|---|---|
| `SubMenu` | Okvir izbornika, na traci ili unutar drugog izbornika | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` kad ga prozor dodaje na traku |
| `MenuItem` | Jedna stavka koja traži naredbu | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Razdjelnik | nema ih |

- Stavka čiju naredbu trenutačno ništa ne može izvršiti zasivljena je; stavka bez `command` u traci izbornika uvijek
  je zasivljena ([PopupMenu](popup-menu.md) umjesto toga odgovara njome).
- `key` se prikazuje samo dok nijedna tablica tipki ne veže naredbu; vezana tipka očitava se iz vezanja.
- Kvačica ✓ uz stavku je `checks()` naredbe; `ticked: True` označava je kvačicom bez obzira na to.

## Tipke

| Tipka | Što radi |
|---|---|
| F10 | Otvara prvi izbornik |
| Alt+slovo | Otvara izbornik čiji natpis označava to slovo |
| Left, Right | Susjedni izbornik |
| Up, Down, Home, End | Pomicanje u otvorenom izborniku |
| Enter, slovo | Izvršava istaknutu ili označenu stavku |
| Esc | Zatvara izbornik |

## Vidi također

- [`MenuBar` u referentnom priručniku knjižnice](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
