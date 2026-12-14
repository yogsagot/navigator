<!-- source: 420e7b47ef62 -->
# StackLayout

Každý potomek přes celou plochu, jeden na druhém. Pořadí potomků určuje, jak se vrství: první se kreslí první. Samo
nekreslí nic. Po jedné vrstvě ukazujte tak, že navážete `visible` ostatních; zde přepínače vybírají, který seznam
vrstvení ukazuje.

![Dialogové okno se dvěma přepínači nad seznamem: vrstvení ukazuje seznam, který vybírá první přepínač](../../en/widgets/shots/stack-layout.svg)

## Ve značkování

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

## V Pythonu

`bind` je to, na co se přeloží řádek značkování jako `visible: view.value == 0`:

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

Skrytá vrstva je mimo kreslení i mimo pořadí Tab, takže klávesnice se vždy dostane jen k té zobrazené.

## Vlastnosti

Rozvržení nemá žádné vlastní vlastnosti a pokyny `basis` a `grow` jeho potomků se pomíjejí: vrstva nemá o jaký podíl
žádat. Každý viditelný potomek dostane celý obdélník rozvržení.

## Viz také

- [`StackLayout` v referenční příručce knihovny](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), který ukazuje po jedné stránce za kartami
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktivní hodnoty](../04-reactive.md)
