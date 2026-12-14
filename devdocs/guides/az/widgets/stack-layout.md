<!-- source: 420e7b47ef62 -->
# StackLayout

Hər uşaq element bütün sahəni tutur, biri digərinin üstündə. Uşaq elementlərin sırası onların necə üst-üstə düşdüyüdür: birincisi əvvəl çəkilir. Özü heç nə çəkmir. Digərlərinin `visible`-ını bağlayaraq bir anda bir qat göstərin; burada radio düymələri stekin hansı siyahını göstərdiyini seçir.

![Siyahının üstündə iki radio düyməsi olan dialoq: stek birinci düymənin seçdiyi siyahını göstərir](../../en/widgets/shots/stack-layout.svg)

## Nişanlamada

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

`visible: view.value == 0` kimi nişanlama sətri `bind`-a kompilyasiya olunur:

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

Gizli qat çəkilmir və keçid sırasından kənardadır, ona görə klaviatura həmişə yalnız göstəriləninə çatır.

## Xassələr

Yerləşmənin öz xassələri yoxdur, uşaq elementlərinin `basis` və `grow` ipucları nəzərə alınmır: qatın istəyəcəyi payı yoxdur. Hər görünən uşaq elementə yerləşmənin bütün düzbucaqlısı verilir.

## Həmçinin baxın

- [`StackLayout` kitabxana arayışında](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), tabların arxasında bir anda bir səhifə göstərir
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktiv qiymətlər](../04-reactive.md)
