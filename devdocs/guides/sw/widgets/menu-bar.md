<!-- source: ca34f140d756 -->
# MenuBar

Safu ya menyu kando ya juu ya skrini: `TMenuBar` ya Turbo Vision. F10 au Alt+herufi hushusha menyu. Menyu zake ni [SubMenu](#submenu-menuitem-na-menuline); kila moja hushikilia vipengee, vitenganishi na menyu ndogo zaidi.

![Upau wa menyu ukiwa na menyu yake ya File imeshushwa](../../en/widgets/shots/menu-bar.svg)

## Katika markup

Menyu huandikwa kama mti. Umbo la mstari mmoja huweka kila kipengee kwenye mstari mmoja:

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

Ipe kila menyu ndogo `id`: ndivyo Python inavyoipata (`main_menu.window`). Vipengee vya File bado havitaji amri, kwa hiyo huonekana kijivu: mpe kila kimoja `command=` ya amri ambayo programu yako hushughulikia, kama mfano wa Python ulio hapa chini unavyofanya.

## Katika Python

`MenuBar` na `SubMenu` hushiriki mbinu zilezile za kujenga na kubadilisha menyu. Nanga (`before=`, `after=`) ni kipengee, maelezo yake ya Kiingereza bila tilde, au amri.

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

Kipengee huwashwa wakati kitu fulani katika programu kinaweza kuendesha amri yake: kizuizi cha `commands:`, au kishughulikiaji cha `on_<command>` kwenye wijeti inayolengwa au mmoja wa wazazi wake.

Vipengee vinaweza kubadilishwa wakati programu inaendeshwa:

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

## SubMenu, MenuItem na MenuLine

| Wijeti | Ni nini | Mistari yake |
|---|---|---|
| `SubMenu` | Kisanduku cha menyu, kwenye upau au ndani ya menyu nyingine | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` dirisha linapoiongeza kwenye upau |
| `MenuItem` | Kipengee kimoja kinachoomba amri | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Kitenganishi | hakuna |

- Kipengee ambacho amri yake hakuna kitu kinachoweza kuiendesha sasa hivi huwa kijivu; kipengee kisicho na `command` huwa kijivu daima katika upau wa menyu ([PopupMenu](popup-menu.md) hukijibu badala yake).
- `key` huonyeshwa tu wakati hakuna jedwali la vitufe linalofunga amri; kitufe kilichofungwa husomwa kutoka kwa ufungaji.
- ✓ kando ya kipengee ni `checks()` ya amri; `ticked: True` hukitia alama hata hivyo.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| F10 | Hushusha menyu ya kwanza |
| Alt+herufi | Hushusha menyu ambayo maelezo yake yanaweka alama kwenye herufi hiyo |
| Left, Right | Menyu jirani |
| Up, Down, Home, End | Husogea katika menyu iliyo wazi |
| Enter, herufi | Huendesha kipengee kilichoangaziwa, au kilichowekwa alama |
| Esc | Hufunga menyu |

## Tazama pia

- [`MenuBar` katika marejeo ya maktaba](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
