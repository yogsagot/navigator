<!-- source: c7cb46934b2d -->
# Widget

Kelas asas navkit, iaitu apa sahaja yang ada pada skrin: satu segi empat tepat dalam induknya, dengan anak-anak, gaya daripada helaian gaya, dan `render` yang melukisnya. Widget anda sendiri ialah subkelas yang mengisytiharkan keadaannya sebagai medan `reactive` dan melukisnya; apa sahaja yang mengubah salah satu medan itu melukisnya semula.

![Tiga meter aras yang dilukis oleh widget sendiri: CPU, Memory dan Disk](../../en/widgets/shots/widget.svg)

## Dalam penanda

Dokumen yang akarnya tiada kelas asas, `Name:`, diterbitkan daripada `Widget`. Penanda membina widget daripada widget lain; widget yang melukis dirinya sendiri berbuat demikian dalam `render` separuh tulisan tangannya.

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

Subkelas `Widget` biasa hanya menerima argumen kata kunci kelas asas (geometri, `parent`, `inline_style`): medan reaktifnya sendiri diberikan nilai selepas ia dibuat. Komponen penanda, dan [Control](control.md), menerima medan mereka sebagai argumen kata kunci juga. `Widget` biasa menyusun anak-anaknya mengikut saiznya sendiri melainkan satu sisi diikat: `pin_rect` mengikat keempat-empatnya.

Helaian gaya menggayakan kelas baharu itu mengikut namanya, dan bahagiannya selepas `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Teks dilukis dengan `draw_text` atau `draw_runs`, tidak sekali-kali satu sel pada satu masa, supaya bahasa Ibrani dan Arab keluar mengikut susunan yang betul.

## Apa yang digunakan oleh subkelas

| Nama | Maksudnya |
|---|---|
| `x`, `y`, `width`, `height` | Tempatnya dalam induk. Ikatnya (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) untuk mengekalkannya. |
| `visible` | Sama ada ia dan anak-anaknya dilukis dan dapat dicapai. |
| `can_focus` | Sama ada ia mengambil papan kekunci; `focus()` memberikannya. |
| `tooltip` | Apa yang ditunjukkan apabila tetikus berhenti di atasnya; `tooltip_at(x, y)` untuk widget yang melukis beberapa perkara. |
| `inline_style`, `merge_style()` | Pengisytiharannya sendiri, di atas pengisytiharan helaian gaya. `style` dikira daripada kedua-duanya. |
| `parts`, `part_style(name, **states)` | Bahagian yang dilukisnya dengan rupa tersendiri, dan rupa setiap satu dalam sesuatu keadaan. |
| `default_height` | Tingginya apabila tiada yang diberikan. |
| `render(surface)` | Melukisnya, dalam koordinatnya sendiri. |
| `mounted()`, `unmounting()` | Apabila ia menyertai pepohon yang hidup dan meninggalkannya: kesan dan pemasa bermula dan berhenti di sini. |
| `on_key`, `on_mouse_click`, `on_<event>` | Pengendali, semuanya `async`; `True` bermaksud sudah dikendalikan. |
| `keys` | Jadual kekunci, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Anak-anaknya. |
| `emit(event)` | Membangkitkan peristiwa kepadanya dan nenek moyangnya. |

## Lihat juga

- [`Widget` dalam rujukan pustaka](../../../reference/navkit/widget.md#widget)
- [Control](control.md), kelas asas bagi segala yang boleh difokuskan dalam kotak dialog
- [Widget dari Python](../11-widgets-from-python.md) dan [Helaian gaya](../06-stylesheets.md)
