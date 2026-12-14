<!-- source: c5da391243bf -->
# InputLine

Satu baris teks yang dapat disunting dengan caret (tanda sisip): `TInputLine` dari Turbo Vision. Biasanya berada di
dalam kotak dialog, sering di dalam sebuah [Field](field.md), yang menambahkan keterangan dan tombol riwayat.

![Baris masukan dalam sebuah kotak dialog, berisi "readme.txt"](../../en/widgets/shots/input-line.svg)

## Dalam markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` diberi nilai awal, tidak pernah diikat (bind): widget menetapkannya pada setiap ketukan tombol. Berikan teks
awal dari Python (`dialog.new_name.value = "readme.txt"`) atau sebagai argumen kata kunci konstruktor.

## Dalam Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Bacalah teksnya kembali dari `accept()` atau setelah kotak dialog menjawab: `name.value`.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `value` | `""` | Teksnya. Diberi nilai awal, tidak pernah diikat. |
| `max_length` | `0` | Teks terpanjang yang diterimanya; `0` berarti tanpa batas. |
| `password` | `False` | Menampilkan setiap karakter sebagai `*` dan tidak menyalin apa pun darinya. |

## Tombol

| Tombol | Fungsinya |
|---|---|
| Left, Right, Home, End | Memindahkan caret; Ctrl+Left/Right per kata; dengan Shift, memilih |
| Backspace, Delete | Menghapus satu karakter, atau pilihan |
| Ctrl+Insert, Ctrl+C | Menyalin pilihan |
| Shift+Insert, Ctrl+V | Menempel |
| Down | Menurunkan riwayat, bila baris itu memilikinya |

Menekan tombol mouse menaruh caret di bawah penunjuk, menyeret memilih, dan klik ganda memilih satu kata.

## Lihat juga

- [`InputLine` di referensi pustaka](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
