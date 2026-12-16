<!-- source: cb0792a55b81 -->
# ContextMenu

Lūgreika pošys izvieļne, attaiseita tur, kur lītuotuojs iz jū ruoda: lobuo klikšķs, tausteņs Menu voi Shift+F10. Atškireiba nu originala: DOS Navigator i Turbo Vision taidys nabeja. Divi gabali: `ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-i-menuline), deklarāts kai lūgreika, kuram jis pīder, bārns, kurs nikod napīsavīnoj izvieļnis joslai; i `ContextMenuHost`, pīmaisejums (mixin), kurs jū attaisa [PopupMenu](popup-menu.md) i izpylda izavielātū komandu nu saiminīka.

![Saroksts lūgā ar attaiseitu konteksta izvieļni viers rindys](../../en/widgets/shots/context-menu.svg)

## Īzeimēšonā

[Window](window.md) pīmaisejuma navajag: juo `local_menu` ir izvieļne, kuru jis attaisa. Nūsaucit tur `ContextMenu` bārnu voi `SubMenu`, kuru ruoda ari izvieļnis josla, tai ka obi ir vīns saroksts:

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

[InputLine](input-line.md) ir sovi *Izgrīzt*, *Kopēt*, *Īlimēt*, *Nūteireit* i *Atlaseit vysu*.

## Python kodā

Kotrs cyts lūgreiks pīmaisa `ContextMenuHost` i tur `ContextMenu` bārnu:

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

Izavielātuo komanda teik izpyldeita nu saiminīka, na nu tuo, kam beja tastatura, tuopēc iz jū atbiļd saiminīka `on_*` apstruoduotuoji i `commands:`.

## Uoķi

Saiminīks drūš tūs puorraksteit; kotram ir nūklusiejums.

| Metode | Nūklusiejums | Kas tys ir |
|---|---|---|
| `context_menu()` | pyrmais radzamais `ContextMenu` bārns | Izvieļne, kū ruodeit niu, voi None, ka nivīnys. Puorrakstit, kab taiseitu taidu, kas atkareigs nu tuo, kas ir zam ruodeituoja. |
| `prepare_context(x, y)` | nikas | Puorvītoj saiminīka poša kursoru iz klikšķa vītu, pyrms lūdzeņš atsaver. |
| `context_point()` | zam teksta kursora, cytaiž `(1, 1)` | Kur tastatura attaisa lūdzeni. |
| `context_focus` | `True` | Voi izvieļnis attaiseišona dūd saiminīkam tastaturu. |

Saiminīks, kurs lobajai pelis pogai dūd cytu nūzeimi, klikšķam atgrīž None nu `context_menu()`.

Cyts kods pīlik īrokstus kotram klasis saiminīkam ar `contribute(HostClass, add)`, kur `add(host, menu)` jūs pīlik; jī teik izjimti, kod lūdzeņš aizasataisa, i `withdraw()` pīvīnuojumu jem atpakaļ.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Lobuo klikšķs | Sagatavoj pi ruodeituoja, tod tur attaisa izvieļni |
| Menu, Shift+F10 | Komanda `ShowContextMenu`: attaisa jū pi `context_point()` |

Lūdzenī tausteni ir [PopupMenu](popup-menu.md) tausteni, i izvielej ari lobuo pelis poga.

## Verīs ari

- [`ContextMenu` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
