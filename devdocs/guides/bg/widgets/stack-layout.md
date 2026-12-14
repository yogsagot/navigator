<!-- source: 420e7b47ef62 -->
# StackLayout

Всеки дъщерен уиджет върху цялата площ, един върху друг. Редът на дъщерните уиджети определя как се наслагват:
първият се рисува пръв. Самата подредба не рисува нищо. Показвайте по един слой наведнъж, като обвържете `visible` на
останалите; тук радио бутоните избират кой списък показва стекът.

![Диалогов прозорец с два радио бутона над списък: стекът показва списъка, който избира първият бутон](../../en/widgets/shots/stack-layout.svg)

## В маркирането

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

## В Python

`bind` е това, в което се компилира ред от маркирането като `visible: view.value == 0`:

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

Скритият слой е извън рисуването и извън реда на Tab, така че клавиатурата винаги достига само до показания.

## Свойства

Подредбата няма собствени свойства, а подсказките за стила `basis` и `grow` на дъщерните ѝ уиджети се пренебрегват:
слоят няма дял, който да поиска. Всеки видим дъщерен уиджет получава целия правоъгълник на подредбата.

## Вижте също

- [`StackLayout` в справочника на библиотеката](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), който показва по една страница наведнъж зад раздели
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Реактивни стойности](../04-reactive.md)
