<!-- source: cb0792a55b81 -->
# ContextMenu

Menu milik sebuah widget sendiri, dibuka di tempat pengguna menunjuknya: klik kanan, tombol Menu atau Shift+F10.
Sebuah penyimpangan: DOS Navigator dan Turbo Vision tidak memilikinya. Dua bagian: `ContextMenu`, sebuah
[SubMenu](menu-bar.md#submenu-menuitem-dan-menuline) yang dideklarasikan sebagai anak dari widget pemiliknya, yang
tidak pernah bergabung ke bilah menu; dan `ContextMenuHost`, mixin yang membukanya dalam sebuah
[PopupMenu](popup-menu.md) dan menjalankan perintah yang dipilih dari host.

![Sebuah daftar dalam jendela dengan menu konteksnya terbuka di atas sebuah baris](../../en/widgets/shots/context-menu.svg)

## Dalam markup

Sebuah [Window](window.md) tidak memerlukan mixin: `local_menu`-nya adalah menu yang dibukanya. Sebutkan anak
`ContextMenu` di sana, atau `SubMenu` yang juga ditampilkan bilah menu, sehingga keduanya menjadi satu daftar:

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

Sebuah [InputLine](input-line.md) memiliki *Potong*, *Salin*, *Tempel*, *Hapus* dan *Pilih semua* sendiri.

## Dalam Python

Widget lain mana pun mencampurkan `ContextMenuHost` dan memegang anak `ContextMenu`:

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

Perintah yang dipilih dijalankan dari host, bukan dari apa pun yang memegang papan ketik, sehingga handler `on_*` dan
`commands:` milik host yang menjawabnya.

## Hook-nya

Sebuah host dapat menimpa ini; masing-masing memiliki bawaan.

| Metode | Bawaan | Artinya |
|---|---|---|
| `context_menu()` | anak `ContextMenu` pertama yang terlihat | Menu yang ditampilkan sekarang, atau None jika tidak ada. Timpa untuk membangun menu yang bergantung pada apa yang ada di bawah penunjuk. |
| `prepare_context(x, y)` | tidak ada | Memindahkan kursor milik host sendiri ke tempat klik, sebelum kotaknya terbuka. |
| `context_point()` | di bawah caret, selain itu `(1, 1)` | Tempat papan ketik membuka kotaknya. |
| `context_focus` | `True` | Apakah membuka menu memberikan papan ketik kepada host. |

Host yang memberi tombol kanan makna lain mengembalikan None dari `context_menu()` untuk sebuah klik.

Kode lain menambahkan entri ke setiap host dari suatu kelas dengan `contribute(HostClass, add)`, dengan
`add(host, menu)` yang menambahkannya; entri itu dikeluarkan lagi saat kotaknya tertutup, dan `withdraw()` menarik
kembali kontribusi tersebut.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Klik kanan | Menyiapkan di penunjuk, lalu membuka menu di sana |
| Menu, Shift+F10 | Perintah `ShowContextMenu`: membukanya di `context_point()` |

Di dalam kotak, tombolnya adalah milik [PopupMenu](popup-menu.md), dan tombol kanan mouse juga memilih.

## Lihat juga

- [`ContextMenu` di referensi pustaka](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Jendela dan menu](../10-windows-and-menus.md)
