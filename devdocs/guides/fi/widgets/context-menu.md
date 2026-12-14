<!-- source: cb0792a55b81 -->
# ContextMenu

Widgetin oma valikko, joka avautuu siihen, mihin käyttäjä sitä osoittaa: napsautus hiiren oikealla painikkeella,
Menu-näppäin tai Shift+F10. Poikkeama: DOS Navigatorissa ja Turbo Visionissa sellaista ei ollut. Kaksi osaa:
`ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-ja-menuline), joka esitellään sen widgetin lapsena, jolle se
kuuluu, eikä se koskaan liity valikkoriviin; ja `ContextMenuHost`, mixin-luokka, joka avaa sen
[PopupMenu](popup-menu.md)-ruudussa ja suorittaa valitun komennon isännästä.

![Luettelo ikkunassa, sen pikavalikko auki rivin päällä](../../en/widgets/shots/context-menu.svg)

## Merkintäkielellä

[Window](window.md) ei tarvitse mixin-luokkaa: sen `local_menu` on valikko, jonka se avaa. Nimeä siinä
`ContextMenu`-lapsi tai `SubMenu`, jonka myös valikkorivi näyttää, jolloin ne ovat yksi ja sama luettelo:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

[InputLine](input-line.md)-rivillä on omat kohtansa Leikkaa, Kopioi, Liitä, Tyhjennä ja Valitse kaikki.

## Pythonilla

Mikä tahansa muu widget sekoittaa itseensä `ContextMenuHost`-luokan ja pitää `ContextMenu`-lasta:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

Valittu komento suoritetaan isännästä, ei siitä, millä näppäimistö sattui olemaan, joten isännän `on_*`-käsittelijät
ja `commands:` vastaavat siihen.

## Koukut

Isäntä voi korvata nämä; kullakin on oletus.

| Metodi | Oletus | Mikä se on |
|---|---|---|
| `context_menu()` | ensimmäinen näkyvä `ContextMenu`-lapsi | Nyt näytettävä valikko, tai None, jos ei mitään. Korvaa se rakentaaksesi valikon, joka riippuu osoittimen alla olevasta. |
| `prepare_context(x, y)` | ei mitään | Siirtää isännän oman kohdistimen napsautuskohtaan ennen ruudun avautumista. |
| `context_point()` | tekstikohdistimen alla, muuten `(1, 1)` | Mihin näppäimistö avaa ruudun. |
| `context_focus` | `True` | Antaako valikon avaaminen näppäimistön isännälle. |

Isäntä, joka antaa oikealle painikkeelle toisen merkityksen, palauttaa napsautukselle None metodista `context_menu()`.

Muu koodi lisää kohtia luokan jokaiseen isäntään kutsulla `contribute(HostClass, add)`, jossa `add(host, menu)`
lisää ne; ne poistetaan taas ruudun sulkeutuessa, ja `withdraw()` peruu lisäyksen.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Napsautus hiiren oikealla | Valmistelee osoittimen kohtaan ja avaa valikon siihen |
| Menu, Shift+F10 | `ShowContextMenu`-komento: avaa sen kohtaan `context_point()` |

Ruudussa näppäimet ovat [PopupMenu](popup-menu.md)-ruudun, ja myös oikea painike valitsee.

## Katso myös

- [`ContextMenu` kirjastoviitteessä](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
