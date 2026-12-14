<!-- source: f217fd9d443a -->
# WindowStrip

Jendela-jendela sebuah [Desktop](desktop.md) dalam satu baris, menurut nomornya, dengan yang teratas ditandai; klik
pada salah satunya membawanya ke depan, dan roda mouse melangkah melewatinya satu per satu. Navigator menaruhnya di
ujung kanan bilah menunya. Ia tidak menggambar apa pun selama jendelanya kurang dari dua, karena satu jendela tidak
pernah tersembunyi dari pandangan.

![Bilah menu dengan strip jendela di ujung kanannya, di atas tiga jendela](../../en/widgets/shots/window-strip.svg)

## Dalam markup

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

Strip itu ditulis setelah bilah agar ia digambar di atasnya.

## Dalam Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `desktop` | `None` | Desktop yang jendela-jendelanya didaftar. |
| `labels` | `False` | Apakah sebuah chip memuat `short_name()` jendela setelah nomornya. |
| `align` | `"left"` | Ujung lebar mana yang diikuti chip-chipnya: `"left"` atau `"right"`. |

Nama yang terlalu panjang untuk lebarnya dipotong secara merata, sampai tinggal nomornya saja; yang masih tidak muat
dihitung di ujung sebagai `+3`. Tooltip sebuah chip adalah nama lengkap jendelanya dan tombol yang membawanya ke depan.

Bagian (part)-nya untuk stylesheet: `WindowStrip::chip` dan `WindowStrip::number`, masing-masing dengan `:selected`
untuk jendela teratas.

## Peristiwa dan tombol

Ia tidak menerima tombol. Klik pada sebuah chip mengaktifkan jendela itu; roda mouse di atas strip membawa ke depan
nomor berikutnya atau sebelumnya, berputar dari yang terakhir ke yang pertama.

## Lihat juga

- [`WindowStrip` di referensi pustaka](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Jendela dan menu](../10-windows-and-menus.md)
