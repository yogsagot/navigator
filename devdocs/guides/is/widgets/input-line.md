<!-- source: c5da391243bf -->
# InputLine

Ein lína af breytanlegum texta með innsetningarbendli: `TInputLine` úr Turbo Vision. Yfirleitt situr hún í svarglugga, oft inni í [Field](field.md), sem bætir við yfirskrift og ferilshnappi.

![Innsláttarlína í svarglugga sem geymir „readme.txt“](../../en/widgets/shots/input-line.svg)

## Í ívafi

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

`value` fær upphafsgildi en er aldrei bundið: viðmótshlutinn úthlutar því við hvern áslátt. Gefðu upphafstexta úr Python (`dialog.new_name.value = "readme.txt"`) eða sem lykilorðsrök smiðsins.

## Í Python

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

Lestu textann til baka í `accept()` eða eftir að svarglugginn svarar: `name.value`.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `value` | `""` | Textinn. Fær upphafsgildi, er aldrei bundinn. |
| `max_length` | `0` | Lengsti texti sem hún tekur við; `0` fyrir engin mörk. |
| `password` | `False` | Sýnir hvert tákn sem `*` og afritar ekkert af því. |

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Left, Right, Home, End | Færa bendilinn; Ctrl+Left/Right um orð; með Shift, velja |
| Backspace, Delete | Eyða tákni, eða valinu |
| Ctrl+Insert, Ctrl+C | Afrita valið |
| Shift+Insert, Ctrl+V | Líma |
| Down | Fella niður ferilinn, þegar línan hefur hann |

Þegar ýtt er á músarhnappinn fer bendillinn undir músarbendilinn, dráttur velur og tvísmellur velur orð.

## Sjá einnig

- [`InputLine` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
