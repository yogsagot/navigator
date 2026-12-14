<!-- source: c5da391243bf -->
# InputLine

Una línia de text editable amb un cursor de text: el `TInputLine` de Turbo Vision. Normalment és en un diàleg, sovint
dins d'un [Field](field.md), que hi afegeix un rètol i un botó d'historial.

![Una línia d'entrada en un diàleg, que conté «readme.txt»](../../en/widgets/shots/input-line.svg)

## En marcatge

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

`value` s'inicialitza, mai no es vincula: el giny l'assigna a cada pulsació de tecla. Doneu-li un text inicial des de
Python (`dialog.new_name.value = "readme.txt"`) o com a argument de paraula clau del constructor.

## En Python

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

Llegiu el text des d'`accept()` o després que el diàleg respongui: `name.value`.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `value` | `""` | El text. S'inicialitza, mai no es vincula. |
| `max_length` | `0` | El text més llarg que accepta; `0` per a cap límit. |
| `password` | `False` | Mostra cada caràcter com a `*` i no en copia res. |

## Tecles

| Tecla | Què fa |
|---|---|
| Left, Right, Home, End | Mouen el cursor de text; Ctrl+Left/Right, per paraules; amb Shift, seleccionen |
| Backspace, Delete | Esborren un caràcter, o la selecció |
| Ctrl+Insert, Ctrl+C | Copien la selecció |
| Shift+Insert, Ctrl+V | Enganxen |
| Down | Desplega l'historial, quan la línia en té |

Prémer el botó del ratolí posa el cursor de text sota el punter, arrossegar selecciona i un doble clic selecciona una
paraula.

## Vegeu també

- [`InputLine` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
