<!-- source: cb0792a55b81 -->
# ContextMenu

Menyja e vetë një widget-i, e hapur aty ku përdoruesi tregon mbi të: një klikim i djathtë, tasti Menu ose Shift+F10. Një shmangie: DOS Navigator dhe Turbo Vision nuk kishin të tillë. Dy pjesë: `ContextMenu`, një [SubMenu](menu-bar.md#submenu-menuitem-dhe-menuline) i deklaruar si fëmijë i widget-it të cilit i përket, që nuk hyn kurrë në shiritin e menysë; dhe `ContextMenuHost`, mixin-i që e hap atë në një [PopupMenu](popup-menu.md) dhe ekzekuton komandën e zgjedhur nga mikpritësi.

![Një listë në një dritare, me menynë e kontekstit të hapur mbi një rresht](../../en/widgets/shots/context-menu.svg)

## Në shënjim

Një [Window](window.md) nuk ka nevojë për mixin: `local_menu` i saj është menyja që hap. Emërtoni aty një fëmijë `ContextMenu`, ose një `SubMenu` që e tregon edhe shiriti, që të dyja të jenë një listë e vetme:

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

Një [InputLine](input-line.md) ka të vetat *Prit*, *Kopjo*, *Ngjit*, *Pastro* dhe *Përzgjidh të gjitha*.

## Në Python

Çdo widget tjetër përzien `ContextMenuHost` dhe mban një fëmijë `ContextMenu`:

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

Komanda e zgjedhur ekzekutohet nga mikpritësi, jo nga ai që kishte tastierën, kështu që i përgjigjen trajtuesit `on_*` të mikpritësit dhe `commands:` e tij.

## Hook-et

Një mikpritës mund t'i mbishkruajë këto; secila ka një vlerë parazgjedhjeje.

| Metoda | Parazgjedhja | Çfarë është |
|---|---|---|
| `context_menu()` | fëmija i parë i dukshëm `ContextMenu` | Menyja për t'u treguar tani, ose None për asnjë. Mbishkruajeni për të ndërtuar një që varet nga ajo që ndodhet nën treguesin e miut. |
| `prepare_context(x, y)` | asgjë | Zhvendos kursorin e vetë mikpritësit te klikimi, para se të hapet kutia. |
| `context_point()` | nën kursorin e tekstit, përndryshe `(1, 1)` | Ku e hap kutinë tastiera. |
| `context_focus` | `True` | Nëse hapja e menysë i jep tastierën mikpritësit. |

Një mikpritës që i jep butonit të djathtë një kuptim tjetër kthen None nga `context_menu()` për një klikim.

Kodi tjetër u shton zëra të gjithë mikpritësve të një klase me `contribute(HostClass, add)`, ku `add(host, menu)` i shton ato; ata hiqen sërish kur mbyllet kutia, dhe `withdraw()` e tërheq kontributin.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Klikim i djathtë | Përgatit te treguesi i miut, pastaj hap menynë aty |
| Menu, Shift+F10 | Komanda `ShowContextMenu`: e hap te `context_point()` |

Në kuti, tastet janë ato të një [PopupMenu](popup-menu.md), dhe edhe butoni i djathtë zgjedh.

## Shihni edhe

- [`ContextMenu` në referencën e bibliotekës](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
