<!-- source: 420e7b47ef62 -->
# StackLayout

Çdo fëmijë mbi gjithë sipërfaqen, njëri mbi tjetrin. Radha e fëmijëve është mënyra si mbivendosen: i pari vizatohet i pari. Vetë nuk vizaton asgjë. Tregoni një shtresë në një kohë duke lidhur `visible` të të tjerave; këtu butonat radio zgjedhin cilën listë tregon pirgu.

![Një kuti dialogu me dy butona radio mbi një listë: pirgu tregon listën që zgjedh butoni i parë](../../en/widgets/shots/stack-layout.svg)

## Në shënjim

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

## Në Python

`bind` është ajo në të cilën kompilohet një rresht shënjimi si `visible: view.value == 0`:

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

Një shtresë e fshehur është jashtë vizatimit dhe jashtë radhës së Tab-it, kështu që tastiera arrin vetëm te ajo që tregohet.

## Vetitë

Paraqitja nuk ka veti të vetat, dhe udhëzimet `basis` dhe `grow` të fëmijëve të saj shpërfillen: një shtresë nuk ka pjesë për të kërkuar. Çdo fëmijë i dukshëm merr gjithë drejtkëndëshin e paraqitjes.

## Shihni edhe

- [`StackLayout` në referencën e bibliotekës](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), që tregon një faqe në një kohë pas skedave
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Vlerat reaktive](../04-reactive.md)
