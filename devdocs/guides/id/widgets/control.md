<!-- source: bb334b16b18d -->
# Control

Dasar dari segala sesuatu yang dapat menerima keyboard di dalam kotak dialog: view yang dapat difokuskan milik Turbo
Vision. Sebuah `Control` adalah [Widget](widget.md) yang menerima fokus kecuali jika dinonaktifkan, menanggapi huruf
`~X~`-nya, dan menerima properti yang dideklarasikannya sebagai argumen kata kunci konstruktor. Buatlah subkelasnya
untuk kontrol yang tidak dimiliki pustaka.

![Kotak dialog dengan pengatur jumlah yang dibangun di atas Control, dan tombol OK](../../en/widgets/shots/control.svg)

## Dalam markup

Bagian markup sebuah kontrol mendeklarasikan apa yang dipegangnya; cara menggambarnya dan fungsi tombol-tombolnya
adalah urusan bagian yang ditulis tangan (`stepper.py` di samping `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Ditempatkan dalam kotak dialog, ia sama seperti kontrol lain: `Stepper:` dengan `text: "~Q~uantity"`, `value: 3`,
dan urutan Tab kotak dialog, hurufnya, serta `disabled` langsung berfungsi.

## Dalam Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` itulah yang membuat `Stepper(value=3)` berfungsi: setiap nilai reaktif yang dideklarasikan kelas
menjadi argumen kata kunci. Kontrol pertama kotak dialog menerima keyboard, sehingga gambar menampilkan pengatur
jumlah dalam keadaan terfokus.

Sebuah stylesheet menatanya berdasarkan nama kelasnya, bagian (part) dan keadaannya (variabel tema itu sendiri
menjaganya tetap bergaya kotak dialog):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Yang ditambahkannya pada Widget

| Nama | Artinya |
|---|---|
| `accepts_focus` | Atribut kelas: apakah ia akan menerima keyboard jika diaktifkan. `False` untuk [Label](label.md). |
| `disabled` | Mengeluarkannya dari urutan Tab dan membuatnya kelabu; `inert` bernilai benar selama ia atau salah satu leluhurnya dinonaktifkan. |
| `can_focus` | Diikat pada `accepts_focus and not inert`: bacalah, jangan memberinya nilai. |
| `key` | Apa yang disuntingnya, berdasarkan nama, untuk halaman yang mengisi dan mengumpulkan kontrol-kontrolnya dengan nama itu. |
| `shortcut` | Terhitung: `~huruf~` dari `text`-nya, dalam huruf kecil, atau `""`. |
| `shortcut_match(letter)` | Apakah huruf itu sampai kepadanya sekarang. |
| `activate(letter)` | Apa yang dilakukan huruf itu: memfokuskan, kecuali jika subkelas menentukan lebih (tombol akan ditekan). |
| `on_mouse_click` | Memfokuskan pada tekanan kiri, dan tidak mengklaim apa pun: panggil lebih dulu dari override. |

`parse_shortcut("~O~K")` menghasilkan `("OK", 0, "o")`; `shortcut_runs` dan `draw_caption` menggambar keterangan
dengan hurufnya disorot dalam satu panggilan.

## Lihat juga

- [`Control` di referensi pustaka](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrol di balik kotak centang dan tombol radio
- [Widget](widget.md), dan [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
