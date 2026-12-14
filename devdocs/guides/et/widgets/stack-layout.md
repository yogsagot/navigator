<!-- source: 420e7b47ef62 -->
# StackLayout

Iga laps üle kogu ala, üks teise peal. Laste järjekord on see, kuidas need virnas on: esimene joonistatakse esimesena.
Ise ei joonista see midagi. Näidake korraga üht kihti, sidudes teiste omaduse `visible`; siin valivad raadionupud,
millist loendit virn näitab.

![Dialoogiaken kahe raadionupuga loendi kohal: virn näitab loendit, mille valib esimene nupp](../../en/widgets/shots/stack-layout.svg)

## Märgistuses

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

## Pythonis

`bind` on see, milleks kompileeritakse märgistuse rida nagu `visible: view.value == 0`:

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

Peidetud kiht on joonistamisest ja tabulatsioonijärjestusest väljas, nii et klaviatuur jõuab alati ainult näidatavani.

## Omadused

Paigutusel pole oma omadusi, ja selle laste vihjeid `basis` ja `grow` eiratakse: kihil pole osa, mida küsida. Iga
nähtav laps saab paigutuse kogu ristküliku.

## Vaata ka

- [`StackLayout` teegi teatmikus](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), mis näitab kaartide taga korraga üht lehte
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktiivsed väärtused](../04-reactive.md)
