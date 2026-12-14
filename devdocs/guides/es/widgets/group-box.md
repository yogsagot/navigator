<!-- source: 9e5d10a7bc22 -->
# GroupBox

Un marco sencillo con título alrededor de controles relacionados, como dibujaba sus cuadros la *Información del
sistema* de DOS Navigator: la vista con marco de Turbo Vision con una etiqueta en su línea superior. Nunca toma el
teclado; lo toman los controles que hay dentro.

![Un cuadro de grupo titulado Options alrededor de dos casillas](../../en/widgets/shots/group-box.svg)

## En el marcado

Los hijos se colocan en las coordenadas propias del cuadro; el marco ocupa la fila y la columna exteriores de cada
lado, así que la primera celda libre es `x: 1`, `y: 1`.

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

## En Python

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

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `title` | `""` | El título en el borde superior, a dos celdas del extremo, con un espacio a cada lado; un tramo `~A~` se dibuja en el color de atajo. Vacío: sin título. |

| Propiedad de estilo | Predeterminado | Qué es |
|---|---|---|
| `border` | `single` | Los caracteres del marco: uno de los juegos de caracteres de cuadros (`single`, `double`...). |

Sus partes son `title` y `shortcut`, para que una hoja de estilos coloree el título y su letra marcada.

## Véase también

- [`GroupBox` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Hojas de estilos](../06-stylesheets.md)
