<!-- source: 420e7b47ef62 -->
# StackLayout

Každý potomok cez celú plochu, jeden na druhom. Poradie potomkov určuje, ako sa vrstvia: prvý sa kreslí ako prvý.
Samo nič nekreslí. Ak chcete ukazovať po jednej vrstve, naviažte `visible` ostatných; tu prepínače vyberajú, ktorý
zoznam zásobník ukazuje.

![Dialógové okno s dvoma prepínačmi nad zoznamom: zásobník ukazuje zoznam, ktorý vyberá prvý prepínač](../../en/widgets/shots/stack-layout.svg)

## V značkovaní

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

## V Pythone

`bind` je to, na čo sa skompiluje riadok značkovania ako `visible: view.value == 0`:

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

Skrytá vrstva je mimo vykresľovania aj mimo poradia tabulátora, takže klávesnica sa vždy dostane len k tej zobrazenej.

## Vlastnosti

Rozloženie nemá vlastné vlastnosti a pokyny `basis` a `grow` jeho potomkov sa ignorujú: vrstva nemá o aký podiel
žiadať. Každý viditeľný potomok dostane celý obdĺžnik rozloženia.

## Pozri tiež

- [`StackLayout` v referenčnej príručke knižnice](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), ktorý ukazuje po jednej stránke za kartami
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktívne hodnoty](../04-reactive.md)
