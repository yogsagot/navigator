<!-- source: 3ba862d1356b -->
# HexLine

Bait-bait teks baris lain sebagai pasangan hex, disunting sebagai hex: `THexLine` DOS Navigator, yang diletakkan oleh kotak *Cari* pemapar di bawah medan *Cari*. Ia menunjukkan dan menyunting teks [InputLine](input-line.md) yang dinamakan oleh `link` miliknya; menaip pada mana-mana satu mengubah kedua-duanya.

![Kotak dialog dengan baris teks dan, di bawahnya, teks yang sama sebagai bait hex](../../en/widgets/shots/hex-line.svg)

## Dalam penanda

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

`data` memegang bait-bait itu. Ia ialah teks dalam `encoding`, tetapi suntingan hex boleh menghasilkan bait yang bukan teks dalam pengekodan itu (`FF` dalam UTF-8): `data` menyimpannya, dan baris teks menunjukkan `U+FFFD` bagi apa yang tidak dapat dinyahkod. Baca `data`, bukan teksnya, apabila bait-bait itu yang anda mahukan.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `link` | `None` | `InputLine` yang teksnya ditunjukkan oleh baris ini; dalam penanda, sebuah `id` daripada dokumen yang sama. |
| `encoding` | `"utf-8"` | Bentuk teks itu dalam bait. |
| `data` | `b""` | Bait-bait itu, diganti seluruhnya pada setiap suntingan. |
| `cursor` | `0` | Bait tempat kursor berada. |
| `low` | `False` | Sama ada kursor berada pada nibel rendah bait itu. |

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| `0`-`9`, `A`-`F` | Menetapkan nibel tinggi, kemudian nibel rendah, kemudian melangkah ke hadapan; melepasi hujung, bait `00` ditambah dahulu |
| Left, Right | Melangkah satu nibel |
| Backspace | Memadam bait sebelumnya (bait di bawah kursor, jika pada nibel rendahnya) |
| Delete | Memadam bait di bawah kursor |
| Up | Kawalan sebelumnya, seperti Shift+Tab |

Sebarang kekunci boleh cetak yang lain ditelan. Tab, Enter dan Esc milik kotak dialog. Kedua-dua kursor mengikut satu sama lain, dan baris itu kekal kiri-ke-kanan pada skrin yang dicerminkan.

## Lihat juga

- [`HexLine` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
