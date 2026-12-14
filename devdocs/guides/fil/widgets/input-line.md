<!-- source: c5da391243bf -->
# InputLine

Isang linya ng tekstong mae-edit, may cursor ng teksto: ang `TInputLine` ng Turbo Vision. Kadalasang nasa isang
dialog box ito, madalas sa loob ng isang [Field](field.md), na nagdaragdag ng caption at button ng kasaysayan.

![Input line sa isang dialog box, may hawak na "readme.txt"](../../en/widgets/shots/input-line.svg)

## Sa markup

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

Binibigyan ng panimulang value ang `value`, hindi kailanman bina-bind: ina-assign ito ng widget sa bawat pindot ng
key. Magbigay ng panimulang teksto mula sa Python (`dialog.new_name.value = "readme.txt"`) o bilang keyword argument
ng constructor.

## Sa Python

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

Basahin pabalik ang teksto mula sa `accept()` o pagkatapos sumagot ng dialog box: `name.value`.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `value` | `""` | Ang teksto. Binibigyan ng panimulang value, hindi kailanman bina-bind. |
| `max_length` | `0` | Ang pinakamahabang tekstong tinatanggap nito; `0` kung walang hangganan. |
| `password` | `False` | Ipinapakita ang bawat character bilang `*` at wala itong kinokopya. |

## Mga key

| Key | Ginagawa nito |
|---|---|
| Left, Right, Home, End | Inililipat ang cursor ng teksto; ang Ctrl+Left/Right ayon sa salita; kasama ang Shift, pumipili |
| Backspace, Delete | Binubura ang isang character, o ang napili |
| Ctrl+Insert, Ctrl+C | Kinokopya ang napili |
| Shift+Insert, Ctrl+V | Nagpe-paste |
| Down | Ibinababa ang kasaysayan, kapag mayroon nito ang linya |

Inilalagay ng pagpindot ang cursor ng teksto sa ilalim ng pointer ng mouse, pumipili ang pag-drag at pumipili ng isang
salita ang pag-double-click.

## Tingnan din

- [`InputLine` sa sanggunian ng library](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
