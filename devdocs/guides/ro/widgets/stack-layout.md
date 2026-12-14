<!-- source: 420e7b47ef62 -->
# StackLayout

Fiecare copil pe toată suprafața, unul peste altul. Ordinea copiilor este ordinea în care se suprapun: primul este desenat primul. Aranjarea (layout) însăși nu desenează nimic. Arătați câte un strat o dată legând `visible` al celorlalte; aici butoanele radio aleg ce listă arată stiva.

![O casetă de dialog cu două butoane radio deasupra unei liste: stiva arată lista aleasă de primul buton](../../en/widgets/shots/stack-layout.svg)

## În marcaj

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

## În Python

`bind` este ceea ce devine la compilare un rând de marcaj precum `visible: view.value == 0`:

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

Un strat ascuns este scos din desenare și din ordinea Tab, așa că tastatura ajunge doar la cel arătat.

## Proprietăți

Aranjarea nu are proprietăți proprii, iar indicațiile `basis` și `grow` ale copiilor sunt ignorate: un strat nu are o parte de cerut. Fiecărui copil vizibil i se dă întregul dreptunghi al aranjării.

## Vedeți și

- [`StackLayout` în referința bibliotecii](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), care arată câte o pagină o dată în spatele unor file
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Valori reactive](../04-reactive.md)
