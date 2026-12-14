<!-- source: cb0792a55b81 -->
# ContextMenu

Vidjetning oʻz menyusi, foydalanuvchi uni koʻrsatgan joyda ochiladi: oʻng tugma bilan bosish, Menu tugmasi yoki
Shift+F10. Bu chetlanish: DOS Navigator va Turbo Vision da bunday menyu yoʻq edi. Ikki qism: `ContextMenu` -- u
tegishli vidjetning bola vidjeti sifatida eʼlon qilinadigan va hech qachon menyu satriga qoʻshilmaydigan
[SubMenu](menu-bar.md#submenu-menuitem-va-menuline); va `ContextMenuHost` -- uni [PopupMenu](popup-menu.md) da
ochadigan va tanlangan buyruqni xostdan bajaradigan mixin.

![Oynadagi roʻyxat, uning kontekst menyusi bir qator ustida ochilgan](../../en/widgets/shots/context-menu.svg)

## Belgilashda

[Window](window.md) ga mixin kerak emas: uning `local_menu` i -- u ochadigan menyu. U yerda `ContextMenu` bola
vidjetini yoki menyu satri ham koʻrsatadigan `SubMenu` ni koʻrsating, shunda ikkalasi bitta roʻyxat boʻladi:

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

[InputLine](input-line.md) ning oʻz Kesish, Nusxalash, Qoʻyish, Tozalash va Hammasini tanlash bandlari bor.

## Python da

Boshqa har qanday vidjet `ContextMenuHost` ni aralashtiradi va `ContextMenu` bola vidjetini saqlaydi:

<!-- shot: 46x12 -->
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

Tanlangan buyruq klaviaturani qaysi vidjet ushlab turganidan qatʼi nazar xostdan bajariladi, shuning uchun unga
xostning `on_*` ishlovchilari va `commands:` javob beradi.

## Ilgaklar

Xost ularni qayta belgilashi mumkin; har birining standart javobi bor.

| Metod | Standart | Nima u |
|---|---|---|
| `context_menu()` | birinchi koʻrinadigan `ContextMenu` bola vidjeti | Hozir koʻrsatiladigan menyu yoki hech biri boʻlmasa None. Koʻrsatkich ostidagi narsaga bogʻliq menyu qurish uchun qayta belgilang. |
| `prepare_context(x, y)` | hech narsa | Quti ochilishidan oldin xostning oʻz kursorini bosilgan joyga oʻtkazish. |
| `context_point()` | karet ostida, aks holda `(1, 1)` | Klaviatura qutini qayerda ochadi. |
| `context_focus` | `True` | Menyuni ochish xostga klaviaturani beradimi. |

Oʻng tugmaga boshqa maʼno beradigan xost bosish uchun `context_menu()` dan None qaytaradi.

Boshqa kod sinfning har bir xostiga `contribute(HostClass, add)` bilan bandlar qoʻshadi, bunda `add(host, menu)`
ularni qoʻshadi; quti yopilganda ular yana olib tashlanadi, `withdraw()` esa hissani qaytarib oladi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Oʻng tugma bilan bosish | Koʻrsatkich joyida tayyorlaydi, soʻng menyuni oʻsha yerda ochadi |
| Menu, Shift+F10 | `ShowContextMenu` buyrugʻi: menyuni `context_point()` da ochadi |

Quti ichida tugmalar [PopupMenu](popup-menu.md) nikidek, oʻng tugma ham tanlaydi.

## Shuningdek qarang

- [`ContextMenu` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
