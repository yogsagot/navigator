<!-- source: bb334b16b18d -->
# Control

Asas bagi semua yang boleh menerima papan kekunci dalam kotak dialog: paparan boleh fokus Turbo Vision. Sebuah `Control` ialah [Widget](widget.md) yang menerima fokus melainkan ia dilumpuhkan, menyahut huruf `~X~`nya, dan menerima sifat yang diisytiharkannya sebagai argumen kata kunci pembina. Buat subkelasnya untuk kawalan yang tiada dalam pustaka.

![Kotak dialog dengan pelangkah kuantiti yang dibina atas Control, dan butang OK](../../en/widgets/shots/control.svg)

## Dalam penanda

Separuh penanda sesebuah kawalan mengisytiharkan apa yang dipegangnya; cara ia melukis dan apa yang dilakukan oleh kekunci ialah urusan separuh tulisan tangan (`stepper.py` di sebelah `stepper.nml`):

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

Apabila diletakkan dalam kotak dialog, ia sama seperti mana-mana kawalan: `Stepper:` dengan `text: "~Q~uantity"`, `value: 3`, dan susunan Tab kotak dialog, hurufnya serta `disabled` terus berfungsi.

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

`take_declared` yang membolehkan `Stepper(value=3)` berfungsi: setiap nilai reaktif yang diisytiharkan oleh kelas ialah satu kata kunci. Kawalan pertama kotak dialog menerima papan kekunci, maka gambar menunjukkan pelangkah itu berfokus.

Helaian gaya menggayakannya melalui nama kelasnya, bahagian dan keadaannya (pemboleh ubah tema sendiri mengekalkannya dalam rupa kotak dialog):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Apa yang ditambahnya kepada Widget

| Nama | Maksudnya |
|---|---|
| `accepts_focus` | Atribut kelas: sama ada ia akan menerima papan kekunci jika didayakan. `False` bagi [Label](label.md). |
| `disabled` | Mengeluarkannya daripada susunan Tab dan mengelabukannya; `inert` benar selagi ia atau salah satu leluhurnya dilumpuhkan. |
| `can_focus` | Diikat kepada `accepts_focus and not inert`: bacalah, jangan umpukkan. |
| `key` | Apa yang disuntingnya, mengikut nama, untuk halaman yang mengisi dan mengumpul kawalannya melaluinya. |
| `shortcut` | Nilai terkira: huruf `~letter~` daripada `text`nya, huruf kecil, atau `""`. |
| `shortcut_match(letter)` | Sama ada huruf itu sampai kepadanya sekarang. |
| `activate(letter)` | Apa yang dilakukan oleh huruf itu: memfokus, melainkan subkelas menentukan lebih (butang ditekan). |
| `on_mouse_click` | Memfokus pada tekanan kiri dan tidak menuntut apa-apa: panggil ia dahulu daripada override. |

`parse_shortcut("~O~K")` memberikan `("OK", 0, "o")`; `shortcut_runs` dan `draw_caption` melukis kapsyen dengan hurufnya diserlahkan dalam satu panggilan.

## Lihat juga

- [`Control` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kawalan di sebalik kotak semak dan butang radio
- [Widget](widget.md), dan [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
