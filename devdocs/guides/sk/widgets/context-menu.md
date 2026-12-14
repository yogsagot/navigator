<!-- source: cb0792a55b81 -->
# ContextMenu

Vlastná ponuka widgetu, otvorená tam, kam naň používateľ ukazuje: kliknutím pravým tlačidlom, klávesom Menu alebo
Shift+F10. Odchýlka: DOS Navigator ani Turbo Vision žiadnu nemali. Dve časti: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-a-menuline) deklarovaná ako potomok widgetu, ku ktorému patrí, ktorá sa nikdy
nepridá k lište ponúk; a `ContextMenuHost`, mixin, ktorý ju otvorí v [PopupMenu](popup-menu.md) a spustí príkaz
vybraný z hostiteľa.

![Zoznam v okne s otvorenou kontextovou ponukou nad riadkom](../../en/widgets/shots/context-menu.svg)

## V značkovaní

[Window](window.md) nepotrebuje mixin: jeho `local_menu` je ponuka, ktorú otvorí. Uveďte tam potomka `ContextMenu`
alebo `SubMenu`, ktorú ukazuje aj lišta, aby obe boli jedným zoznamom:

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

[InputLine](input-line.md) má vlastné položky *Vystrihnúť*, *Kopírovať*, *Vložiť*, *Vymazať* a *Vybrať všetko*.

## V Pythone

Každý iný widget primieša `ContextMenuHost` a má potomka `ContextMenu`:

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

Vybraný príkaz sa spustí z hostiteľa, nie z toho, čo práve malo klávesnicu, takže naň odpovedajú obsluhy `on_*`
a `commands:` hostiteľa.

## Háčiky (hooks)

Hostiteľ ich môže prepísať; každý má predvolenú hodnotu.

| Metóda | Predvolená hodnota | Čo to je |
|---|---|---|
| `context_menu()` | prvý viditeľný potomok `ContextMenu` | Ponuka, ktorá sa má teraz ukázať, alebo None pre žiadnu. Prepíšte ju, ak chcete vytvoriť ponuku závislú od toho, čo je pod ukazovateľom. |
| `prepare_context(x, y)` | nič | Presunie vlastný kurzor hostiteľa na miesto kliknutia ešte pred otvorením ponuky. |
| `context_point()` | pod textovým kurzorom, inak `(1, 1)` | Kde ponuku otvorí klávesnica. |
| `context_focus` | `True` | Či otvorenie ponuky dá hostiteľovi klávesnicu. |

Hostiteľ, ktorý pravému tlačidlu dáva iný význam, vráti pri kliknutí z `context_menu()` None.

Iný kód pridáva položky každému hostiteľovi triedy cez `contribute(HostClass, add)`, kde ich pridá `add(host, menu)`;
keď sa ponuka zavrie, znova sa odoberú, a `withdraw()` príspevok vezme späť.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Kliknutie pravým tlačidlom | Pripraví sa na mieste ukazovateľa a potom tam otvorí ponuku |
| Menu, Shift+F10 | Príkaz `ShowContextMenu`: otvorí ju na `context_point()` |

V ponuke platia klávesy [PopupMenu](popup-menu.md) a vyberá aj pravé tlačidlo.

## Pozri tiež

- [`ContextMenu` v referenčnej príručke knižnice](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Okná a ponuky](../10-windows-and-menus.md)
