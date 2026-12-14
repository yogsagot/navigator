<!-- source: ca34f140d756 -->
# MenuBar

Deretan menu di sepanjang bagian atas layar: `TMenuBar` milik Turbo Vision. F10 atau Alt+huruf membuka sebuah menu
ke bawah. Menu-menunya adalah [SubMenu](#submenu-menuitem-dan-menuline); masing-masing memuat item, pemisah, dan
submenu lebih lanjut.

![Bilah menu dengan menu File terbuka ke bawah](../../en/widgets/shots/menu-bar.svg)

## Dalam markup

Menu ditulis sebagai pohon. Bentuk sebaris menjaga setiap entri dalam satu baris:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Berikan `id` pada setiap submenu: dengan itulah Python menemukannya (`main_menu.window`).
Item-item File belum menyebut perintah apa pun, sehingga tampil kelabu: berikan masing-masing `command=` dari
perintah yang ditangani aplikasi Anda, seperti yang dilakukan contoh Python di bawah.

## Dalam Python

`MenuBar` dan `SubMenu` berbagi metode yang sama untuk membangun dan mengubah menu. Sebuah jangkar (`before=`,
`after=`) adalah sebuah entri, keterangan bahasa Inggrisnya tanpa tilde, atau sebuah perintah.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

Sebuah item aktif selama ada sesuatu di dalam aplikasi yang dapat menjalankan perintahnya: blok `commands:`, atau
handler `on_<command>` pada widget yang terfokus atau salah satu induknya.

Entri dapat diubah selagi aplikasi berjalan:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem dan MenuLine

| Widget | Artinya | Barisnya |
|---|---|---|
| `SubMenu` | Kotak menu, pada bilah atau di dalam menu lain | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` ketika sebuah jendela menambahkannya ke bilah |
| `MenuItem` | Satu entri yang meminta sebuah perintah | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Pemisah | tidak ada |

- Item yang perintahnya saat ini tidak dapat dijalankan oleh apa pun tampil kelabu; item tanpa `command` selalu
  kelabu di bilah menu (sebuah [PopupMenu](popup-menu.md) justru menjawab dengannya).
- `key` hanya ditampilkan selama tidak ada tabel tombol yang mengikat perintah itu; tombol yang terikat dibaca dari
  ikatannya.
- Tanda ✓ di samping item adalah `checks()` milik perintahnya; `ticked: True` mencentangnya apa pun keadaannya.

## Tombol

| Tombol | Fungsinya |
|---|---|
| F10 | Membuka menu pertama ke bawah |
| Alt+huruf | Membuka ke bawah menu yang keterangannya menandai huruf itu |
| Left, Right | Menu di sebelahnya |
| Up, Down, Home, End | Bergerak di dalam menu yang terbuka |
| Enter, huruf | Menjalankan item yang disorot, atau yang ditandai |
| Esc | Menutup menu |

## Lihat juga

- [`MenuBar` di referensi pustaka](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Jendela dan menu](../10-windows-and-menus.md)
