<!-- source: 420e7b47ef62 -->
# StackLayout

Секое дете преку целата површина, едно врз друго. Редоследот на децата е редоследот на редење: првото се црта прво.
Самиот не црта ништо. Прикажувајте по еден слој со врзување на `visible` на другите; тука радио копчињата бираат која
листа ја прикажува купот.

![Дијалог со две радио копчиња над листа: купот ја прикажува листата што ја избира првото копче](../../en/widgets/shots/stack-layout.svg)

## Во јазикот за означување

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

## Во Python

`bind` е она во што се преведува ред од јазикот за означување како `visible: view.value == 0`:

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

Скриениот слој е надвор од исцртувањето и надвор од редоследот со Tab, па тастатурата стигнува само до прикажаниот.

## Својства

Распоредот нема свои својства, а советите `basis` и `grow` на неговите деца се занемаруваат: слојот нема дел што би
го барал. Секое видливо дете го добива целиот правоаголник на распоредот.

## Видете исто така

- [`StackLayout` во референцата за библиотеката](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), кој прикажува по една страница зад јазичиња
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Реактивни вредности](../04-reactive.md)
