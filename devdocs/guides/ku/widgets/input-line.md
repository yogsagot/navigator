<!-- source: c5da391243bf -->
# InputLine

Rêzeke nivîsê ya ku tê guhertin, bi caret (nîşankera nivîsê): `TInputLine`-a Turbo Vision. Bi gelemperî di diyalogekê de ye, pir caran di nav [Field](field.md)-ekê de, ku sernavek û bişkojkeke dîrokê lê zêde dike.

![Rêzeke têketinê di diyalogekê de, ku "readme.txt" digire](../../en/widgets/shots/input-line.svg)

## Di nîşankirinê de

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

`value` tê bi cih kirin, qet nayê girêdan: widget wê di her lêdana bişkojkê de destnîşan dike. Nivîsa destpêkê ji Python-ê bide (`dialog.new_name.value = "readme.txt"`) an wek keyword-a constructor-ê.

## Di Python-ê de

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

Nivîsê ji `accept()`-ê an piştî ku diyalog bersiv dide paşve bixwîne: `name.value`.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `value` | `""` | Nivîs. Tê bi cih kirin, qet nayê girêdan. |
| `max_length` | `0` | Nivîsa herî dirêj a ku qebûl dike; `0` ji bo bê sînor. |
| `password` | `False` | Her tîpê wek `*` nîşan dide û tiştekî jê kopî nake. |

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Left, Right, Home, End | Caret-ê dibe; Ctrl+Left/Right peyv bi peyv; bi Shift hildibijêre |
| Backspace, Delete | Tîpekê, an hilbijartinê jê dibe |
| Ctrl+Insert, Ctrl+C | Hilbijartinê kopî dike |
| Shift+Insert, Ctrl+V | Pê ve dike |
| Down | Dîrokê dadixe, dema ku rêz yek hebe |

Pêlkirinek caret-ê dixe binê nîşankera mişkê, kişandinek hildibijêre û du tikandin peyvekê hildibijêre.

## Binêre jî

- [`InputLine` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
