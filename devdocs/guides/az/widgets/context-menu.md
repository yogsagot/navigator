<!-- source: cb0792a55b81 -->
# ContextMenu

Vidcetin öz menyusu, istifadəçinin onu göstərdiyi yerdə açılır: sağ klik, Menu düyməsi və ya Shift+F10. Bu, orijinaldan fərqdir: DOS Navigator-da və Turbo Vision-da belə bir şey yox idi. İki hissədən ibarətdir: `ContextMenu` — aid olduğu vidcetin uşaq elementi kimi elan edilən və heç vaxt menyu zolağına qoşulmayan [SubMenu](menu-bar.md#submenu-menuitem-və-menuline); və `ContextMenuHost` — onu [PopupMenu](popup-menu.md)-da açan və seçilən əmri sahibdən işə salan mixin.

![Pəncərədə siyahı, bir sətrin üzərində onun kontekst menyusu açıqdır](../../en/widgets/shots/context-menu.svg)

## Nişanlamada

[Window](window.md)-a mixin lazım deyil: onun `local_menu`-su açdığı menyudur. Orada bir `ContextMenu` uşaq elementini və ya menyu zolağının da göstərdiyi bir `SubMenu`-nu adlandırın ki, ikisi bir siyahı olsun:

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

[InputLine](input-line.md)-ın öz *Kəs*, *Kopyala*, *Yapışdır*, *Təmizlə* və *Hamısını seç* bəndləri var.

## Python-da

Hər başqa vidcet `ContextMenuHost`-u qarışdırır və bir `ContextMenu` uşaq elementi saxlayır:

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

Seçilən əmr klaviaturanın olduğu yerdən deyil, sahibdən işə düşür, ona görə ona sahibin `on_*` emalediciləri və `commands:` cavab verir.

## Qarmaqlar

Sahib bunları yenidən təyin edə bilər; hər birinin standartı var.

| Metod | Standart | Nədir |
|---|---|---|
| `context_menu()` | ilk görünən `ContextMenu` uşaq elementi | İndi göstəriləcək menyu, və ya heç biri üçün None. Göstəricinin altındakından asılı menyu qurmaq üçün yenidən təyin edin. |
| `prepare_context(x, y)` | heç nə | Qutu açılmazdan əvvəl sahibin öz kursorunu klikin yerinə aparır. |
| `context_point()` | karetin altı, əks halda `(1, 1)` | Klaviaturanın qutunu açdığı yer. |
| `context_focus` | `True` | Menyunu açmağın klaviaturanı sahibə verib-vermədiyi. |

Sağ düyməyə başqa məna verən sahib klik üçün `context_menu()`-dan None qaytarır.

Başqa kod bir sinfin bütün sahiblərinə `contribute(HostClass, add)` ilə bəndlər əlavə edir; burada `add(host, menu)` onları əlavə edir; qutu bağlananda onlar yenidən çıxarılır, `withdraw()` isə əlavəni geri götürür.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Sağ klik | Göstəricinin yerində hazırlayır, sonra menyunu orada açır |
| Menu, Shift+F10 | `ShowContextMenu` əmri: onu `context_point()`-də açır |

Qutuda düymələr [PopupMenu](popup-menu.md)-nunkudur, sağ düymə də seçir.

## Həmçinin baxın

- [`ContextMenu` kitabxana arayışında](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
