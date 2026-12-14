<!-- source: 9c2100ae9b4a -->
# Tooltip

Kotak tempat `tooltip` milik sebuah widget ditampilkan: navkit memunculkannya di samping penunjuk ketika mouse diam di
atas widget yang memilikinya, dan menyingkirkannya pada masukan berikutnya. Shift+F11 menampilkan tooltip dari tempat
papan ketik berada, untuk terminal yang tidak melaporkan penunjuk yang diam dan bagi siapa pun yang tidak meraih mouse.
Anda memberikan teksnya; aplikasi yang membuat kotaknya.

![Kotak dialog dengan kotak centang keduanya difokuskan, tooltip-nya tampil di bawahnya](../../en/widgets/shots/tooltip.svg)

## Dalam markup

`tooltip` adalah properti setiap widget, sehingga cukup satu baris di mana pun widget dideklarasikan:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Sebuah cluster menerima satu tooltip per item (`tooltips`); item tanpa tooltip menampilkan `tooltip` milik cluster
itu sendiri. Widget tanpa tooltip menampilkan tooltip dari leluhur terdekat yang memilikinya.

## Dalam Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Gambar di atas adalah Shift+F11 yang ditekan pada kotak centang kedua: `app.show_focus_tooltip()` melakukan hal yang
sama dari kode. Widget yang menggambar beberapa hal menjawab menurut tempat, dengan menimpa (override)
`tooltip_at(x, y)`, dan menyatakan di mana papan ketik berada di antaranya dengan `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tombol dalam tooltip

String biasa ditampilkan apa adanya, lengkap dengan tilde, sehingga sebuah path tidak pernah perlu di-escape. Untuk
menonjolkan sebuah tombol dengan warna `key` milik tooltip, bangun teksnya dengan `with_keys`, yang menjadikannya
`Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Properti

| Pada widget apa pun | Artinya |
|---|---|
| `tooltip` | Yang ditampilkan ketika mouse diam di atasnya; `""` berarti tidak ada. |
| `tooltip_passes` | Apakah, bila tidak punya tooltip sendiri, ia membiarkan leluhurnya menjawab. `False` pada bilah gulir sebuah daftar. |
| `tooltip_at(x, y)` | Tooltip pada satu titik dalam koordinatnya sendiri: `tooltip`, kecuali ditimpa. |
| `tooltip_anchor()` | Di mana papan ketik berada di dalamnya, untuk Shift+F11: caret, atau jika tidak ada, sudutnya. |

| Pada aplikasi | Artinya |
|---|---|
| `tooltip_delay` | Milidetik penunjuk harus diam sebelum kotak tampil. |
| `show_focus_tooltip()` | Menampilkan tooltip papan ketik sekarang; `False` bila tidak ada. |

Widget `Tooltip` sendiri memiliki `text` (satu baris per `\n`) dan `anchor`, sel penunjuk. Ia menempatkan dirinya satu
sel di bawah dan di kanan jangkar itu, atau di kiri atau di atasnya bila ia akan melewati tepi layar, dan membungkus
baris yang lebih lebar daripada layar. Bagian (part) `::key` miliknya mewarnai tombol-tombol yang disebut dalam
`Markup`.

## Lihat juga

- [`Tooltip` di referensi pustaka](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), kotak yang hilang sendiri
- [Widget](widget.md), tempat `tooltip` dideklarasikan
