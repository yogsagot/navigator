<!-- source: 78e589ee2582 -->
# ProgressBar

Bilah yang terisi seiring pekerjaan selesai: `value` dari `total`, digambar dengan karakter pengukur DOS Navigator,
`█` untuk bagian yang sudah selesai dan `▒` untuk sisanya. Panjangnya sesuai yang ditentukan oleh penempatnya;
persentase atau hitungan di sebelahnya Anda tulis sendiri.

![Kotak dialog yang sedang menyalin berkas, bilahnya terisi dua perlima dan 40% di bawahnya](../../en/widgets/shots/progress-bar.svg)

## Dalam markup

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

Ikat `value` dan `total` ke apa pun yang menghitung pekerjaan itu; bilah digambar ulang setiap kali salah satunya
berubah.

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

Pekerjaan yang dilakukan di sebuah thread melaporkan ke field biasa; salinlah ke `value` di event loop (dengan timer,
atau peristiwa yang dikirimkan), tidak pernah dari thread itu sendiri.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `value` | `0` | Sejauh mana pekerjaan sudah berjalan. |
| `total` | `0` | Sampai sejauh mana pekerjaan itu. `0` atau kurang adalah pekerjaan tanpa isi, ditampilkan sebagai selesai. |
| `fraction` | terhitung | Seberapa banyak yang selesai, dari 0 sampai 1. |
| `percent` | terhitung | Persen bulat, dibulatkan ke bawah: 100 hanya ketika selesai. |

| Properti gaya | Bawaan | Artinya |
|---|---|---|
| `chars` | `dos` | Karakternya: `dos` (`█▒`) atau `ascii` (`#.`). |
| Bagian (part) `::done` | gaya widget itu | Bagian yang sudah selesai, agar stylesheet dapat mewarnainya terpisah dari sisanya. |

Tingginya secara bawaan satu baris. Tanpa `tooltip` sendiri, mengistirahatkan mouse di atasnya menampilkan dengan
tepat berapa yang sudah selesai, dari berapa, dan berapa yang tersisa.

## Lihat juga

- [`ProgressBar` di referensi pustaka](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) untuk pekerjaan yang akhirnya tidak dapat diketahui
- [Event loop](../02-event-loop.md) untuk melapor dari sebuah thread
