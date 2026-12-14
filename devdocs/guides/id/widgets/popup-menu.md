<!-- source: 2dc25dfcc489 -->
# PopupMenu

Kotak menu yang dibuka tersendiri, di mana saja, dan menjawab dengan entri yang dipilih: `TMenuPopup` milik Turbo
Vision, yang dijalankan DOS Navigator untuk menawarkan huruf-huruf drive di atas panel. Ia berjalan seperti kotak
dialog: `execute()` mengembalikan `MenuItem` yang dipilih, atau None untuk Esc.

![Popup berjudul "Go to" dengan submenu Recent terbuka di sampingnya](../../en/widgets/shots/popup-menu.svg)

Entri-entrinya tidak memerlukan perintah: popup menjawab dengan item itu, dan pemanggil yang bertindak atasnya. Item
yang memang menyebut sebuah perintah tampil kelabu selama tidak ada yang dapat menjalankannya.

## Dalam markup

Entri-entrinya adalah sebuah `SubMenu`, dideklarasikan seperti menu lainnya; popup-nya dibuat dan dijalankan dari
Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Dalam Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Jalankan dari task yang dimulai handler, jangan pernah di-await di dalam handler, lalu baca jawabannya:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Properti

Semuanya milik konstruktor: `PopupMenu(menu, x, y, *, ...)`.

| Argumen | Bawaan | Artinya |
|---|---|---|
| `menu` | `SubMenu` kosong | Entri-entrinya. |
| `x`, `y` | `0`, `0` | Sudut kiri atas kotak di layar; digeser kembali ke dalam layar jika tidak muat. |
| `current` | `-1` | Entri yang terpilih saat dibuka; -1 untuk entri pertama yang dapat dipilih. |
| `title`, `footer` | `""` | Keterangan di bingkai atas dan bawah kotak. |
| `behind` | `None` | Widget yang sudut pandangnya menentukan apakah perintah sebuah entri aktif. |
| `keys` | `()` | Tombol yang menutup kotak pada entri yang terpilih; `pressed` menyebut yang mana, `selected` di mana. |
| `buttons` | `("left",)` | Tombol mouse yang memilih; menu konteks menambahkan `"right"`. |
| `submenu` | `None` | `(index, current)`: submenu dari kotak pertama yang langsung dibuka, dan entrinya yang dipilih. |
| `hints` | `()` | Apa yang ditampilkan bilah tombol selama ia terbuka, sebagai pasangan `(label, caption)`. |
| `help_topic` | `""` | Apa yang ditampilkan F1 jika entri yang terpilih tidak menyebut topik. |

Setelah ditutup, `selected` adalah indeks entri yang terpilih dan `pressed` adalah tombol dari `keys` yang
menutupnya, atau None. Kotak yang lebih tinggi daripada layar dipotong sesuai layar dan bergulir.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Up, Down, Home, End | Bergerak, melewati garis pemisah dan berputar kembali |
| PgUp, PgDn | Setinggi kotak, jika kotak bergulir |
| Enter, huruf yang ditandai | Memilih; submenu terbuka di samping entrinya |
| Right, Left | Membuka submenu yang terpilih; menutup kotak teratas |
| Esc | Menutup kotak teratas; yang terakhir menjawab None |
| F1 | Bantuan: `help_topic` milik entri yang terpilih |

Klik memilih apa yang ada di bawahnya saat tombol dilepas; tekanan di luar semua kotak menutup popup.

## Lihat juga

- [`PopupMenu` di referensi pustaka](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Jendela dan menu](../10-windows-and-menus.md)
