<!-- source: 2dc25dfcc489 -->
# PopupMenu

Kotak menu yang dibuka sendiri, di mana-mana, yang menjawab dengan entri yang dipilih: `TMenuPopup` Turbo Vision, yang dijalankan oleh DOS Navigator untuk menawarkan huruf pemacu di atas panel. Ia berjalan seperti kotak dialog: `execute()` memulangkan `MenuItem` yang dipilih, atau None bagi Esc.

![Popup bertajuk "Go to" dengan submenu Recent terbuka di sebelahnya](../../en/widgets/shots/popup-menu.svg)

Entrinya tidak memerlukan arahan: popup menjawab dengan item itu, dan pemanggil bertindak ke atasnya. Item yang menamakan arahan dikelabukan selagi tiada apa-apa dapat menjalankannya.

## Dalam penanda

Entri-entrinya ialah sebuah `SubMenu`, diisytiharkan seperti mana-mana menu; popup itu dibuat dan dijalankan daripada Python:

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

Jalankannya daripada tugasan yang dimulakan oleh pengendali, tidak sekali-kali ditunggu (await) di dalam pengendali, dan baca jawapannya:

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

## Sifat

Semuanya milik pembina: `PopupMenu(menu, x, y, *, ...)`.

| Argumen | Lalai | Maksudnya |
|---|---|---|
| `menu` | `SubMenu` kosong | Entri-entrinya. |
| `x`, `y` | `0`, `0` | Penjuru kiri atas kotak pada skrin; dialihkan kembali ke dalamnya jika tidak muat. |
| `current` | `-1` | Entri yang dipilih apabila ia dibuka; -1 bagi entri pertama yang boleh dipilih. |
| `title`, `footer` | `""` | Kapsyen pada bingkai atas dan bawah kotak. |
| `behind` | `None` | Widget yang sudut pandangnya menentukan sama ada arahan sesuatu entri didayakan. |
| `keys` | `()` | Kekunci yang menutup kotak pada entri yang dipilih; `pressed` menyatakan yang mana, `selected` di mana. |
| `buttons` | `("left",)` | Butang tetikus yang memilih; menu konteks menambah `"right"`. |
| `submenu` | `None` | `(index, current)`: submenu kotak pertama yang dibuka serta-merta, dan entrinya yang dipilih. |
| `hints` | `()` | Apa yang dipaparkan oleh bar kekunci semasa ia terbuka, sebagai pasangan `(label, caption)`. |
| `help_topic` | `""` | Apa yang ditunjukkan oleh F1 apabila entri yang dipilih tidak menamakan topik. |

Selepas ia ditutup, `selected` ialah indeks entri yang dipilih dan `pressed` ialah kekunci daripada `keys` yang menutupnya, atau None. Kotak yang lebih tinggi daripada skrin dipotong mengikut skrin dan menskrol.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Up, Down, Home, End | Bergerak, melangkau garisan pemisah dan berpusing semula |
| PgUp, PgDn | Setinggi kotak, apabila ia menskrol |
| Enter, huruf yang ditandakan | Memilih; submenu dibuka di sebelah entrinya |
| Right, Left | Membuka submenu yang dipilih; menutup kotak teratas |
| Esc | Menutup kotak teratas; yang terakhir menjawab None |
| F1 | Bantuan: `help_topic` entri yang dipilih |

Klik memilih apa yang berada di bawahnya ketika butang dilepaskan; tekanan di luar semua kotak menutup popup.

## Lihat juga

- [`PopupMenu` dalam rujukan pustaka](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
