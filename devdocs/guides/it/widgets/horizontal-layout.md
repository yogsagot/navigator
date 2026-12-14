<!-- source: c5561b764015 -->
# HorizontalLayout

Figli affiancati, da sinistra a destra, ciascuno alto quanto il layout. Il layout calcola la larghezza di ogni figlio,
quindi i suoi figli non prendono `x`, `width` né `anchors`: ciascuno chiede spazio con le indicazioni di stile `basis`
e `grow`. Un layout non disegna nulla da sé.

![Una riga di ricerca: un'etichetta, una riga di input che prende il resto e un pulsante](../../en/widgets/shots/horizontal-layout.svg)

## Nel markup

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

Allarga la finestra di dialogo e cresce solo la riga di input. Un figlio che non dice nulla ha `grow: 1` e divide in
parti uguali con i fratelli ciò che resta. Una regola del foglio di stile lo dice per un'intera classe in una volta:
`Dialog Button { basis: 10; grow: 0 }`.

Ogni figlio è alto quanto il layout. La riga è alta uno, quindi il pulsante è `flat`, perché l'ombra di un pulsante
richiede una seconda riga.

## In Python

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

Su un widget già costruito, `merge_style({"basis": 10, "grow": 0})` aggiunge le indicazioni a quelle che ha.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `spacing` | `0` | Celle vuote tra due figli visibili. |
| `justify` | `"start"` | `start`, `center` o `end`: dove stanno i figli quando nessuno di loro cresce e non riempiono la riga. |

Ogni figlio porta due indicazioni di stile, lette dal layout:

| Indicazione | Predefinito | Che cos'è |
|---|---|---|
| `basis` | `0` | Le celle che il figlio chiede, concesse per prime, in ordine. |
| `grow` | `1` | Il suo peso in ciò che resta dopo aver concesso ogni base; `0` lo tiene alla sua base. |

Un figlio nascosto non riceve né spazio né spaziatura. Cambiare lo stile di un figlio o nasconderlo ridispone gli
altri.

## Vedi anche

- [`HorizontalLayout` nel riferimento della libreria](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md#layout)
