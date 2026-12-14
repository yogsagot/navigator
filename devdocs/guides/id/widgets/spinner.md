<!-- source: b45439e2b546 -->
# Spinner

Satu sel yang berputar selama pekerjaan berlangsung: untuk pekerjaan yang akhirnya tidak dapat diperkirakan, agar
kotak yang bertuliskan *Membaca berkas* tidak tampak seperti program yang macet. Ia bergerak dengan sendirinya,
setiap `interval` milidetik, selama ia berada di layar.

![Kotak yang sedang membaca berkas, spinner berputar di samping pesannya](../../en/widgets/shots/spinner.svg)

## Dalam markup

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

Ia mulai berputar ketika dipasang (mount) dan berhenti ketika dilepas: tidak ada yang perlu dimulai atau dihentikan
secara manual. Setel `interval` ke `0` untuk membuatnya diam, atau sembunyikan (`visible`) setelah pekerjaan selesai.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `interval` | `100` | Milidetik di antara frame; `0` atau kurang membuatnya diam. |
| `frame` | `0` | Frame mana yang sedang tampil; ia terus bertambah, dan sel menampilkannya modulo panjang set. |

| Properti gaya | Bawaan | Artinya |
|---|---|---|
| `frames` | `auto` | Karakter yang diputarnya: `auto` dan `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) atau `ascii`. |

Nilai-nilainya sendiri diberikan setelah objek dibuat (`spinner.interval = 0`), bukan diteruskan sebagai argumen
kata kunci.

## Lihat juga

- [`Spinner` di referensi pustaka](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) untuk pekerjaan yang panjangnya diketahui
- [Timer](timer.md), yang berjalan pada jam yang sama
