<!-- source: 420e7b47ef62 -->
# StackLayout

Tots els fills ocupen tota l'àrea, l'un damunt de l'altre. L'ordre dels fills és com s'apilen: el primer es pinta
primer. Ell mateix no pinta res. Mostreu una capa cada vegada vinculant la `visible` de les altres; aquí els botons
d'opció trien quina llista mostra la pila.

![Un quadre de diàleg amb dos botons d'opció damunt d'una llista: la pila mostra la llista que tria el primer botó](../../en/widgets/shots/stack-layout.svg)

## En marcatge

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## En Python

`bind` és allò en què es compila una línia de marcatge com `visible: view.value == 0`:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Una capa oculta queda fora del pintat i fora de l'ordre de tabulació, de manera que el teclat només arriba a la que es
mostra.

## Propietats

La disposició no té propietats pròpies, i les indicacions `basis` i `grow` dels seus fills s'ignoren: una capa no té
cap part que demanar. Cada fill visible rep el rectangle sencer de la disposició.

## Vegeu també

- [`StackLayout` a la referència de la biblioteca](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), que mostra una pàgina cada vegada darrere de pestanyes
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Valors reactius](../04-reactive.md)
