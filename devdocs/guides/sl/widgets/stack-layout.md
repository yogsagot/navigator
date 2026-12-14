<!-- source: 420e7b47ef62 -->
# StackLayout

Vsak otrok čez celotno območje, eden vrh drugega. Vrstni red otrok je vrstni red plasti: prvi se nariše prvi. Sama ne
riše ničesar. Naenkrat pokažite eno plast tako, da vežete `visible` ostalih; tukaj izbirna gumba izbereta, kateri
seznam kaže sklad.

![Pogovorno okno z dvema izbirnima gumboma nad seznamom: sklad kaže seznam, ki ga izbere prvi gumb](../../en/widgets/shots/stack-layout.svg)

## V oznakah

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

`bind` je tisto, v kar se prevede vrstica v oznakah, kot je `visible: view.value == 0`:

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

Skrita plast ni v izrisu in ni v vrstnem redu tipke Tab, zato tipkovnica vedno doseže le prikazano.

## Lastnosti

Postavitev nima lastnih lastnosti, namiga za postavitev `basis` in `grow` njenih otrok pa se prezreta: plast nima
deleža, ki bi ga zahtevala. Vsak vidni otrok dobi celoten pravokotnik postavitve.

## Glejte tudi

- [`StackLayout` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), ki kaže eno stran naenkrat za zavihki
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktivne vrednosti](../04-reactive.md)
