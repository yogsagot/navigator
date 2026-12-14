<!-- source: c5561b764015 -->
# HorizontalLayout

Fills l'un al costat de l'altre, d'esquerra a dreta, cadascun tan alt com la disposició. La disposició calcula
l'amplada de cada fill, de manera que els fills no prenen `x`, `width` ni `anchors`: cadascun demana espai amb les
indicacions d'estil `basis` i `grow`. Una disposició no pinta res per si mateixa.

![Una fila de cerca: una etiqueta, una línia d'entrada que ocupa la resta i un botó](../../en/widgets/shots/horizontal-layout.svg)

## En marcatge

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

Estireu el quadre de diàleg i només creix la línia d'entrada. Un fill que no diu res té `grow: 1` i comparteix a parts
iguals amb els germans el que queda. Una regla del full d'estils ho diu per a tota una classe alhora:
`Dialog Button { basis: 10; grow: 0 }`.

Cada fill és tan alt com la disposició. La fila fa una línia d'alçada, per això el botó és `flat`: l'ombra d'un botó
necessita una segona fila.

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

En un giny que ja està construït, `merge_style({"basis": 10, "grow": 0})` afegeix les indicacions a les que ja té.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `spacing` | `0` | Cel·les buides entre dos fills visibles. |
| `justify` | `"start"` | `start`, `center` o `end`: on se situen els fills quan cap no creix i no omplen la fila. |

Cada fill porta dues indicacions d'estil, que llegeix la disposició:

| Indicació | Per defecte | Què és |
|---|---|---|
| `basis` | `0` | Les cel·les que demana el fill, concedides primer, per ordre. |
| `grow` | `1` | El seu pes en el que queda un cop concedides totes les bases; `0` el manté a la seva base. |

Un fill amagat no rep espai ni separació. Canviar l'estil d'un fill o amagar-lo torna a disposar la resta.

## Vegeu també

- [`HorizontalLayout` a la referència de la biblioteca](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md#disposicions)
