<!-- source: ca7062c22550 -->
# MenuBox

Satu menu yang terbuka: kolom entri berbingkai dengan salah satunya terpilih, digambar seperti `TMenuBox.Draw` milik
Turbo Vision menggambarnya. Sebuah [MenuBar](menu-bar.md) menurunkannya di bawah keterangannya dan sebuah
[PopupMenu](popup-menu.md) membukanya di mana saja; `MenuBox` adalah apa yang mereka gambar, dan ia tidak menerima
tombol sendiri.

![Kotak menu berjudul "Edit", entri kedua terpilih dan satu entri kelabu](../../en/widgets/shots/menu-box.svg)

Aplikasi jarang membuat kotak ini sendiri: ia menulis [SubMenu](menu-bar.md#submenu-menuitem-dan-menuline) dan
membiarkan bilah atau popup membukanya. Buatlah secara langsung untuk menggambar menu yang tidak menerima keyboard,
misalnya pratinjau.

## Dalam markup

Apa yang ditampilkan kotak adalah entri-entri sebuah `SubMenu`; kotaknya sendiri dibuat oleh siapa pun yang
membukanya:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Dalam Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` adalah `(width, height)` yang diperlukan kotak untuk *menu*: entri terlebar ditambah enam,
tombolnya dan dua spasi, tidak pernah kurang dari sepuluh; satu baris per entri dan dua untuk bingkai. Kotak yang
dibuka lebih pendek dari itu akan bergulir, dengan `▲` dan `▼` pada bingkainya di tempat entri tersembunyi.

## Properti

| Nama | Bawaan | Artinya |
|---|---|---|
| `menu` | `None` | `SubMenu` yang ditampilkan; argumen pertama konstruktor. |
| `current` | `-1` | Entri yang terpilih, indeks ke dalam `entries()`; -1 jika tidak ada. |
| `title` | `""` | Keterangan di tengah bingkai atas; kotak melebar untuk memuatnya. |
| `footer` | `""` | Keterangan di tengah bingkai bawah. |
| `behind` | `None` | Widget yang sudut pandangnya menentukan entri mana yang aktif. |
| `shadow` | `True` | Ia memberi bayangan Turbo Vision. |

Sebuah entri tampil kelabu jika `disabled` atau jika tidak ada yang dapat menjalankan perintahnya dari `behind`;
sakelar yang menyala diberi tanda centang `√`. Bagian-bagiannya untuk stylesheet: `MenuBox::item` dan
`MenuBox::hotkey`, masing-masing dengan `:selected` dan `:disabled`.

## Tombol

Tidak ada: bilah atau popup yang membukanya yang memindahkan `current` dan memilih. `step(delta)`, `move(delta)` dan
`page(delta)` adalah cara mereka memindahkannya, sambil melewati garis pemisah.

## Lihat juga

- [`MenuBox` di referensi pustaka](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Jendela dan menu](../10-windows-and-menus.md)
