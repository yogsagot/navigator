<!-- source: 420e7b47ef62 -->
# StackLayout

Әр еншілес виджет бүкіл аумақты алады, бірі екіншісінің үстінде. Еншілес виджеттердің реті -- олардың қабаттасу реті:
біріншісі бірінші салынады. Өзі ештеңе салмайды. Бір уақытта бір қабатты көрсету үшін қалғандарының `visible`
қасиетін байлаңыз; мұнда ауыстырып-қосқыштар стек қай тізімді көрсететінін таңдайды.

![Тізімнің үстінде екі ауыстырып-қосқышы бар диалог терезесі: стек бірінші ауыстырып-қосқыш таңдаған тізімді көрсетеді](../../en/widgets/shots/stack-layout.svg)

## Белгілеуде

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

## Python-да

`bind` -- `visible: view.value == 0` сияқты белгілеу жолы компиляцияланатын нәрсе:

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

Жасырын қабат салудан да, Tab ретінен де тыс қалады, сондықтан пернетақта тек көрсетілгеніне ғана жетеді.

## Қасиеттер

Орналасудың өз қасиеттері жоқ, ал еншілес виджеттерінің `basis` және `grow` нұсқаулары еленбейді: қабаттың сұрайтын
үлесі жоқ. Әр көрінетін еншілес виджетке орналасудың бүкіл тіктөртбұрышы беріледі.

## Сондай-ақ қараңыз

- [`StackLayout` кітапхана анықтамалығында](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), ол қойындылардың артында бір уақытта бір бетті көрсетеді
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Реактивті мәндер](../04-reactive.md)
