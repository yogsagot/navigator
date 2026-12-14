<!-- source: 712ab3f62a2c -->
# HistoryList

Daftar baris-baris yang diketik sebelumnya, diturunkan di atas baris masukan oleh tombol `▐↓▌` di sampingnya:
`THistory` dan `THistoryWindow` dari Turbo Vision. Anda menempatkan tombolnya, sebuah `History`; daftarnya, sebuah
`HistoryList`, adalah apa yang dibukanya. Setiap tombol yang menamai `history_id` yang sama berbagi satu daftar, yang
disimpan dalam basis data di antara sesi.

![Kotak dialog "Find" dengan riwayatnya diturunkan di atas baris, kursor pada entri kedua](../../en/widgets/shots/history-list.svg)

## Dalam markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Tombol ditempatkan langsung setelah barisnya dan menamai baris itu dengan `link`. Sebuah [Field](field.md) adalah
keterangan, baris dan tombol ini menjadi satu: `history_id: "find"` pada sebuah field sudah cukup.

## Dalam Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` adalah penyimpanan yang dipakai setiap tombol: `add(id, text)` menaruh baris di paling atas (sebuah daftar
menyimpan dua puluh, yang terbaru lebih dulu), `entries(id)` membaca satu daftar kembali, `remove` dan `clear`
melupakan. Daftar di gambar diturunkan oleh `History.open()`, seperti yang dilakukan Down di baris itu. Ia mencatat
baris itu sendiri lewat `on_key` lebih dulu, sehingga daftar terbuka pada entri kedua, yaitu yang sebelumnya.

Tidak ada lagi yang perlu dilakukan untuk mengingat apa yang diketik: menerima kotak dialog mencatat setiap baris
yang memiliki riwayat, dan membatalkannya tidak mencatat apa pun. Panggil `button.record()` untuk melakukannya
sendiri.

### Daftar tetap sebagai gantinya

Tombol yang diberi `choices` menurunkan pilihan itu sebagai ganti riwayat: daftar yang diserahkan program, misalnya
para pengguna yang dapat menjadi pemilik sebuah berkas. Tombol ini tidak mencatat apa pun, membuka daftar pada entri
yang sudah dimuat baris itu, dan mengetik akan mencari di dalamnya.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Properti

`History`, tombolnya:

| Properti | Bawaan | Artinya |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) yang teksnya diingat dan digantinya. |
| `history_id` | `""` | Daftar yang mana; setiap tombol yang menamai id yang sama berbagi daftar itu. |
| `choices` | `[]` | Daftar tetap yang diturunkan sebagai ganti riwayat, bila tidak kosong. |

`store` adalah `HistoryStore` yang dibacanya, yaitu `HISTORY` kecuali program menyerahkan yang lain. `HistoryList`
yang diturunkannya adalah [ListViewer](list-viewer.md) yang satu kolom lebih lebar daripada baris itu di setiap sisi
dan setinggi delapan baris, dipotong pada batas kotak dialog.

## Peristiwa dan tombol

| Tombol | Fungsinya |
|---|---|
| Down di baris itu, atau klik pada `▐↓▌` | Mencatat baris itu dan menurunkan daftar |
| Enter, klik ganda | Menaruh entri di baris itu, terpilih seluruhnya, sehingga mengetik akan menggantinya |
| Esc | Menutup daftar; baris tetap seperti semula |
| Del | Melupakan entri di bawah kursor (hanya untuk riwayat) |
| Mengetik | Mencari di daftar `choices`: entri pertama yang diawali demikian |

## Lihat juga

- [`History` dan `HistoryList` di referensi pustaka](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Basis data](../12-database.md)
