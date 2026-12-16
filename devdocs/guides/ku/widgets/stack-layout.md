<!-- source: 420e7b47ef62 -->
# StackLayout

Her zarok li ser tevahiya qadê, yek li ser yê din. Rêza zarokan ew e ku ew çawa li ser hev tên danîn: yê yekem pêşî
tê xêz kirin. Ew bi xwe tiştekî xêz nake. Bi girêdana `visible`-a yên din, di carekê de tenê qatekê nîşan bide; li vir
bişkojkên radyoyê hildibijêrin ka stack kîjan lîsteyê nîşan dide.

![Diyalogek bi du bişkojkên radyoyê li ser lîsteyekê: stack ew lîsteyê nîşan dide ku bişkojka yekem hildibijêre](../../en/widgets/shots/stack-layout.svg)

## Di nîşankirinê de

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

## Di Python-ê de

`bind` ew e ku rêzeke nîşankirinê wek `visible: view.value == 0` jê re tê compile kirin:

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

Qateke veşartî ji xêzkirinê û ji rêza Tab-ê derketiye, ji ber vê yekê klavye her tenê digihîje ya ku tê nîşandan.

## Taybetmendî

Ev rêzkirin (layout) taybetmendiyên xwe tune ne, û şîretên `basis` û `grow` yên zarokên wê nayên hesibandin: qatekê
tu par tune ku bixwaze. Her zaroka xuya tevahiya çargoşeya rêzkirinê distîne.

## Binêre jî

- [`StackLayout` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), ku di carekê de rûpelekê li pişt tab-an nîşan dide
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Nirxên reaktîf](../04-reactive.md)
