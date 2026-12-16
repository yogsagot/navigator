<!-- source: 420e7b47ef62 -->
# StackLayout

Her çaga bütin meýdanyň üstünde, biri beýlekisiniň üstünde. Çagalaryň tertibi olaryň nähili üst-üste
goýulýandygydyr: birinjisi ilki çyzylýar. Özi hiç zat çyzmaýar. Beýlekileriň `visible`-ini baglap, bir gezekde bir
gatlagy görkeziň; bu ýerde radio düwmeler üst-üste goýmanyň haýsy sanawy görkezýändigini saýlaýar.

![Sanawyň üstünde iki radio düwmeli dialog penjiresi: üst-üste goýma birinji düwmäniň saýlaýan sanawyny görkezýär](../../en/widgets/shots/stack-layout.svg)

## Belgilemede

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

## Python-da

`bind` `visible: view.value == 0` ýaly belgileme setiriniň kompilirlenýän zadydyr:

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

Gizlin gatlak çyzylmaýar we Tab tertibine girmeýär, şonuň üçin klawiatura diňe görkezilýänine ýetýär.

## Häsiýetler

Ýerleşişiň öz häsiýetleri ýok, çagalarynyň `basis` we `grow` maslahatlary bolsa hasaba alynmaýar: gatlagyň
soramaly paýy ýok. Her görünýän çaga ýerleşişiň bütin gönüburçlugy berilýär.

## Şeýle hem serediň

- [`StackLayout` kitaphana salgylanmasynda](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), bölümleriň arkasynda bir gezekde bir sahypa görkezýär
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktiw bahalar](../04-reactive.md)
