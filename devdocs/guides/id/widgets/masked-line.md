<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Baris yang digit-digitnya memiliki tempat tetap: tanggal, waktu, mode berkas. Pemisahnya adalah bagian dari baris dan
tidak dapat ditimpa ketikan; hanya digit yang dapat masuk, di tempat untuk digit. Di bawahnya adalah sebuah
[InputLine](input-line.md), sehingga ia ditempatkan di mana InputLine akan ditempatkan.

![Dua baris bermasker dalam kotak dialog: sebuah tanggal dan mode berkas oktal](../../en/widgets/shots/masked-line.svg)

## Dalam markup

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

`mask` adalah bentuknya: `9` adalah tempat untuk satu digit, `A` tempat untuk `a` atau `p` dari `am`/`pm` pada waktu
12 jam, dan apa pun yang lain digambar apa adanya dan dilompati. `mask_for("%d-%m-%Y")` (di modul yang sama)
menurunkan sebuah masker dari format `strftime`.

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

`value` adalah seluruh teks, termasuk pemisahnya. Baris yang kosong tetap kosong sampai sebuah digit masuk; setelah
itu tempat yang belum terisi berupa spasi, jadi periksalah `value` sebelum membacanya sebagai tanggal.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `mask` | `""` | Bentuknya: `9` tempat digit, `A` tempat `am`/`pm`, apa pun yang lain sebuah literal. |
| `base` | `10` | Digit yang diterima satu tempat, `0` sampai `base - 1`; delapan untuk mode berkas. |
| `page_keys` | `True` | Apakah PgUp dan PgDn mengubah tempat itu sebanyak sepuluh; bila mati, keduanya diteruskan ke luar. |
| `value` | `""` | Teksnya, seperti pada [InputLine](input-line.md). |

## Tombol

| Tombol | Fungsinya |
|---|---|
| Sebuah digit | Menimpa tempat di bawah caret; caret berlanjut ke tempat berikutnya |
| `a`, `p` | Mengisi tempat `am`/`pm`, di mana pun caret berada |
| Left, Right, Home, End | Berpindah antar-tempat |
| Up, Down | Mengubah angka di bawah caret sebesar nilai tempatnya, dengan simpanan dan putaran |
| PgUp, PgDn | Mengubah sepuluh kali sebanyak itu |
| Delete, Backspace | Mengosongkan tempat di bawah caret; Backspace lalu mundur satu tempat |
| Alt+Down | Menurunkan pemilih milik tombolnya, dalam [DateField](date-field.md) atau [TimeField](time-field.md) |

Setiap tombol lain ditolak, termasuk huruf dan tempelan, kecuali tombol milik kotak dialog sendiri.

## Lihat juga

- [`MaskedLine` di referensi pustaka](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
