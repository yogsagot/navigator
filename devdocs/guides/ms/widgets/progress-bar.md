<!-- source: 78e589ee2582 -->
# ProgressBar

Bar yang terisi apabila kerja disiapkan: `value` daripada `total`, dilukis dengan aksara tolok DOS Navigator, `█` untuk bahagian yang siap dan `▒` untuk selebihnya. Panjangnya mengikut apa yang dinyatakan oleh sesiapa yang meletakkannya; peratusan atau kiraan di sebelahnya terpulang kepada anda untuk ditulis.

![Kotak dialog yang menyalin fail, barnya terisi dua perlima dan 40% di bawahnya](../../en/widgets/shots/progress-bar.svg)

## Dalam penanda

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Ikat `value` dan `total` kepada apa sahaja yang mengira kerja itu; bar dilukis semula setiap kali salah satunya berubah.

## Dalam Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Kerja yang dilakukan pada thread melaporkan ke dalam medan biasa; salin medan itu ke dalam `value` pada gelung (pemasa, atau peristiwa yang dihantar), tidak sekali-kali dari thread itu sendiri.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `value` | `0` | Sejauh mana kerja telah berjalan. |
| `total` | `0` | Sejauh mana ia akan pergi. `0` atau kurang ialah kerja yang tiada isi, ditunjukkan sebagai siap. |
| `fraction` | terkira | Berapa banyak yang siap, dari 0 hingga 1. |
| `percent` | terkira | Peratus penuh, dibundarkan ke bawah: 100 hanya apabila selesai. |

| Sifat gaya | Lalai | Maksudnya |
|---|---|---|
| `chars` | `dos` | Aksaranya: `dos` (`█▒`) atau `ascii` (`#.`). |
| Bahagian `::done` | gaya widget itu | Bahagian yang siap, supaya helaian gaya dapat mewarnakannya berasingan daripada selebihnya. |

Tingginya lalai satu baris. Tanpa `tooltip`nya sendiri, meletakkan tetikus di atasnya menunjukkan dengan tepat berapa banyak yang siap, daripada berapa banyak, dan berapa yang tinggal.

## Lihat juga

- [`ProgressBar` dalam rujukan pustaka](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) untuk kerja yang penghujungnya tidak dapat diketahui
- [Gelung peristiwa](../02-event-loop.md) untuk melaporkan dari thread
