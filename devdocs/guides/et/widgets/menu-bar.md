<!-- source: ca34f140d756 -->
# MenuBar

Menüüde rida ekraani ülaservas: Turbo Visioni `TMenuBar`. F10 või Alt+täht avab menüü. Selle menüüd on
[SubMenu'd](#submenu-menuitem-ja-menuline); igaüks hoiab käske, eraldajaid ja edasisi alammenüüsid.

![Menüüriba, mille menüü File on avatud](../../en/widgets/shots/menu-bar.svg)

## Märgistuses

Menüüd kirjutatakse puuna. Reasisene kuju hoiab iga kirje ühel real:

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

Andke igale alammenüüle `id`: selle järgi leiab Python selle üles (`main_menu.window`).
Menüü File käsud ei nimeta veel ühtegi käsku, seepärast on need hallid: andke igaühele `command=` sellisest käsust,
mida teie rakendus käsitleb, nagu allpool olev Pythoni näide teeb.

## Pythonis

`MenuBar`'il ja `SubMenu`'l on samad meetodid menüüde ehitamiseks ja muutmiseks. Ankur (`before=`, `after=`) on
kirje, selle ingliskeelne pealdis ilma tildedeta või käsk.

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

Menüükäsk on lubatud seni, kuni miski rakenduses suudab selle käsu käivitada: plokk `commands:` või käsitleja
`on_<command>` fookuses oleval vidinal või mõnel selle vanemal.

Kirjeid saab muuta rakenduse töötamise ajal:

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

## SubMenu, MenuItem ja MenuLine

| Vidin | Mis see on | Selle read |
|---|---|---|
| `SubMenu` | Menüükast menüüribal või teise menüü sees | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, kui aken lisab selle menüüribale |
| `MenuItem` | Üks kirje, mis küsib käsku | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Eraldaja | puuduvad |

- Menüükäsk, mille käsku miski parajasti käivitada ei saa, on hall; menüükäsk ilma omaduseta `command` on menüüribal
  alati hall (sellele vastab hoopis [PopupMenu](popup-menu.md)).
- `key` on näha ainult seni, kuni ükski klahvitabel käsku ei seo; seotud klahv loetakse klahviseosest.
- ✓ menüükäsu kõrval on käsu `checks()`; `ticked: True` märgib selle igal juhul.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| F10 | Avab esimese menüü |
| Alt+täht | Avab menüü, mille pealdis selle tähe märgib |
| Left, Right | Naabermenüü |
| Up, Down, Home, End | Liigub avatud menüüs |
| Enter, täht | Käivitab esiletõstetud või märgitud käsu |
| Esc | Sulgeb menüü |

## Vaata ka

- [`MenuBar` teegi teatmikus](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
