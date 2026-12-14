<!-- source: ca34f140d756 -->
# MenuBar

Baris menu di sepanjang bahagian atas skrin: `TMenuBar` Turbo Vision. F10 atau Alt+huruf membuka menu ke bawah. Menunya ialah [SubMenu](#submenu-menuitem-dan-menuline); setiap satu memegang item, pemisah dan submenu lanjut.

![Bar menu dengan menu File dibuka ke bawah](../../en/widgets/shots/menu-bar.svg)

## Dalam penanda

Menu ditulis sebagai pepohon. Bentuk sebaris mengekalkan setiap entri pada satu baris:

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

Berikan setiap submenu satu `id`: itulah cara Python menemuinya (`main_menu.window`). Item File belum menamakan arahan, maka ia ditunjukkan kelabu: berikan setiap satu `command=` bagi arahan yang dikendalikan oleh aplikasi anda, seperti yang dilakukan oleh contoh Python di bawah.

## Dalam Python

`MenuBar` dan `SubMenu` berkongsi kaedah yang sama untuk membina dan mengubah menu. Sauh (`before=`, `after=`) ialah entri, kapsyen Inggerisnya tanpa tilde, atau arahan.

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

Item didayakan selagi sesuatu dalam aplikasi boleh menjalankan arahannya: blok `commands:`, atau pengendali `on_<command>` pada widget yang berfokus atau salah satu induknya.

Entri boleh diubah semasa aplikasi berjalan:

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

| Widget | Maksudnya | Barisnya |
|---|---|---|
| `SubMenu` | Kotak menu, pada bar atau di dalam menu lain | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` apabila tetingkap menambahkannya pada bar |
| `MenuItem` | Satu entri yang meminta arahan | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Pemisah | tiada |

- Item yang arahannya tidak dapat dijalankan oleh apa-apa ketika ini dikelabukan; item tanpa `command` sentiasa kelabu dalam bar menu (sebaliknya [PopupMenu](popup-menu.md) yang menjawabnya).
- `key` hanya ditunjukkan selagi tiada jadual kekunci mengikat arahan itu; kekunci yang terikat dibaca daripada ikatannya.
- ✓ di sebelah item ialah `checks()` arahan itu; `ticked: True` menandakannya walau apa pun.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| F10 | Membuka menu pertama ke bawah |
| Alt+huruf | Membuka ke bawah menu yang kapsyennya menandakan huruf itu |
| Left, Right | Menu bersebelahan |
| Up, Down, Home, End | Bergerak dalam menu yang terbuka |
| Enter, huruf | Menjalankan item yang diserlahkan, atau yang ditandakan |
| Esc | Menutup menu |

## Lihat juga

- [`MenuBar` dalam rujukan pustaka](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
