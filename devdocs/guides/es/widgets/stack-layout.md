<!-- source: 420e7b47ef62 -->
# StackLayout

Cada hijo sobre toda el área, uno encima de otro. El orden de los hijos es el orden en que se apilan: el primero se pinta primero. No pinta nada por sí misma. Para mostrar una capa cada vez se enlaza la `visible` de las demás; aquí los botones de opción eligen qué lista muestra la pila.

![Un cuadro de diálogo con dos botones de opción sobre una lista: la pila muestra la lista que elige el primer botón](../../en/widgets/shots/stack-layout.svg)

## En el marcado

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

`bind` es aquello en lo que se compila una línea de marcado como `visible: view.value == 0`:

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

Una capa oculta queda fuera del pintado y fuera del orden de tabulación, así que el teclado solo llega a la que se muestra.

## Propiedades

La disposición no tiene propiedades propias, y las indicaciones `basis` y `grow` de sus hijos se ignoran: una capa no tiene ninguna parte que pedir. Cada hijo visible recibe el rectángulo entero de la disposición.

## Véase también

- [`StackLayout` en la referencia de la biblioteca](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), que muestra una página cada vez tras unas pestañas
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Valores reactivos](../04-reactive.md)
