<!-- source: c5da391243bf -->
# InputLine

Karetli bir sətir redaktə olunan mətn: Turbo Vision-un `TInputLine`-ı. Adətən dialoqda durur, çox vaxt başlıq və
tarixçə düyməsi əlavə edən [Field](field.md)-in içində.

![Dialoqda "readme.txt" saxlayan daxiletmə sətri](../../en/widgets/shots/input-line.svg)

## Nişanlamada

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

`value` başlanğıc qiymətlə doldurulur, heç vaxt bağlanmır: vidcet onu hər düymə basılışında mənimsədir. Başlanğıc
mətni Python-dan (`dialog.new_name.value = "readme.txt"`) və ya konstruktorun açar sözlü arqumenti kimi verin.

## Python-da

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

Mətni `accept()`-dən və ya dialoq cavab verdikdən sonra geri oxuyun: `name.value`.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `value` | `""` | Mətn. Doldurulur, heç vaxt bağlanmır. |
| `max_length` | `0` | Qəbul etdiyi ən uzun mətn; məhdudiyyətsiz üçün `0`. |
| `password` | `False` | Hər simvolu `*` kimi göstərir və ondan heç nə kopyalamır. |

## Düymələr

| Düymə | Nə edir |
|---|---|
| Left, Right, Home, End | Kareti hərəkət etdirir; Ctrl+Left/Right sözlərlə; Shift ilə seçir |
| Backspace, Delete | Simvolu və ya seçilmiş hissəni silir |
| Ctrl+Insert, Ctrl+C | Seçilmiş hissəni kopyalayır |
| Shift+Insert, Ctrl+V | Yapışdırır |
| Down | Sətrin tarixçəsi varsa, onu açır |

Basmaq kareti göstəricinin altına qoyur, sürükləmək seçir, cüt klik isə sözü seçir.

## Həmçinin baxın

- [`InputLine` kitabxana arayışında](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
