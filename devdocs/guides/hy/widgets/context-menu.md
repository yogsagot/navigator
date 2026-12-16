<!-- source: cb0792a55b81 -->
# ContextMenu

Վիջեթի սեփական մենյուն, որը բացվում է այնտեղ, որտեղ օգտատերը ցույց է տալիս դրա վրա. աջ սեղմում, Menu ստեղնը կամ Shift+F10։ Շեղում բնօրինակից. DOS Navigator-ը և Turbo Vision-ը այդպիսին չունեին։ Երկու մաս. `ContextMenu`-ն՝ [SubMenu](menu-bar.md#submenu-menuitem-և-menuline), որը հայտարարվում է որպես այն վիջեթի զավակ, որին պատկանում է, և երբեք չի միանում մենյուի գոտուն, և `ContextMenuHost`-ը՝ mixin դասը, որը բացում է այն [PopupMenu](popup-menu.md)-ում և կատարում ընտրված հրամանը տիրոջ անունից։

![Ցուցակ պատուհանում՝ շարքի վրա բացված համատեքստային մենյուով](../../en/widgets/shots/context-menu.svg)

## Նշագրման մեջ

[Window](window.md)-ին mixin պետք չէ. նրա `local_menu`-ն այն մենյուն է, որը նա բացում է։ Այնտեղ նշեք `ContextMenu` զավակ կամ `SubMenu`, որը ցույց է տալիս նաև մենյուի գոտին, որպեսզի երկուսը մեկ ցուցակ լինեն.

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

[InputLine](input-line.md)-ն ունի իր սեփական *Կտրել*, *Պատճենել*, *Տեղադրել*, *Մաքրել* և *Ընտրել բոլորը* տարրերը։

## Python-ում

Ցանկացած այլ վիջեթ խառնում է `ContextMenuHost`-ը և պահում `ContextMenu` զավակ.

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

Ընտրված հրամանը կատարվում է տիրոջից, ոչ թե այն վիջեթից, որի մոտ ստեղնաշարն էր, ուստի դրան պատասխանում են տիրոջ `on_*` մշակիչները և `commands:`-ը։

## Հուկերը

Տերը կարող է վերասահմանել դրանք. յուրաքանչյուրն ունի լռելյայն վարք։

| Մեթոդ | Լռելյայն | Ինչ է այն |
|---|---|---|
| `context_menu()` | առաջին տեսանելի `ContextMenu` զավակը | Մենյուն, որը պետք է ցույց տալ հիմա, կամ None՝ ոչ մեկի համար։ Վերասահմանեք՝ կառուցելու համար մեկը, որը կախված է ցուցիչի տակ եղածից։ |
| `prepare_context(x, y)` | ոչինչ | Տիրոջ սեփական կուրսորը տեղափոխել սեղմման կետ՝ մինչև տուփի բացվելը։ |
| `context_point()` | տեքստային կուրսորի տակ, այլապես `(1, 1)` | Որտեղ է ստեղնաշարը բացում տուփը։ |
| `context_focus` | `True` | Արդյոք մենյուն բացելը ստեղնաշարը տալիս է տիրոջը։ |

Տերը, որը աջ կոճակին այլ իմաստ է տալիս, սեղմման դեպքում `context_menu()`-ից վերադարձնում է None։

Այլ կոդը մի դասի բոլոր տերերին տարրեր է ավելացնում `contribute(HostClass, add)`-ով, որտեղ `add(host, menu)`-ն ավելացնում է դրանք. դրանք կրկին հանվում են, երբ տուփը փակվում է, իսկ `withdraw()`-ը հետ է վերցնում ներդրումը։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Աջ սեղմում | Նախապատրաստել ցուցիչի մոտ, ապա բացել մենյուն այնտեղ |
| Menu, Shift+F10 | `ShowContextMenu` հրամանը. բացել այն `context_point()`-ում |

Տուփում ստեղները [PopupMenu](popup-menu.md)-ինն են, և աջ կոճակը նույնպես ընտրում է։

## Տե՛ս նաև

- [`ContextMenu` գրադարանի տեղեկատուում](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
