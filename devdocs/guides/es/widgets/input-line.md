<!-- source: c5da391243bf -->
# InputLine

Una línea de texto editable con un cursor de texto: el `TInputLine` de Turbo Vision. Suele estar en un diálogo, a
menudo dentro de un [Field](field.md), que añade un título y un botón de historial.

![Una línea de entrada en un cuadro de diálogo, con "readme.txt"](../../en/widgets/shots/input-line.svg)

## En el marcado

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

`value` se inicializa, nunca se enlaza: el widget lo asigna en cada pulsación. Dé un texto inicial desde Python
(`dialog.new_name.value = "readme.txt"`) o como argumento con nombre del constructor.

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

Lea el texto desde `accept()` o después de que responda el diálogo: `name.value`.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `value` | `""` | El texto. Se inicializa, nunca se enlaza. |
| `max_length` | `0` | El texto más largo que acepta; `0` para ningún límite. |
| `password` | `False` | Muestra cada carácter como `*` y no copia nada de él. |

## Teclas

| Tecla | Qué hace |
|---|---|
| Left, Right, Home, End | Mueven el cursor de texto; Ctrl+Left/Right, por palabras; con Shift, seleccionan |
| Backspace, Delete | Borran un carácter, o la selección |
| Ctrl+Insert, Ctrl+C | Copian la selección |
| Shift+Insert, Ctrl+V | Pegan |
| Down | Despliega el historial, si la línea tiene uno |

Una pulsación del ratón pone el cursor de texto bajo el puntero, un arrastre selecciona y un doble clic selecciona una
palabra.

## Véase también

- [`InputLine` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
