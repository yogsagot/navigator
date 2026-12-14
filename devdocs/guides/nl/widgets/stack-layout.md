<!-- source: 420e7b47ef62 -->
# StackLayout

Elk kind over het hele gebied, het ene boven op het andere. De volgorde van de kinderen is hoe ze gestapeld worden:
het eerste wordt als eerste getekend. Zelf tekent het niets. Toon één laag tegelijk door de `visible` van de andere
te binden; hier kiezen de keuzerondjes welke lijst de stapel toont.

![Een dialoogvenster met twee keuzerondjes boven een lijst: de stapel toont de lijst die het eerste rondje kiest](../../en/widgets/shots/stack-layout.svg)

## In opmaak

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

`bind` is waartoe een opmaakregel zoals `visible: view.value == 0` gecompileerd wordt:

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

Een verborgen laag valt buiten het tekenen en buiten de tabvolgorde, zodat het toetsenbord alleen ooit de getoonde
bereikt.

## Eigenschappen

De lay-out heeft geen eigen eigenschappen, en de hints `basis` en `grow` van zijn kinderen worden genegeerd: een laag
heeft geen aandeel om te vragen. Elk zichtbaar kind krijgt de hele rechthoek van de lay-out.

## Zie ook

- [`StackLayout` in de bibliotheekreferentie](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), die één pagina tegelijk toont achter tabbladen
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reactieve waarden](../04-reactive.md)
