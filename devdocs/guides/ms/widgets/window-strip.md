<!-- source: f217fd9d443a -->
# WindowStrip

Tetingkap sebuah [Desktop](desktop.md) pada satu baris, mengikut nombor, dengan yang teratas ditandakan; klik pada salah satunya membawanya ke hadapan dan roda tetikus melangkah melaluinya. Navigator meletakkannya di hujung kanan bar menunya. Ia tidak melukis apa-apa selagi terdapat kurang daripada dua tetingkap, kerana satu tetingkap tidak pernah terlindung daripada pandangan.

![Bar menu dengan jalur tetingkap di hujung kanannya, di atas tiga tetingkap](../../en/widgets/shots/window-strip.svg)

## Dalam penanda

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

Jalur itu datang selepas bar supaya ia dilukis di atasnya.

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

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `desktop` | `None` | Desktop yang tetingkapnya disenaraikan. |
| `labels` | `False` | Sama ada cip (chip) membawa `short_name()` tetingkap selepas nombornya. |
| `align` | `"left"` | Hujung lebarnya yang dipegang oleh cip: `"left"` atau `"right"`. |

Nama yang terlalu panjang untuk lebarnya dipotong sama rata, sehingga tinggal nombornya sahaja; apa yang masih tidak muat dikira di hujung sebagai `+3`. Petua alat sesuatu cip ialah nama penuh tetingkapnya dan kekunci yang membawanya ke hadapan.

Bahagiannya untuk helaian gaya: `WindowStrip::chip` dan `WindowStrip::number`, masing-masing dengan `:selected` untuk tetingkap teratas.

## Peristiwa dan kekunci

Ia tidak menerima kekunci. Klik pada cip mengaktifkan tetingkap itu; roda tetikus di atas jalur membawa ke hadapan nombor seterusnya atau sebelumnya, berpusing dari yang terakhir kembali ke yang pertama.

## Lihat juga

- [`WindowStrip` dalam rujukan pustaka](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
