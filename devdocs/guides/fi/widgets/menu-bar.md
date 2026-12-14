<!-- source: ca34f140d756 -->
# MenuBar

Valikkojen rivi näytön yläreunassa: Turbo Visionin `TMenuBar`. F10 tai Alt+kirjain avaa valikon alas. Sen valikot ovat
[SubMenu-olioita](#submenu-menuitem-ja-menuline); kukin sisältää kohtia, erottimia ja lisää alivalikoita.

![Valikkorivi, jonka File-valikko on avattu alas](../../en/widgets/shots/menu-bar.svg)

## Merkintäkielellä

Valikot kirjoitetaan puuna. Rivinsisäinen muoto pitää kunkin kohdan yhdellä rivillä:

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

Anna jokaiselle alivalikolle `id`: sillä Python löytää sen (`main_menu.window`). File-valikon kohdat eivät vielä nimeä
komentoa, joten ne näkyvät harmaina: anna kullekin sellaisen komennon `command=`, jonka sovelluksesi käsittelee, kuten
alla oleva Python-esimerkki tekee.

## Pythonilla

`MenuBar` ja `SubMenu` jakavat samat metodit valikkojen rakentamiseen ja muuttamiseen. Ankkuri (`before=`, `after=`)
on kohta, sen englanninkielinen teksti ilman tildejä tai komento.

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

Kohta on käytössä niin kauan kuin jokin sovelluksessa voi suorittaa sen komennon: `commands:`-lohko tai
`on_<command>`-käsittelijä kohdistetussa widgetissä tai jossakin sen vanhemmista.

Kohtia voi muuttaa sovelluksen ollessa käynnissä:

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

| Widget | Mikä se on | Sen rivit |
|---|---|---|
| `SubMenu` | Valikkoruutu valikkorivillä tai toisen valikon sisällä | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, kun ikkuna lisää sen valikkoriville |
| `MenuItem` | Yksi komentoa pyytävä kohta | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Erotin | ei mitään |

- Kohta, jonka komentoa mikään ei juuri nyt voi suorittaa, on harmaa; kohta ilman `command`-arvoa on valikkorivillä
  aina harmaa (sen sijaan [PopupMenu](popup-menu.md) vastaa sillä).
- `key` näytetään vain, kun mikään näppäintaulukko ei sido komentoa; sidottu näppäin luetaan sidoksesta.
- ✓ kohdan vieressä on komennon `checks()`; `ticked: True` merkitsee sen joka tapauksessa.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| F10 | Avaa ensimmäisen valikon alas |
| Alt+kirjain | Avaa alas valikon, jonka teksti merkitsee tämän kirjaimen |
| Left, Right | Viereinen valikko |
| Up, Down, Home, End | Liikkuu avoimessa valikossa |
| Enter, kirjain | Suorittaa korostetun tai merkityn kohdan |
| Esc | Sulkee valikon |

## Katso myös

- [`MenuBar` kirjastoviitteessä](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
