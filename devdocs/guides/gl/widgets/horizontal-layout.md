<!-- source: c5561b764015 -->
# HorizontalLayout

Fillos un ao lado do outro, de esquerda a dereita, cada un tan alto coma a disposición. A disposición calcula o ancho
de cada fillo, así que os seus fillos non levan `x`, `width` nin `anchors`: cada un pide espazo coas indicacións de
estilo `basis` e `grow`. Unha disposición non pinta nada por si mesma.

![Unha fila de busca: unha etiqueta, unha liña de entrada que ocupa o resto e un botón](../../en/widgets/shots/horizontal-layout.svg)

## En marcado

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

Estire a caixa de diálogo e só medra a liña de entrada. Un fillo que non di nada ten `grow: 1` e reparte o que queda
a partes iguais cos seus irmáns. Unha regra da folla de estilos dio para toda unha clase dunha vez:
`Dialog Button { basis: 10; grow: 0 }`.

Cada fillo é tan alto coma a disposición. A fila ten unha de alto, así que o botón é `flat`, porque a sombra dun botón
precisa dunha segunda fila.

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

Nun widget xa construído, `merge_style({"basis": 10, "grow": 0})` engade as indicacións ás que xa ten.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `spacing` | `0` | Celas baleiras entre dous fillos visibles. |
| `justify` | `"start"` | `start`, `center` ou `end`: onde se sitúan os fillos cando ningún medra e non enchen a fila. |

Cada fillo leva dúas indicacións de estilo, que le a disposición:

| Indicación | Por defecto | Que é |
|---|---|---|
| `basis` | `0` | As celas que pide o fillo, concedidas primeiro, en orde. |
| `grow` | `1` | O seu peso no que queda unha vez concedidas todas as bases; `0` deixao na súa base. |

Un fillo oculto non recibe espazo nin separación. Cambiar o estilo dun fillo ou ocultalo dispón de novo os demais.

## Vexa tamén

- [`HorizontalLayout` na referencia da biblioteca](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md#disposicións)
