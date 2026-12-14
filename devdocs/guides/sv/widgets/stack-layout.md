<!-- source: 420e7b47ef62 -->
# StackLayout

Varje barn över hela ytan, det ena ovanpå det andra. Barnens ordning är hur de staplas: det första ritas först. Själv
ritar den ingenting. Visa ett lager i taget genom att binda de andras `visible`; här väljer alternativknapparna vilken
lista stapeln visar.

![En dialogruta med två alternativknappar över en lista: stapeln visar listan som den första knappen väljer](../../en/widgets/shots/stack-layout.svg)

## I märkspråket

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

## I Python

`bind` är vad en rad i märkspråket som `visible: view.value == 0` kompileras till:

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

Ett dolt lager är utanför ritningen och utanför tabbordningen, så tangentbordet når bara det som visas.

## Egenskaper

Layouten har inga egna egenskaper, och barnens tips `basis` och `grow` ignoreras: ett lager har ingen andel att be om.
Varje synligt barn får layoutens hela rektangel.

## Se även

- [`StackLayout` i biblioteksreferensen](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), som visar en sida i taget bakom flikar
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktiva värden](../04-reactive.md)
