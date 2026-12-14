<!-- source: 3ba862d1356b -->
# HexLine

Byte-byte dari teks baris lain sebagai pasangan heksadesimal, disunting sebagai heksadesimal: `THexLine` milik DOS
Navigator, yang ditempatkan kotak *Cari* milik penampil di bawah bidang *Cari* di dalamnya. Ia menampilkan dan menyunting teks dari
[InputLine](input-line.md) yang disebutkan oleh `link`-nya; mengetik di salah satunya mengubah keduanya.

![Kotak dialog dengan sebuah baris teks dan, di bawahnya, teks yang sama sebagai byte heksadesimal](../../en/widgets/shots/hex-line.svg)

## Dalam markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Dalam Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` menyimpan byte-bytenya. Byte itu adalah teks dalam `encoding`, tetapi suntingan heksadesimal dapat
menghasilkan byte yang bukan teks dalam encoding itu (`FF` dalam UTF-8): `data` tetap menyimpannya, dan baris teks
menampilkan `U+FFFD` untuk yang tidak dapat didekode. Baca `data`, bukan teksnya, bila byte-lah yang Anda inginkan.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `link` | `None` | `InputLine` yang teksnya ditampilkan di sini; dalam markup, sebuah `id` dari dokumen yang sama. |
| `encoding` | `"utf-8"` | Bentuk teks itu dalam byte. |
| `data` | `b""` | Byte-bytenya, diganti seluruhnya pada setiap suntingan. |
| `cursor` | `0` | Byte tempat kursor berada. |
| `low` | `False` | Apakah kursor berada pada nibble rendah byte itu. |

## Tombol

| Tombol | Fungsinya |
|---|---|
| `0`-`9`, `A`-`F` | Menyetel nibble tinggi, lalu nibble rendah, lalu maju; melewati akhir, byte `00` ditambahkan lebih dulu |
| Left, Right | Maju atau mundur satu nibble |
| Backspace | Menghapus byte sebelumnya (byte di bawah kursor, bila kursor di nibble rendahnya) |
| Delete | Menghapus byte di bawah kursor |
| Up | Kontrol sebelumnya, seperti Shift+Tab |

Tombol lain yang dapat dicetak ditelan. Tab, Enter dan Esc adalah milik kotak dialog. Kedua kursor saling mengikuti,
dan baris tetap kiri ke kanan pada layar yang dicerminkan.

## Lihat juga

- [`HexLine` di referensi pustaka](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
