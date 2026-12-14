<!-- source: 420e7b47ef62 -->
# StackLayout

Jedes Kind über die ganze Fläche, eines über dem anderen. Die Reihenfolge der Kinder ist ihre Stapelung: Das erste
wird zuerst gezeichnet. Selbst zeichnet es nichts. Zeigen Sie eine Ebene nach der anderen, indem Sie das `visible` der
übrigen binden; hier wählen die Optionsfelder, welche Liste der Stapel zeigt.

![Ein Dialog mit zwei Optionsfeldern über einer Liste: Der Stapel zeigt die Liste, die das erste Optionsfeld wählt](../../en/widgets/shots/stack-layout.svg)

## In Markup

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

## In Python

`bind` ist das, wozu eine Markup-Zeile wie `visible: view.value == 0` kompiliert wird:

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

Eine verborgene Ebene ist aus dem Zeichnen und aus der Tab-Reihenfolge heraus, sodass die Tastatur immer nur die
gezeigte erreicht.

## Eigenschaften

Das Layout hat keine eigenen Eigenschaften, und die Hinweise `basis` und `grow` seiner Kinder werden ignoriert: Eine
Ebene hat keinen Anteil zu verlangen. Jedes sichtbare Kind bekommt das ganze Rechteck des Layouts.

## Siehe auch

- [`StackLayout` in der Bibliotheksreferenz](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), das eine Seite nach der anderen hinter Reitern zeigt
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktive Werte](../04-reactive.md)
