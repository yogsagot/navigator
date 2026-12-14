<!-- source: 420e7b47ef62 -->
# StackLayout

Hvert barn over hele området, det ene oven på det andet. Børnenes rækkefølge er den, de stables i: det første tegnes
først. Selv tegner den ingenting. Vis ét lag ad gangen ved at binde de andres `visible`; her vælger radioknapperne,
hvilken liste stakken viser.

![En dialogboks med to radioknapper over en liste: stakken viser den liste, den første knap vælger](../../en/widgets/shots/stack-layout.svg)

## I markup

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

`bind` er det, en markup-linje som `visible: view.value == 0` kompileres til:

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

Et skjult lag er ude af tegningen og ude af tab-rækkefølgen, så tastaturet kun nogensinde når det, der vises.

## Egenskaber

Layoutet har ingen egne egenskaber, og børnenes hints `basis` og `grow` ignoreres: et lag har ingen andel at bede om.
Hvert synligt barn får layoutets hele rektangel.

## Se også

- [`StackLayout` i biblioteksreferencen](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), som viser én side ad gangen bag faner
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktive værdier](../04-reactive.md)
