<!-- source: 9c2100ae9b4a -->
# Tooltip

Kotak tempat `tooltip` sesuatu widget ditunjukkan: navkit memaparkannya di sebelah penuding apabila tetikus berhenti di atas widget yang mempunyainya, dan mengeluarkannya pada input seterusnya. Shift+F11 menunjukkan petua alat bagi tempat papan kekunci berada, untuk terminal yang tidak melaporkan penuding yang berhenti dan untuk sesiapa yang tidak menggunakan tetikus. Anda memberikan teksnya; aplikasi membuat kotaknya.

![Kotak dialog dengan kotak semak keduanya difokuskan, petua alatnya ditunjukkan di bawahnya](../../en/widgets/shots/tooltip.svg)

## Dalam penanda

`tooltip` ialah sifat setiap widget, jadi ia hanya satu baris di mana-mana widget itu diisytiharkan:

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

Kluster menerima satu petua alat bagi setiap item (`tooltips`); item tanpa petua alat menunjukkan `tooltip` kluster itu sendiri. Widget tanpa petua alat menunjukkan apa yang dikatakan oleh nenek moyang terdekat yang mempunyainya.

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

Gambar itu ialah Shift+F11 yang ditekan pada kotak semak kedua: `app.show_focus_tooltip()` melakukan perkara yang sama dari kod. Widget yang melukis beberapa perkara menjawab mengikut tempat, dengan mengganti (override) `tooltip_at(x, y)`, dan menyatakan di mana papan kekunci berada di antaranya dengan `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Kekunci dalam petua alat

Rentetan biasa ditunjukkan sebagaimana adanya, termasuk tanda tilde, jadi laluan tidak perlu dilepaskan (escape). Untuk membezakan satu kekunci dengan warna `key` petua alat, bina teks itu dengan `with_keys`, yang menjadikannya `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Sifat

| Pada mana-mana widget | Maksudnya |
|---|---|
| `tooltip` | Apa yang ditunjukkan apabila tetikus berhenti di atasnya; `""` untuk tiada. |
| `tooltip_passes` | Sama ada, apabila tiada petua alatnya sendiri, ia membenarkan nenek moyangnya menjawab. `False` pada bar skrol senarai. |
| `tooltip_at(x, y)` | Petua alat pada satu titik dalam koordinatnya sendiri: `tooltip`, melainkan diganti. |
| `tooltip_anchor()` | Tempat papan kekunci berada di dalamnya, untuk Shift+F11: caret, jika tidak sudutnya. |

| Pada aplikasi | Maksudnya |
|---|---|
| `tooltip_delay` | Milisaat penuding berhenti sebelum kotak itu dipaparkan. |
| `show_focus_tooltip()` | Menunjukkan petua alat papan kekunci sekarang; `False` jika tiada. |

Widget `Tooltip` itu sendiri mempunyai `text` (satu baris bagi setiap `\n`) dan `anchor`, sel penuding. Ia meletakkan dirinya satu sel di bawah dan di kanan sauh, atau di kiri atau di atasnya jika ia akan melepasi tepi, dan membalut baris yang lebih lebar daripada skrin. Bahagian `::key`nya mewarnakan kekunci yang dinamakan dalam `Markup`.

## Lihat juga

- [`Tooltip` dalam rujukan pustaka](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), kotak yang hilang dengan sendirinya
- [Widget](widget.md), tempat `tooltip` diisytiharkan
