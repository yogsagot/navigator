<!-- source: f217fd9d443a -->
# WindowStrip

Bir [Desktop](desktop.md)'un pencereleri tek satırda, numaralarıyla; en üstteki imli. Birine tıklamak onu öne getirir, fare tekerleği aralarında adım adım dolaşır. Navigator onu menü çubuğunun sağ ucuna koyar. İkiden az pencere varken hiçbir şey çizmez, çünkü tek bir pencere hiçbir zaman gözden kaybolmaz.

![Üç pencerenin üzerinde, sağ ucunda pencere şeridi olan bir menü çubuğu](../../en/widgets/shots/window-strip.svg)

## İşaretleme dilinde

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

Şerit, üzerine çizilsin diye çubuktan sonra gelir.

## Python'da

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

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `desktop` | `None` | Pencereleri listelenen masaüstü. |
| `labels` | `False` | Bir çipin numarasından sonra pencerenin `short_name()` değerini taşıyıp taşımadığı. |
| `align` | `"left"` | Çiplerin genişliğinin hangi ucuna dayandığı: `"left"` ya da `"right"`. |

Genişliğe sığmayacak kadar uzun adlar, yalnızca numaralar kalana dek eşit olarak kısaltılır; yine de sığmayan, sonda `+3` gibi sayılır. Bir çipin araç ipucu, penceresinin tam adı ve onu öne getiren tuştur.

Stil sayfası için parçaları: `WindowStrip::chip` ve `WindowStrip::number`; her biri en üstteki pencere için `:selected` ile.

## Olaylar ve tuşlar

Hiç tuş almaz. Bir çipe tıklamak o pencereyi etkinleştirir; şeridin üzerinde fare tekerleği sonraki ya da önceki numarayı öne getirir, sonuncudan ilkine dönerek.

## Ayrıca bakınız

- [`WindowStrip`, kütüphane başvurusunda](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
