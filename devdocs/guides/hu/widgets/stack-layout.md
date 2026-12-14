<!-- source: 420e7b47ef62 -->
# StackLayout

Minden gyermek a teljes területen, egyik a másikon. A gyermekek sorrendje adja a rétegezést: az elsőt rajzolja ki
először. Maga semmit sem rajzol. Egyszerre egy réteget mutasson úgy, hogy a többiek `visible`-jét köti; itt a
választógombok döntik el, melyik listát mutatja a halom.

![Egy párbeszédablak két választógombbal egy lista fölött: a halom azt a listát mutatja, amelyet az első gomb kiválaszt](../../en/widgets/shots/stack-layout.svg)

## A jelölőnyelvben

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

## Pythonban

A `bind` az, amivé egy olyan jelölési sor fordul, mint a `visible: view.value == 0`:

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

A rejtett réteg kimarad a rajzolásból és a tabulálási sorrendből, így a billentyűzet mindig csak a látható réteget
éri el.

## Tulajdonságok

Az elrendezésnek nincsenek saját tulajdonságai, a gyermekei `basis` és `grow` tippjeit pedig figyelmen kívül hagyja:
egy rétegnek nincs mit kérnie a helyből. Minden látható gyermek az elrendezés teljes téglalapját kapja.

## Lásd még

- [`StackLayout` a könyvtári referenciában](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), amely lapok mögött egyszerre egy oldalt mutat
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktív értékek](../04-reactive.md)
