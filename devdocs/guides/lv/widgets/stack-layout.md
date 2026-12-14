<!-- source: 420e7b47ef62 -->
# StackLayout

Katrs bērns pār visu laukumu, viens virs otra. Bērnu secība nosaka, kā tie sakrājas: pirmais tiek zīmēts pirmais.
Pats tas neko nezīmē. Rādiet vienu slāni vienlaikus, piesaistot pārējo `visible`; šeit radiopogas izvēlas, kuru
sarakstu kaudze rāda.

![Dialogs ar divām radiopogām virs saraksta: kaudze rāda sarakstu, ko izvēlas pirmā poga](../../en/widgets/shots/stack-layout.svg)

## Iezīmēšanā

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

## Python kodā

`bind` ir tas, par ko kompilējas iezīmēšanas rinda, piemēram, `visible: view.value == 0`:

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

Paslēpts slānis ir ārpus zīmēšanas un ārpus tabulēšanas secības, tāpēc tastatūra jebkad sasniedz tikai redzamo.

## Īpašības

Izkārtojumam nav savu īpašību, un tā bērnu norādes `basis` un `grow` tiek ignorētas: slānim nav daļas, ko prasīt.
Katrs redzamais bērns saņem visu izkārtojuma taisnstūri.

## Skatīt arī

- [`StackLayout` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), kas rāda vienu lapu vienlaikus aiz cilnēm
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktīvas vērtības](../04-reactive.md)
