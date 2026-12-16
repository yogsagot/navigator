<!-- source: 420e7b47ef62 -->
# StackLayout

Ҳар фарзанд тамоми майдонро мегирад, яке болои дигаре. Тартиби фарзандон тартиби қабатҳост: аввалин пеш аз ҳама
кашида мешавад. Худи он ҳеҷ чиз намекашад. Бо пайвастани `visible`-и дигарон дар як вақт танҳо як қабатро нишон
диҳед; дар ин ҷо тугмаҳои радио интихоб мекунанд, ки стек кадом рӯйхатро нишон диҳад.

![Равзанаи гуфтугӯ бо ду тугмаи радио болои рӯйхат: стек рӯйхатеро нишон медиҳад, ки тугмаи аввал интихоб мекунад](../../en/widgets/shots/stack-layout.svg)

## Дар нишонагузорӣ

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

## Дар Python

`bind` он аст, ки сатри нишонагузорӣ, ба монанди `visible: view.value == 0`, ба он табдил дода мешавад:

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

Қабати пинҳон на кашида мешавад ва на дар тартиби Tab аст, бинобар ин клавиатура ҳамеша танҳо ба қабати нишондодашуда
мерасад.

## Хосиятҳо

Ҷойгиркунӣ хосиятҳои худро надорад, ва ишораҳои `basis` ва `grow`-и фарзандонаш нодида гирифта мешаванд: қабат ҳиссае
барои талаб кардан надорад. Ба ҳар фарзанди намоён тамоми росткунҷаи ҷойгиркунӣ дода мешавад.

## Инчунин нигаред

- [`StackLayout` дар маълумотномаи китобхона](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), ки дар як вақт як саҳифаро паси варақаҳо нишон медиҳад
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Қиматҳои реактивӣ](../04-reactive.md)
