<!-- source: cb0792a55b81 -->
# ContextMenu

Menu milik sesebuah widget sendiri, dibuka di tempat pengguna menudingnya: klik kanan, kekunci Menu atau Shift+F10. Satu penyimpangan: DOS Navigator dan Turbo Vision tidak mempunyainya. Dua bahagian: `ContextMenu`, sebuah [SubMenu](menu-bar.md#submenu-menuitem-dan-menuline) yang diisytiharkan sebagai anak kepada widget pemiliknya, yang tidak pernah menyertai bar menu; dan `ContextMenuHost`, mixin yang membukanya dalam sebuah [PopupMenu](popup-menu.md) dan menjalankan arahan yang dipilih daripada hos itu.

![Senarai dalam tetingkap dengan menu konteksnya terbuka di atas satu baris](../../en/widgets/shots/context-menu.svg)

## Dalam penanda

[Window](window.md) tidak memerlukan mixin: `local_menu` miliknya ialah menu yang dibukanya. Namakan anak `ContextMenu` di situ, atau `SubMenu` yang turut ditunjukkan oleh bar, supaya kedua-duanya satu senarai yang sama:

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

[InputLine](input-line.md) mempunyai *Potong*, *Salin*, *Tampal*, *Kosongkan* dan *Pilih semua* sendiri.

## Dalam Python

Mana-mana widget lain mencampurkan `ContextMenuHost` dan memegang anak `ContextMenu`:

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

Arahan yang dipilih dijalankan daripada hos, bukan daripada apa sahaja yang memegang papan kekunci, jadi pengendali `on_*` dan `commands:` hos itulah yang menjawabnya.

## Cangkuknya

Hos boleh mengganti (override) kaedah-kaedah ini; setiap satu mempunyai lalai.

| Kaedah | Lalai | Maksudnya |
|---|---|---|
| `context_menu()` | anak `ContextMenu` pertama yang kelihatan | Menu yang hendak ditunjukkan sekarang, atau None jika tiada. Ganti untuk membina menu yang bergantung pada apa yang berada di bawah penuding. |
| `prepare_context(x, y)` | tiada | Menggerakkan kursor hos sendiri ke tempat klik, sebelum kotak dibuka. |
| `context_point()` | di bawah caret, jika tidak `(1, 1)` | Tempat papan kekunci membuka kotak itu. |
| `context_focus` | `True` | Sama ada membuka menu memberikan papan kekunci kepada hos. |

Hos yang memberikan makna lain kepada butang kanan memulangkan None daripada `context_menu()` bagi klik.

Kod lain menambah entri kepada setiap hos sesuatu kelas dengan `contribute(HostClass, add)`, dengan `add(host, menu)` menambahnya; entri itu dikeluarkan semula apabila kotak ditutup, dan `withdraw()` menarik balik sumbangan itu.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Klik kanan | Bersedia di penuding, kemudian membuka menu di situ |
| Menu, Shift+F10 | Arahan `ShowContextMenu`: membukanya di `context_point()` |

Di dalam kotak, kekuncinya ialah kekunci [PopupMenu](popup-menu.md), dan butang kanan juga memilih.

## Lihat juga

- [`ContextMenu` dalam rujukan pustaka](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
