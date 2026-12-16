<!-- source: 420e7b47ef62 -->
# StackLayout

Haur guztiak eremu osoaren gainean, bata bestearen gainean. Haurren ordenak zehazten du nola pilatzen diren: lehena margotzen da lehenik. Berak ez du ezer margotzen. Erakutsi geruza bat aldi bakoitzean besteen `visible` lotuz; hemen aukera-botoiek hautatzen dute pilak zein zerrenda erakusten duen.

![Elkarrizketa-koadro bat bi aukera-botoirekin zerrenda baten gainean: pilak lehen botoiak hautatzen duen zerrenda erakusten du](../../en/widgets/shots/stack-layout.svg)

## Markaketan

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

## Pythonen

`bind` da `visible: view.value == 0` bezalako markaketa-lerro bat konpilatzean bihurtzen dena:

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

Ezkutatutako geruza bat margotzetik eta tabulazio-ordenatik kanpo dago, beraz teklatua erakusten den horretara baino ez da iristen.

## Propietateak

Antolamenduak ez du propietate propiorik, eta bere haurren `basis` eta `grow` aholkuak ez dira kontuan hartzen: geruza batek ez du zati bat eskatzeko. Ikusgai dagoen haur bakoitzari antolamenduaren laukizuzen osoa ematen zaio.

## Ikusi hauek ere

- [`StackLayout` liburutegiaren erreferentzian](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), orri bat aldi bakoitzean fitxen atzean erakusten duena
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Balio erreaktiboak](../04-reactive.md)
