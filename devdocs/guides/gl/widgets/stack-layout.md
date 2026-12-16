<!-- source: 420e7b47ef62 -->
# StackLayout

Todos os fillos sobre toda a área, un enriba doutro. A orde dos fillos é a das capas: o primeiro píntase primeiro.
Ela mesma non pinta nada. Mostre unha capa de cada vez vinculando o `visible` das demais; aquí os botóns de opción
escollen que lista mostra a pila.

![Unha caixa de diálogo con dous botóns de opción sobre unha lista: a pila mostra a lista que escolle o primeiro botón](../../en/widgets/shots/stack-layout.svg)

## En marcado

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

`bind` é aquilo no que se compila unha liña de marcado como `visible: view.value == 0`:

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

Unha capa oculta queda fóra do pintado e fóra da orde de tabulación, así que o teclado só chega á que se mostra.

## Propiedades

A disposición non ten propiedades propias, e as indicacións `basis` e `grow` dos seus fillos ignóranse: unha capa non
ten parte que pedir. Cada fillo visible recibe o rectángulo enteiro da disposición.

## Vexa tamén

- [`StackLayout` na referencia da biblioteca](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), que mostra unha páxina de cada vez detrás de lapelas
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Valores reactivos](../04-reactive.md)
