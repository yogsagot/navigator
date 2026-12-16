<!-- source: 420e7b47ef62 -->
# StackLayout

Öll börnin yfir allt svæðið, hvert ofan á öðru. Röð barnanna segir hvernig þeim er staflað: það fyrsta er teiknað
fyrst. Uppröðunin teiknar ekkert sjálf. Sýndu eitt lag í einu með því að binda `visible` hinna; hér velja
valhnapparnir hvaða lista staflinn sýnir.

![Svargluggi með tvo valhnappa yfir lista: staflinn sýnir listann sem fyrri hnappurinn velur](../../en/widgets/shots/stack-layout.svg)

## Í ívafi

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

## Í Python

`bind` er það sem lína í ívafi eins og `visible: view.value == 0` er þýdd í:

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

Falið lag er utan teikningarinnar og utan tab-raðarinnar, svo að lyklaborðið nær aðeins því sem er sýnt.

## Eiginleikar

Uppröðunin hefur enga eigin eiginleika, og vísbendingar barnanna `basis` og `grow` eru hunsaðar: lag á engan hlut að
biðja um. Hvert sýnilegt barn fær allan rétthyrning uppröðunarinnar.

## Sjá einnig

- [`StackLayout` í uppflettiriti forritasafns](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), sem sýnir eina síðu í einu bak við flipa
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Hvarfgjörn gildi](../04-reactive.md)
