<!-- source: c5561b764015 -->
# HorizontalLayout

Hijos uno al lado de otro, de izquierda a derecha, cada uno tan alto como la disposición. La disposición calcula el
ancho de cada hijo, así que sus hijos no llevan `x`, `width` ni `anchors`: cada uno pide espacio con las indicaciones
de estilo `basis` y `grow`. Una disposición no pinta nada por sí misma.

![Una fila de búsqueda: una etiqueta, una línea de entrada que ocupa el resto y un botón](../../en/widgets/shots/horizontal-layout.svg)

## En el marcado

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Si se ensancha el cuadro de diálogo, solo crece la línea de entrada. Un hijo que no dice nada tiene `grow: 1` y
reparte lo que queda a partes iguales con sus hermanos. Una regla de hoja de estilos lo dice para toda una clase a la
vez: `Dialog Button { basis: 10; grow: 0 }`.

Cada hijo es tan alto como la disposición. La fila tiene una de alto, así que el botón es `flat`, porque la sombra de
un botón necesita una segunda fila.

## En Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

En un widget ya construido, `merge_style({"basis": 10, "grow": 0})` añade las indicaciones a lo que ya tiene.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `spacing` | `0` | Celdas vacías entre dos hijos visibles. |
| `justify` | `"start"` | `start`, `center` o `end`: dónde quedan los hijos cuando ninguno crece y no llenan la fila. |

Cada hijo lleva dos indicaciones de estilo, que lee la disposición:

| Indicación | Predeterminado | Qué es |
|---|---|---|
| `basis` | `0` | Las celdas que pide el hijo, concedidas primero, en orden. |
| `grow` | `1` | Su peso en lo que queda una vez concedidas todas las bases; `0` lo deja en su base. |

Un hijo oculto no recibe espacio ni separación. Cambiar el estilo de un hijo u ocultarlo vuelve a colocar a los
demás.

## Véase también

- [`HorizontalLayout` en la referencia de la biblioteca](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md#disposiciones)
