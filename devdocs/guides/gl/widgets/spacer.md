<!-- source: 150e2eb92d86 -->
# Spacer

Espazo baleiro: un widget que enche a súa área co seu fondo e nada máis. Nunha disposición toma o espazo que queda,
separando os seus veciños. Aquí mantén *Help* á esquerda dunha fila de botóns e *OK* e *Cancel* á dereita.

![Unha caixa de diálogo cuxos botóns están separados: Help á esquerda, OK e Cancel á dereita](../../en/widgets/shots/spacer.svg)

## En marcado

Os botóns piden a súa anchura (`basis`) e ningunha parte do resto (`grow: 0`); o espazador non di nada, así que
medra.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## En Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Propiedades

Ningunha propia. Píntase no fondo do seu estilo resolto, así que unha regra da folla de estilos ou un `inline_style`
poden colorealo; nunha disposición admite as indicacións `basis` e `grow` que admite calquera fillo (`grow` é 1 salvo
que diga outra cousa).

`Spacer` está escrito só en Python: unha subclase corrente de `Widget` cun `render`, sen metade de marcado. É o
exemplo máis pequeno dun compoñente que só é Python.

## Vexa tamén

- [`Spacer` na referencia da biblioteca](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Compoñentes](../08-components.md)
