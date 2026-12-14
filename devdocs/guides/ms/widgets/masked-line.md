<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Baris yang digitnya mempunyai tempat tetap: tarikh, masa, mod fail. Pemisah ialah sebahagian daripada baris itu dan tidak boleh ditaip ganti; hanya digit yang boleh dimasukkan, di tempat untuknya. Di bawahnya ialah sebuah [InputLine](input-line.md), jadi ia duduk di tempat InputLine biasa duduk.

![Dua baris bertopeng dalam kotak dialog: tarikh dan mod fail perlapanan](../../en/widgets/shots/masked-line.svg)

## Dalam penanda

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` ialah bentuknya: `9` ialah tempat untuk satu digit, `A` tempat untuk `a` atau `p` bagi `am`/`pm` masa 12 jam, dan apa-apa yang lain dilukis sebagaimana adanya dan dilangkau. `mask_for("%d-%m-%Y")` (dalam modul yang sama) menerbitkan satu daripada format `strftime`.

## Dalam Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` ialah keseluruhan teks, termasuk pemisah. Baris kosong kekal kosong sehingga satu digit dimasukkan; selepas itu tempat yang kosong ialah ruang, jadi semak `value` sebelum membacanya sebagai tarikh.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `mask` | `""` | Bentuknya: `9` tempat digit, `A` tempat `am`/`pm`, apa-apa yang lain aksara literal. |
| `base` | `10` | Digit yang diterima oleh sesuatu tempat, `0` hingga `base - 1`; lapan untuk mod fail. |
| `page_keys` | `True` | Sama ada PgUp dan PgDn melangkah tempat itu sebanyak sepuluh; jika dimatikan, ia diteruskan ke luar. |
| `value` | `""` | Teksnya, seperti pada [InputLine](input-line.md). |

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Satu digit | Menulis ganti tempat di bawah caret; caret beralih ke tempat seterusnya |
| `a`, `p` | Menetapkan tempat `am`/`pm`, di mana-mana sahaja caret berada |
| Left, Right, Home, End | Bergerak antara tempat |
| Up, Down | Melangkah nombor di bawah caret mengikut nilai tempat itu, dengan bawaan dan lilitan |
| PgUp, PgDn | Melangkah sepuluh kali ganda itu |
| Delete, Backspace | Mengosongkan tempat di bawah caret; Backspace kemudian melangkah ke belakang |
| Alt+Down | Melungsurkan pemilih butangnya, dalam [DateField](date-field.md) atau [TimeField](time-field.md) |

Setiap kekunci lain ditolak, termasuk huruf dan tampalan, kecuali kekunci kotak dialog itu sendiri.

## Lihat juga

- [`MaskedLine` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
