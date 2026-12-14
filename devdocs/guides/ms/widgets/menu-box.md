<!-- source: ca7062c22550 -->
# MenuBox

Satu menu yang terbuka: lajur entri berbingkai dengan salah satunya dipilih, dilukis sebagaimana `TMenuBox.Draw` Turbo Vision melukisnya. [MenuBar](menu-bar.md) melungsurkannya di bawah kapsyennya dan [PopupMenu](popup-menu.md) membukanya di mana-mana; `MenuBox` ialah apa yang mereka lukis, dan ia tidak menerima kekunci sendiri.

![Kotak menu bertajuk "Edit", entri kedua dipilih dan satu dikelabukan](../../en/widgets/shots/menu-box.svg)

Aplikasi jarang membuat kotak sendiri: ia menulis [SubMenu](menu-bar.md#submenu-menuitem-dan-menuline) dan membiarkan bar atau popup membukanya. Buat satu secara terus untuk melukis menu yang tidak menerima papan kekunci, seperti pratonton.

## Dalam penanda

Apa yang ditunjukkan oleh kotak ialah entri sebuah `SubMenu`; kotak itu sendiri dibuat oleh siapa sahaja yang membukanya:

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

`MenuBox.measure(menu)` ialah `(width, height)` yang diambil oleh kotak bagi *menu*: entri paling lebar tambah enam, kekuncinya dan dua ruang, tidak pernah kurang daripada sepuluh; satu baris bagi setiap entri dan dua untuk bingkai. Kotak yang dibuka lebih pendek daripada itu akan menskrol, dengan `▲` dan `▼` pada bingkainya di tempat entri tersembunyi.

## Sifat

| Nama | Lalai | Maksudnya |
|---|---|---|
| `menu` | `None` | `SubMenu` yang ditunjukkan; argumen pertama pembina. |
| `current` | `-1` | Entri yang dipilih, indeks ke dalam `entries()`; -1 jika tiada. |
| `title` | `""` | Kapsyen di tengah bingkai atas; kotak melebar untuk memuatkannya. |
| `footer` | `""` | Kapsyen di tengah bingkai bawah. |
| `behind` | `None` | Widget yang sudut pandangnya menentukan entri mana yang didayakan. |
| `shadow` | `True` | Ia menghasilkan bayang Turbo Vision. |

Entri dikelabukan apabila ia `disabled` atau tiada apa-apa dapat menjalankan arahannya dari `behind`; togol yang hidup ditandakan `√`. Bahagiannya untuk helaian gaya: `MenuBox::item` dan `MenuBox::hotkey`, setiap satu dengan `:selected` dan `:disabled`.

## Kekunci

Tiada: bar atau popup yang membukanya yang menggerakkan `current` dan memilih. `step(delta)`, `move(delta)` dan `page(delta)` ialah cara mereka menggerakkannya, sambil melangkau garisan pemisah.

## Lihat juga

- [`MenuBox` dalam rujukan pustaka](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
