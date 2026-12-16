<!-- source: 420e7b47ef62 -->
# StackLayout

Ар бир бала бүт аянтты ээлейт, бири экинчисинин үстүндө. Балдардын тартиби алардын кантип үйүлөрүн аныктайт: биринчиси биринчи тартылат. Өзү эч нерсе тартпайт. Калгандарынын `visible` касиетин байланыштырып, бир убакта бир катмарды көрсөтүңүз; бул жерде өчүргүчтөр үймөк кайсы тизмени көрсөтөрүн тандайт.

![Тизменин үстүндө эки өчүргүч бар диалог: үймөк биринчи өчүргүч тандаган тизмени көрсөтөт](../../en/widgets/shots/stack-layout.svg)

## Белгилөөдө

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

## Python'до

`visible: view.value == 0` сыяктуу белгилөө сабы `bind` болуп компиляцияланат:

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

Жашырылган катмар тартууга да, Tab тартибине да кирбейт, ошондуктан клавиатура көрсөтүлгөнүнө гана жетет.

## Касиеттер

Жайгаштыруунун өз касиеттери жок, балдарынын `basis` жана `grow` кеңештери эске алынбайт: катмардын сураган үлүшү жок. Ар бир көрүнгөн балага жайгаштыруунун бүт тик бурчтугу берилет.

## Ошондой эле караңыз

- [`StackLayout` китепкананын маалымдамасында](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), ал өтмөктөрдүн артында бир убакта бир баракты көрсөтөт
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Реактивдүү маанилер](../04-reactive.md)
