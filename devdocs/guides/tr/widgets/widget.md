<!-- source: c7cb46934b2d -->
# Widget

navkit'in temel sınıfı; ekrandaki her şey odur: üst öğesi içinde bir dikdörtgen, alt öğeleri, stil sayfasından gelen bir stili ve onu çizen bir `render`'ı vardır. Kendinize ait bir widget, durumunu `reactive` alanlar olarak bildiren ve onları çizen bir alt sınıftır; bunlardan birini değiştiren her şey onu yeniden çizer.

![Kendilerine ait bir widget'ın çizdiği üç düzey göstergesi: CPU, Memory ve Disk](../../en/widgets/shots/widget.svg)

## İşaretleme dilinde

Kökünün temeli olmayan (`Name:`) bir belge `Widget`'tan türer. İşaretleme bir widget'ı başkalarından kurar; kendini çizen bir widget bunu elle yazılmış yarısının `render`'ında yapar.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Python'da

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Düz bir `Widget` alt sınıfı yalnızca temel sınıfın anahtar sözcüklerini (geometri, `parent`, `inline_style`) alır: kendi reaktif alanları o yapıldıktan sonra atanır. Bir işaretleme bileşeni ve bir [Control](control.md) kendi alanlarını da anahtar sözcük olarak alır. Düz bir `Widget`, bir kenarı bağlı olmadıkça alt öğelerini kendi boyutuna yerleştirir: `pin_rect` dördünü de bağlar.

Bir stil sayfası yeni sınıfı adıyla, parçalarını da `::`'den sonra biçemler:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Metin bir seferde bir hücre olarak değil, `draw_text` ya da `draw_runs` ile çizilir; böylece İbranice ve Arapça doğru sırayla çıkar.

## Alt sınıfın kullandıkları

| Ad | Nedir |
|---|---|
| `x`, `y`, `width`, `height` | Üst öğesindeki yeri. Korumak için onları bağlayın (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Kendisinin ve alt öğelerinin çizilip erişilip erişilmediği. |
| `can_focus` | Klavyeyi alıp almadığı; `focus()` klavyeyi ona verir. |
| `tooltip` | Fare üzerinde beklediğinde gösterilen; birkaç şey çizen bir widget için `tooltip_at(x, y)`. |
| `inline_style`, `merge_style()` | Stil sayfasınınkilerin üzerinde, kendi bildirimleri. `style` ikisinden hesaplanır. |
| `parts`, `part_style(name, **states)` | Kendine ait görünümlerle çizdiği parçalar ve her birinin bir durumda nasıl göründüğü. |
| `default_height` | Hiçbiri verilmediğinde yüksekliği. |
| `render(surface)` | Onu kendi koordinatlarında çizer. |
| `mounted()`, `unmounting()` | Canlı bir ağaca katıldığı ve ondan ayrıldığı an: efektler ve zamanlayıcılar burada başlar ve durur. |
| `on_key`, `on_mouse_click`, `on_<event>` | İşleyiciler, hepsi `async`; `True` işlendi demektir. |
| `keys` | Bir tuş tablosu, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Alt öğeleri. |
| `emit(event)` | Bir olayı ona ve atalarına yayar. |

## Ayrıca bakınız

- [`Widget`, kütüphane başvurusunda](../../../reference/navkit/widget.md#widget)
- [Control](control.md), bir iletişim kutusunun odaklayabildiği her şeyin temeli
- [Python'dan widget'lar](../11-widgets-from-python.md) ve [Stil sayfaları](../06-stylesheets.md)
