<!-- source: cb0792a55b81 -->
# ContextMenu

Widjetiň öz menýusy, ulanyjy ony görkezen ýerinde açylýar: sag basyş, Menu düwmesi ýa-da Shift+F10. Bu asyl nusgadan
tapawut: DOS Navigator-da we Turbo Vision-da beýle zat ýokdy. Iki bölek: `ContextMenu`, degişli widjetiniň çagasy
hökmünde yglan edilýän we hiç haçan menýu zolagyna goşulmaýan [SubMenu](menu-bar.md#submenu-menuitem-we-menuline);
we `ContextMenuHost`, ony [PopupMenu](popup-menu.md)-da açýan we saýlanan buýrugy eýesinden işledýän garyndy.

![Penjirede sanaw, onuň kontekst menýusy bir setiriň üstünde açyk](../../en/widgets/shots/context-menu.svg)

## Belgilemede

[Window](window.md)-a garyndy gerek däl: onuň `local_menu`-sy onuň açýan menýusydyr. Ol ýerde `ContextMenu` çagasyny
ýa-da menýu zolagynyň hem görkezýän `SubMenu`-syny atlandyryň, şonda ikisi bir sanaw bolar:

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

[InputLine](input-line.md)-yň özüniň *Kesmek*, *Göçürmek*, *Goýmak*, *Arassalamak* we *Hemmesini saýlamak* elementleri
bar.

## Python-da

Islendik başga widjet `ContextMenuHost`-y garyndy hökmünde goşýar we `ContextMenu` çagasyny saklaýar:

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

Saýlanan buýruk klawiatura kimde bolsa ondan däl-de, eýesinden işleýär, şonuň üçin oňa eýesiniň `on_*` işleýjileri
we `commands:` jogap berýär.

## Ilgekler

Eýesi bulary täzeden kesgitläp biler; olaryň her biriniň adaty bahasy bar.

| Metod | Adaty baha | Näme |
|---|---|---|
| `context_menu()` | ilkinji görünýän `ContextMenu` çagasy | Häzir görkeziljek menýu ýa-da hiç biri üçin None. Syçan görkezijisiniň astynda näme bolsa, şoňa bagly menýu gurmak üçin täzeden kesgitläň. |
| `prepare_context(x, y)` | hiç zat | Guty açylmazdan öň eýesiniň öz kursoryny basylan ýere süýşürýär. |
| `context_point()` | karetkanyň astynda, ýogsa `(1, 1)` | Klawiaturanyň gutyny açýan ýeri. |
| `context_focus` | `True` | Menýuny açmagyň eýesine klawiaturany berýändigi. |

Sag düwmä başga many berýän eýesi basyş üçin `context_menu()`-den None gaýtarýar.

Başga kod `contribute(HostClass, add)` arkaly bir klasyň ähli eýelerine elementler goşýar, bu ýerde olary
`add(host, menu)` goşýar; guty ýapylanda olar ýene aýrylýar, `withdraw()` bolsa goşantyny yzyna alýar.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Sag basyş | Syçan görkezijisiniň ýerinde taýýarlaýar, soňra menýuny şol ýerde açýar |
| Menu, Shift+F10 | `ShowContextMenu` buýrugy: ony `context_point()`-de açýar |

Gutynyň içinde düwmeler [PopupMenu](popup-menu.md)-yňky ýalydyr, sag düwme hem saýlaýar.

## Şeýle hem serediň

- [`ContextMenu` kitaphana salgylanmasynda](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
