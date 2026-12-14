<!-- source: cb0792a55b81 -->
# ContextMenu

Logrīka paša izvēlne, kas atveras tur, kur lietotājs uz to norāda: labais klikšķis, taustiņš Menu vai Shift+F10.
Atkāpe no oriģināla: DOS Navigator un Turbo Vision tādas nebija. Divas daļas: `ContextMenu` --
[SubMenu](menu-bar.md#submenu-menuitem-un-menuline), deklarēta kā tā logrīka bērns, kuram tā pieder, un nekad
nepievienojas izvēļņu joslai; un `ContextMenuHost` -- piejaukums, kas to atver [PopupMenu](popup-menu.md) un izpilda
izvēlēto komandu no saimnieka.

![Saraksts logā ar tā konteksta izvēlni, atvērtu virs rindas](../../en/widgets/shots/context-menu.svg)

## Iezīmēšanā

[Window](window.md) piejaukums nav vajadzīgs: tā `local_menu` ir izvēlne, ko tas atver. Norādiet tur `ContextMenu`
bērnu vai `SubMenu`, ko rāda arī josla, lai abi būtu viens saraksts:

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

[InputLine](input-line.md) ir pašai savi *Izgriezt*, *Kopēt*, *Ielīmēt*, *Tīrīt* un *Atlasīt visu*.

## Python kodā

Jebkurš cits logrīks iejauc `ContextMenuHost` un tur `ContextMenu` bērnu:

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

Izvēlētā komanda izpildās no saimnieka, nevis no tā, kam bija tastatūra, tāpēc uz to atbild saimnieka `on_*`
apstrādātāji un `commands:`.

## Āķi

Saimnieks var tos pārdefinēt; katram ir noklusējums.

| Metode | Noklusējums | Kas tā ir |
|---|---|---|
| `context_menu()` | pirmais redzamais `ContextMenu` bērns | Izvēlne, ko rādīt tagad, vai None, ja nevienas. Pārdefinējiet, lai izveidotu tādu, kas atkarīga no tā, kas ir zem rādītāja. |
| `prepare_context(x, y)` | nekas | Pārvieto saimnieka paša kursoru uz klikšķa vietu, pirms lodziņš atveras. |
| `context_point()` | zem teksta kursora, citādi `(1, 1)` | Kur lodziņu atver tastatūra. |
| `context_focus` | `True` | Vai izvēlnes atvēršana dod saimniekam tastatūru. |

Saimnieks, kas labajai pogai piešķir citu nozīmi, klikšķim atgriež None no `context_menu()`.

Cits kods pievieno ierakstus katram klases saimniekam ar `contribute(HostClass, add)`, kur `add(host, menu)` tos
pievieno; kad lodziņš aizveras, tie atkal tiek izņemti, un `withdraw()` šo ieguldījumu atsauc.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Labais klikšķis | Sagatavo pie rādītāja, tad atver izvēlni tur |
| Menu, Shift+F10 | Komanda `ShowContextMenu`: atver to vietā `context_point()` |

Lodziņā taustiņi ir tādi paši kā [PopupMenu](popup-menu.md), un izvēlēties var arī ar labo pogu.

## Skatīt arī

- [`ContextMenu` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
