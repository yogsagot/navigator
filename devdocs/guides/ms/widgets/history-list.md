<!-- source: 712ab3f62a2c -->
# HistoryList

Senarai baris yang ditaip sebelum ini, dilungsurkan di atas baris input oleh butang `▐↓▌` di sebelahnya: `THistory`
dan `THistoryWindow` Turbo Vision. Anda meletakkan butang itu, sebuah `History`; senarai itu, sebuah `HistoryList`,
ialah apa yang dibukanya. Setiap butang yang menamakan `history_id` yang sama berkongsi satu senarai, yang disimpan
dalam pangkalan data antara sesi.

![Kotak dialog "Find" dengan sejarahnya dilungsurkan di atas baris, kursor pada entri kedua](../../en/widgets/shots/history-list.svg)

## Dalam penanda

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

Butang itu diletakkan terus selepas barisnya dan menamakan baris itu melalui `link`. [Field](field.md) ialah kapsyen,
baris dan butang ini dalam satu: `history_id: "find"` pada sebuah medan sudah memadai.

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

`HISTORY` ialah stor yang digunakan oleh setiap butang: `add(id, text)` meletakkan baris di atas (sebuah senarai
menyimpan dua puluh, yang terbaharu dahulu), `entries(id)` membacanya semula, `remove` dan `clear` melupakannya.
Senarai dalam gambar dilungsurkan oleh `History.open()`, seperti yang dilakukan oleh Down dalam baris itu. Ia
merekodkan `on_key` milik baris itu sendiri dahulu, jadi senarai dibuka pada entri kedua, iaitu yang sebelumnya.

Tiada apa lagi yang perlu dilakukan untuk mengingat apa yang ditaip: menerima kotak dialog merekodkan setiap baris yang
mempunyai sejarah, dan membatalkannya tidak merekodkan apa-apa. Panggil `button.record()` untuk melakukannya sendiri.

### Senarai tetap sebagai gantinya

Butang yang diberi `choices` melungsurkan senarai itu sebagai ganti sejarah: senarai yang diserahkan oleh program,
seperti pengguna-pengguna yang boleh diberikan sesebuah fail. Ia tidak merekodkan apa-apa, dibuka pada entri yang
sudah dipegang oleh baris itu, dan menaip akan mencarinya.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Sifat

`History`, butang itu:

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) yang teksnya diingat dan digantikannya. |
| `history_id` | `""` | Senarai yang mana; setiap butang yang menamakan id yang sama berkongsinya. |
| `choices` | `[]` | Senarai tetap untuk dilungsurkan sebagai ganti sejarah, apabila tidak kosong. |

`store` ialah `HistoryStore` yang dibacanya, iaitu `HISTORY` melainkan program menyerahkan yang lain. `HistoryList`
yang dilungsurkannya ialah [ListViewer](list-viewer.md) yang satu lajur lebih lebar daripada baris itu pada setiap
sisi dan setinggi lapan baris, dipotong mengikut kotak dialog.

## Peristiwa dan kekunci

| Kekunci | Fungsinya |
|---|---|
| Down dalam baris, atau klik pada `▐↓▌` | Merekodkan baris itu dan melungsurkan senarai |
| Enter, klik dua kali | Meletakkan entri dalam baris, dipilih sepenuhnya, supaya menaip menggantikannya |
| Esc | Menutup senarai; baris kekal seperti sebelumnya |
| Del | Melupakan entri di bawah kursor (sejarah sahaja) |
| Menaip | Mencari dalam senarai `choices`: entri pertama yang bermula sedemikian |

## Lihat juga

- [`History` dan `HistoryList` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Pangkalan data](../12-database.md)
