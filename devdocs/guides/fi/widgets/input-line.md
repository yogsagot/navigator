<!-- source: c5da391243bf -->
# InputLine

Yksi rivi muokattavaa tekstiä tekstikohdistimineen: Turbo Visionin `TInputLine`. Yleensä se on valintaikkunassa,
usein [Field](field.md)-kentän sisällä, joka lisää tekstin ja historiapainikkeen.

![Syöttörivi valintaikkunassa, sisältönä "readme.txt"](../../en/widgets/shots/input-line.svg)

## Merkintäkielellä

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

`value` saa alkuarvon, sitä ei koskaan sidota: widget asettaa sen joka näppäilyllä. Anna aloitusteksti Pythonista
(`dialog.new_name.value = "readme.txt"`) tai konstruktorin avainsana-argumenttina.

## Pythonilla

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

Lue teksti takaisin `accept()`-metodissa tai valintaikkunan vastattua: `name.value`.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `value` | `""` | Teksti. Saa alkuarvon, sitä ei koskaan sidota. |
| `max_length` | `0` | Pisin teksti, jonka se hyväksyy; `0`, jos rajaa ei ole. |
| `password` | `False` | Näyttää jokaisen merkin `*`-merkkinä eikä kopioi siitä mitään. |

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Left, Right, Home, End | Siirtää tekstikohdistinta; Ctrl+Left/Right sanoittain; Shiftin kanssa valitsee |
| Backspace, Delete | Poistaa merkin tai valinnan |
| Ctrl+Insert, Ctrl+C | Kopioi valinnan |
| Shift+Insert, Ctrl+V | Liittää |
| Down | Avaa historian alas, kun rivillä on sellainen |

Painallus vie tekstikohdistimen osoittimen kohdalle, vetäminen valitsee ja kaksoisnapsautus valitsee sanan.

## Katso myös

- [`InputLine` kirjastoviitteessä](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
