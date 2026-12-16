<!-- source: 420e7b47ef62 -->
# StackLayout

Kotrs bārns par vysu laukumu, vīns viers ūtra. Bārnu seceiba ir tuo kraušonys seceiba: pyrmais teik zeimāts pyrmais. Pats jis nikuo nazeimej. Ruodit pa vīnam slāņam, pīsaistūt puorejūs `visible`; ite izlūsis pogys izavielej, kuru sarokstu ruoda kaudze.

![Dialogs ar divom izlūsis pogom viers saroksta: kaudze ruoda sarokstu, kuru izavielej pyrmuo poga](../../en/widgets/shots/stack-layout.svg)

## Īzeimēšonā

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

`bind` ir tys, par kū kompilej īzeimēšonys rindu, pīvadumam `visible: view.value == 0`:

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

Slāptais slāņs ir uorpus zeimēšonys i uorpus tabulacejis seceibys, tuopēc tastatura vysod sasnīdz viņ ruodeitū.

## Eipašeibys

Izkuortuojumam nav sovu eipašeibu, i juo bārnu stila mājīni `basis` i `grow` teik ignorāti: slāņam nav daļys, kuru prasēt. Kotram radzamam bārnam teik dūts vyss izkuortuojuma taisnstyurs.

## Verīs ari

- [`StackLayout` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), kurs ruoda pa vīnai lopai aiz šķierklem
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktivys vierteibys](../04-reactive.md)
