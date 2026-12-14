<!-- source: ae6b7e0dd26f -->
# ButtonRow

Baris butang kotak dialog itu sendiri: setiap butang sama lebar, dua sel jaraknya, di tengah. Sebuah
[HorizontalLayout](horizontal-layout.md) yang meletakkan butang-butang yang jika tidak terpaksa diletakkan sendiri oleh
kotak dialog.

![Kotak dialog dengan baris tiga butangnya sendiri: Replace, Skip dan Cancel](../../en/widgets/shots/button-row.svg)

## Dalam penanda

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` membuang butang OK dan Cancel kotak dialog itu sendiri; `buttons_row` menyenaraikan butang-butang ini
sebagai gantinya, supaya ia datang terakhir dalam susunan tab seperti butang kotak dialog itu sendiri.

## Dalam Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `button_width` | `11` | Bilangan sel yang diterima setiap butang (sembilan untuk muka dan penanda, satu untuk bayang, satu untuk ruang); `0` menyaizkan setiap butang mengikut kapsyennya. |
| `spacing` | `2` | Bilangan sel antara dua butang. |
| `justify` | `"center"` | Kedudukan baris itu; tiada apa yang membesar, jadi butang-butang kekal di tengah. |

Baris ini setinggi dua baris melainkan ia menyatakan sebaliknya. `basis` (dan `grow`) anak itu sendiri dalam `style:` miliknya
mengatasi `button_width`, dan butang yang tersembunyi melepaskan slotnya supaya yang lain kekal di tengah.

## Lihat juga

- [`ButtonRow` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
