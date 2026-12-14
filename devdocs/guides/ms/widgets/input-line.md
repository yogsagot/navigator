<!-- source: c5da391243bf -->
# InputLine

Sebaris teks yang boleh disunting dengan caret (kursor teks): `TInputLine` Turbo Vision. Biasanya ia terletak dalam
kotak dialog, selalunya di dalam [Field](field.md), yang menambah kapsyen dan butang sejarah.

![Baris input dalam kotak dialog, memegang "readme.txt"](../../en/widgets/shots/input-line.svg)

## Dalam penanda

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

`value` diberi nilai awal, tidak pernah diikat: widget itu menetapkannya pada setiap ketukan kekunci. Berikan teks
permulaan dari Python (`dialog.new_name.value = "readme.txt"`) atau sebagai argumen kata kunci pembina.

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

Baca teks itu semula dari `accept()` atau selepas kotak dialog menjawab: `name.value`.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `value` | `""` | Teks itu. Diberi nilai awal, tidak pernah diikat. |
| `max_length` | `0` | Teks terpanjang yang diterimanya; `0` untuk tiada had. |
| `password` | `False` | Memaparkan setiap aksara sebagai `*` dan tidak menyalin apa-apa daripadanya. |

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Left, Right, Home, End | Menggerakkan caret; Ctrl+Left/Right mengikut perkataan; dengan Shift, memilih |
| Backspace, Delete | Memadam satu aksara, atau pilihan |
| Ctrl+Insert, Ctrl+C | Menyalin pilihan |
| Shift+Insert, Ctrl+V | Menampal |
| Down | Melungsurkan sejarah, apabila baris itu mempunyainya |

Tekanan tetikus meletakkan caret di bawah penuding, seretan memilih dan klik dua kali memilih satu perkataan.

## Lihat juga

- [`InputLine` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
