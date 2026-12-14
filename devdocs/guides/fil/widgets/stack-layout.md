<!-- source: 420e7b47ef62 -->
# StackLayout

Bawat child sa buong lugar, isa sa ibabaw ng isa. Ang pagkakasunod ng mga child ang paraan ng pagpapatong nila: ang una ang unang ipinipinta. Wala itong ipinipinta mismo. Magpakita ng isang layer sa bawat pagkakataon sa pamamagitan ng pag-bind ng `visible` ng iba; dito, pinipili ng mga radio button kung aling listahan ang ipinapakita ng stack.

![Isang dialog box na may dalawang radio button sa ibabaw ng isang listahan: ipinapakita ng stack ang listahang pinipili ng unang button](../../en/widgets/shots/stack-layout.svg)

## Sa markup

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

## Sa Python

Ang `bind` ang kinokompile mula sa linya ng markup gaya ng `visible: view.value == 0`:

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

Ang nakatagong layer ay wala sa pag-paint at wala sa tab order, kaya ang ipinapakita lamang ang naaabot ng keyboard.

## Mga property

Walang sariling property ang layout, at hindi pinapansin ang mga hint na `basis` at `grow` ng mga child nito: walang bahaging hihingin ang isang layer. Ibinibigay sa bawat nakikitang child ang buong parihaba ng layout.

## Tingnan din

- [`StackLayout` sa sanggunian ng library](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), na nagpapakita ng isang pahina sa bawat pagkakataon sa likod ng mga tab
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Mga reactive value](../04-reactive.md)
