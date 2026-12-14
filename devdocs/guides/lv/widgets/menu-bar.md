<!-- source: ca34f140d756 -->
# MenuBar

Izvēlņu rinda ekrāna augšā: Turbo Vision `TMenuBar`. F10 vai Alt+burts nolaiž izvēlni. Tās izvēlnes ir
[SubMenu](#submenu-menuitem-un-menuline); katrā ir vienumi, atdalītāji un tālākas apakšizvēlnes.

![Izvēlņu josla ar nolaistu izvēlni File](../../en/widgets/shots/menu-bar.svg)

## Iezīmēšanā

Izvēlnes raksta kā koku. Vienrindas forma katru ierakstu patur vienā rindā:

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

Piešķiriet katrai apakšizvēlnei `id`: pēc tā Python to atrod (`main_menu.window`). Izvēlnes Fails vienumi vēl
nenosauc komandu, tāpēc tie ir pelēki: piešķiriet katram `command=` ar komandu, ko jūsu lietotne apstrādā, kā to dara
zemāk esošais Python piemērs.

## Python kodā

`MenuBar` un `SubMenu` ir kopīgas metodes izvēlņu veidošanai un mainīšanai. Enkurs (`before=`, `after=`) ir ieraksts,
tā angliskais uzraksts bez tildēm vai komanda.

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

Vienums ir iespējots, kamēr kaut kas lietotnē var izpildīt tā komandu: bloks `commands:` vai apstrādātājs
`on_<command>` fokusētajā logrīkā vai kādā no tā vecākiem.

Ierakstus var mainīt, kamēr lietotne darbojas:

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

## SubMenu, MenuItem un MenuLine

| Logrīks | Kas tas ir | Tā rindas |
|---|---|---|
| `SubMenu` | Izvēlnes lodziņš joslā vai citā izvēlnē | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, kad logs to pievieno joslai |
| `MenuItem` | Viens ieraksts, kas prasa komandu | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Atdalītājs | nav |

- Vienums, kura komandu pašlaik nekas nevar izpildīt, ir pelēks; vienums bez `command` izvēlņu joslā vienmēr ir
  pelēks (uz to tā vietā atbild [PopupMenu](popup-menu.md)).
- `key` tiek rādīts tikai tikmēr, kamēr neviena taustiņu tabula komandu nepiesaista; piesaistītu taustiņu nolasa no
  piesaistes.
- ✓ blakus vienumam ir komandas `checks()`; `ticked: True` to atzīmē jebkurā gadījumā.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| F10 | Nolaiž pirmo izvēlni |
| Alt+burts | Nolaiž izvēlni, kuras uzrakstā šis burts ir izcelts |
| Left, Right | Blakus esošā izvēlne |
| Up, Down, Home, End | Pārvietojas atvērtajā izvēlnē |
| Enter, burts | Izpilda iezīmēto vai ar burtu atzīmēto vienumu |
| Esc | Aizver izvēlni |

## Skatīt arī

- [`MenuBar` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
