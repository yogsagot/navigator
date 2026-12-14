<!-- source: 420e7b47ef62 -->
# StackLayout

Ogni figlio sopra l'intera area, uno sopra l'altro. L'ordine dei figli è il modo in cui si impilano: il primo viene
disegnato per primo. Da sé non disegna nulla. Mostra un livello alla volta collegando il `visible` degli altri; qui i
pulsanti di opzione scelgono quale elenco mostra la pila.

![Una finestra di dialogo con due pulsanti di opzione sopra un elenco: la pila mostra l'elenco scelto dal primo pulsante](../../en/widgets/shots/stack-layout.svg)

## Nel markup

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

`bind` è ciò in cui si compila una riga di markup come `visible: view.value == 0`:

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

Un livello nascosto è fuori dal disegno e fuori dall'ordine di tabulazione, quindi la tastiera raggiunge sempre e
soltanto quello mostrato.

## Proprietà

Il layout non ha proprietà proprie, e le indicazioni `basis` e `grow` dei suoi figli vengono ignorate: un livello non ha
una quota da chiedere. Ogni figlio visibile riceve l'intero rettangolo del layout.

## Vedi anche

- [`StackLayout` nel riferimento della libreria](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), che mostra una pagina alla volta dietro le schede
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Valori reattivi](../04-reactive.md)
