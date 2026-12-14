<!-- source: c7cb46934b2d -->
# Widget

Kelas dasar navkit, yang menjadi dasar segala sesuatu di layar: sebuah persegi panjang di dalam induknya, dengan
anak-anak, gaya dari stylesheet, dan sebuah `render` yang menggambarnya. Widget buatan Anda sendiri adalah subkelas
yang mendeklarasikan keadaannya sebagai field `reactive` dan menggambarnya; apa pun yang mengubah salah satunya akan
menggambarnya ulang.

![Tiga pengukur tingkat yang digambar oleh widget buatan sendiri: CPU, Memory dan Disk](../../en/widgets/shots/widget.svg)

## Dalam markup

Dokumen yang root-nya tidak memiliki kelas dasar, `Name:`, diturunkan dari `Widget`. Markup membangun widget dari
widget-widget lain; widget yang menggambar dirinya sendiri melakukannya di `render` pada bagian yang ditulis tangan.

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

## Dalam Python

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

Subkelas `Widget` biasa hanya menerima argumen kata kunci kelas dasar (geometri, `parent`, `inline_style`): field
reaktifnya sendiri diberi nilai setelah ia dibuat. Komponen markup, dan sebuah [Control](control.md), juga menerima
field-nya sendiri sebagai argumen kata kunci. `Widget` biasa menata anak-anaknya ke ukurannya sendiri kecuali bila
satu sisi diikat: `pin_rect` mengikat keempatnya.

Stylesheet memberi gaya pada kelas baru itu menurut namanya, dan pada bagian (part)-nya setelah `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Teks digambar dengan `draw_text` atau `draw_runs`, tidak pernah sel demi sel, agar bahasa Ibrani dan Arab tampil
dalam urutan yang benar.

## Yang dipakai oleh subkelas

| Nama | Artinya |
|---|---|
| `x`, `y`, `width`, `height` | Tempatnya di dalam induk. Ikatlah (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) untuk mempertahankannya. |
| `visible` | Apakah ia dan anak-anaknya digambar dan dapat dijangkau. |
| `can_focus` | Apakah ia mengambil papan ketik; `focus()` memberikannya. |
| `tooltip` | Yang ditampilkan ketika mouse diam di atasnya; `tooltip_at(x, y)` untuk widget yang menggambar beberapa hal. |
| `inline_style`, `merge_style()` | Deklarasinya sendiri, di atas deklarasi stylesheet. `style` dihitung dari keduanya. |
| `parts`, `part_style(name, **states)` | Potongan-potongan yang digambarnya dengan tampilan tersendiri, dan tampilan masing-masing dalam suatu keadaan. |
| `default_height` | Tingginya bila tidak ada yang diberikan. |
| `render(surface)` | Menggambarnya, dalam koordinatnya sendiri. |
| `mounted()`, `unmounting()` | Saat ia bergabung ke pohon yang hidup dan saat meninggalkannya: efek dan timer dimulai dan dihentikan di sini. |
| `on_key`, `on_mouse_click`, `on_<event>` | Handler, semuanya `async`; `True` berarti sudah ditangani. |
| `keys` | Tabel tombol, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Anak-anaknya. |
| `emit(event)` | Memancarkan peristiwa kepadanya dan kepada leluhurnya. |

## Lihat juga

- [`Widget` di referensi pustaka](../../../reference/navkit/widget.md#widget)
- [Control](control.md), dasar dari segala sesuatu yang dapat difokuskan dalam kotak dialog
- [Widget dari Python](../11-widgets-from-python.md) dan [Stylesheet](../06-stylesheets.md)
