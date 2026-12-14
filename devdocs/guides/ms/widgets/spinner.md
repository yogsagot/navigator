<!-- source: b45439e2b546 -->
# Spinner

Satu sel yang berputar selagi kerja berjalan: untuk kerja yang tidak dapat diketahui bila berakhirnya, supaya kotak yang menyatakan *Membaca fail* tidak kelihatan seperti program yang tergantung. Ia bergerak dengan sendirinya, setiap `interval` milisaat, selagi ia berada pada skrin.

![Kotak yang sedang membaca fail, spinner berputar di sebelah mesejnya](../../en/widgets/shots/spinner.svg)

## Dalam penanda

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Dalam Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Ia mula berputar apabila dipasang (mounted) dan berhenti apabila dikeluarkan: tiada apa-apa yang perlu dimulakan atau dihentikan secara manual. Tetapkan `interval` kepada `0` untuk memegunkannya, atau sembunyikannya (`visible`) sebaik sahaja kerja selesai.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `interval` | `100` | Milisaat antara bingkai; `0` atau kurang memegunkannya. |
| `frame` | `0` | Bingkai yang sedang ditunjukkan; ia terus meningkat selama-lamanya, dan sel menunjukkannya modulo panjang set. |

| Sifat gaya | Lalai | Maksudnya |
|---|---|---|
| `frames` | `auto` | Aksara yang dilaluinya semasa berputar: `auto` dan `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) atau `ascii`. |

Nilainya sendiri diumpukkan selepas pembinaan (`spinner.interval = 0`), bukan dihantar sebagai kata kunci.

## Lihat juga

- [`Spinner` dalam rujukan pustaka](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) untuk kerja yang diketahui panjangnya
- [Timer](timer.md), yang berjalan pada jam yang sama
