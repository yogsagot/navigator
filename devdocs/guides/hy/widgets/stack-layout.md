<!-- source: 420e7b47ef62 -->
# StackLayout

Յուրաքանչյուր զավակ ամբողջ տարածքով մեկ, մեկը մյուսի վրա։ Զավակների կարգն է որոշում, թե ինչպես են դրանք դարսվում. առաջինը նկարվում է առաջինը։ Ինքն ոչինչ չի նկարում։ Միաժամանակ մեկ շերտ ցույց տվեք՝ մյուսների `visible`-ը կապելով. այստեղ ռադիո կոճակներն են ընտրում, թե որ ցուցակը ցույց տա կույտը։

![Երկխոսության պատուհան՝ երկու ռադիո կոճակով ցուցակի վերևում. կույտը ցույց է տալիս առաջին կոճակի ընտրած ցուցակը](../../en/widgets/shots/stack-layout.svg)

## Նշագրման մեջ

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

## Python-ում

`bind`-ն այն է, ինչին կոմպիլյացվում է նշագրման `visible: view.value == 0` տողը.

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

Թաքնված շերտը դուրս է նկարումից և անցման կարգից, այնպես որ ստեղնաշարը միշտ հասնում է միայն ցույց տրվածին։

## Հատկություններ

Դասավորությունը սեփական հատկություններ չունի, իսկ նրա զավակների `basis` և `grow` հուշումներն անտեսվում են. շերտը բաժին խնդրելու կարիք չունի։ Յուրաքանչյուր տեսանելի զավակ ստանում է դասավորության ամբողջ ուղղանկյունը։

## Տե՛ս նաև

- [`StackLayout` գրադարանի տեղեկատուում](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), որը միաժամանակ ցույց է տալիս մեկ էջ՝ ներդիրների հետևում
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Ռեակտիվ արժեքներ](../04-reactive.md)
