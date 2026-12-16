<!-- source: c5da391243bf -->
# InputLine

Një rresht teksti që mund të redaktohet, me kursor teksti: `TInputLine` i Turbo Vision. Zakonisht qëndron në një kuti
dialogu, shpesh brenda një [Field](field.md), që i shton një titull dhe një buton historiku.

![Një rresht futjeje në një kuti dialogu, që mban «readme.txt»](../../en/widgets/shots/input-line.svg)

## Në shënjim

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

`value` merr vlerë fillestare, nuk lidhet kurrë: widget-i e cakton në çdo shtypje tasti. Jepni një tekst fillestar nga
Python (`dialog.new_name.value = "readme.txt"`) ose si argument me fjalë kyçe të konstruktorit.

## Në Python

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

Lexojeni tekstin nga `accept()` ose pasi kutia e dialogut të përgjigjet: `name.value`.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `value` | `""` | Teksti. Merr vlerë fillestare, nuk lidhet kurrë. |
| `max_length` | `0` | Teksti më i gjatë që pranon; `0` pa kufi. |
| `password` | `False` | Shfaq çdo shkronjë si `*` dhe nuk kopjon asgjë prej tij. |

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Left, Right, Home, End | Lëvizin kursorin e tekstit; Ctrl+Left/Right fjalë pas fjale; me Shift, përzgjedhin |
| Backspace, Delete | Fshijnë një shkronjë, ose përzgjedhjen |
| Ctrl+Insert, Ctrl+C | Kopjojnë përzgjedhjen |
| Shift+Insert, Ctrl+V | Ngjitin |
| Down | Hap poshtë historikun, kur rreshti ka një të tillë |

Një shtypje e butonit të miut e vendos kursorin e tekstit nën treguesin e miut, një tërheqje përzgjedh dhe një klikim i
dyfishtë përzgjedh një fjalë.

## Shihni edhe

- [`InputLine` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
