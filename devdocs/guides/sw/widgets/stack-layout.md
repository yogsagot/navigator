<!-- source: 420e7b47ef62 -->
# StackLayout

Kila mtoto juu ya eneo lote, mmoja juu ya mwingine. Mpangilio wa watoto ndio jinsi wanavyopangwa juu ya kila mmoja: wa kwanza huchorwa kwanza. Haichori chochote yenyewe. Onyesha tabaka moja kwa wakati kwa kufunga `visible` ya mengine; hapa vitufe vya redio huchagua orodha ipi rundo huonyesha.

![Kisanduku cha mazungumzo chenye vitufe viwili vya redio juu ya orodha: rundo huonyesha orodha ambayo kitufe cha kwanza kinachagua](../../en/widgets/shots/stack-layout.svg)

## Katika markup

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

## Katika Python

`bind` ndicho mstari wa markup kama `visible: view.value == 0` hukusanywa kuwa:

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

Tabaka lililofichwa haliko katika uchoraji wala katika mpangilio wa Tab, kwa hiyo kibodi hufikia lile linaloonyeshwa tu.

## Sifa

Muundo (layout) huu hauna sifa zake wenyewe, na vidokezo vya muundo `basis` na `grow` vya watoto wake hupuuzwa: tabaka halina sehemu ya kuomba. Kila mtoto anayeonekana hupewa mstatili wote wa muundo.

## Tazama pia

- [`StackLayout` katika marejeo ya maktaba](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), inayoonyesha ukurasa mmoja kwa wakati nyuma ya vichupo
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Thamani tendaji](../04-reactive.md)
