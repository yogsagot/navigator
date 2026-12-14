<!-- source: 9e5d10a7bc22 -->
# GroupBox

Isang single na frame na may pamagat na nakapalibot sa magkakaugnay na mga control, gaya ng pagguhit ng *Impormasyon
ng System* ng DOS Navigator sa mga kahon nito: ang view na may frame ng Turbo Vision na may label sa itaas na linya
nito. Hindi nito kailanman kinukuha ang keyboard; ang mga control sa loob nito ang kumukuha.

![Isang group box na may pamagat na Options na nakapalibot sa dalawang check box](../../en/widgets/shots/group-box.svg)

## Sa markup

Inilalagay ang mga child sa sariling coordinates ng kahon; kinukuha ng frame ang panlabas na hilera at column sa bawat
panig, kaya ang unang bakanteng cell ay `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Sa Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `title` | `""` | Ang caption sa itaas na gilid, dalawang cell papasok, may blangko sa magkabilang panig; iginuguhit ang bahaging `~A~` sa kulay ng shortcut. Walang laman: walang caption. |

| Style property | Default | Ano ito |
|---|---|---|
| `border` | `single` | Ang mga character ng frame: isa sa mga charset ng kahon (`single`, `double`...). |

Ang mga part nito ay `title` at `shortcut`, para makulayan ng stylesheet ang caption at ang minarkahang titik nito.

## Tingnan din

- [`GroupBox` sa sanggunian ng library](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Mga stylesheet](../06-stylesheets.md)
