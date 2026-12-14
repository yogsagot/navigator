<!-- source: 420e7b47ef62 -->
# StackLayout

Свако дете преко целе површине, једно на другом. Редослед деце је редослед слагања: прво се прво исцртава. Сам
ништа не исцртава. Приказујте по један слој тако што ћете везати `visible` осталих; овде радио дугмад
бирају који списак слог приказује.

![Дијалог са два радио дугмета изнад списка: слог приказује списак који бира прво дугме](../../en/widgets/shots/stack-layout.svg)

## У означавању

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

## У Python-у

`bind` је оно у шта се преводи ред означавања као што је `visible: view.value == 0`:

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

Скривени слој је изван исцртавања и изван редоследа тастера Tab, па тастатура увек стиже само до приказаног.

## Својства

Распоред нема сопствених својстава, а наговештаји `basis` и `grow` његове деце се занемарују: слој нема удео који
би тражио. Свако видљиво дете добија цео правоугаоник распореда.

## Видети такође

- [`StackLayout` у референтном приручнику библиотеке](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), који приказује по једну страницу иза језичака
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Реактивне вредности](../04-reactive.md)
