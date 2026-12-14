<!-- source: 420e7b47ef62 -->
# StackLayout

Усі дочірні віджети на всю площу, один над одним. Порядок дочірніх віджетів визначає, як вони складаються: перший малюється першим. Сам він нічого не малює. Показуйте по одному шару, прив'язуючи `visible` інших; тут перемикачі вибирають, який список показує стек.

![Діалог із двома перемикачами над списком: стек показує список, який вибирає перший перемикач](../../en/widgets/shots/stack-layout.svg)

## У розмітці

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

## У Python

`bind` — це те, у що компілюється рядок розмітки на кшталт `visible: view.value == 0`:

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

Прихований шар не малюється і не входить до порядку табуляції, тож клавіатура доходить лише до показаного.

## Властивості

Компонування не має власних властивостей, а підказки `basis` і `grow` його дочірніх віджетів ігноруються: шарові нема на яку частку претендувати. Кожен видимий дочірній віджет отримує весь прямокутник компонування.

## Див. також

- [`StackLayout` у довіднику бібліотеки](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), який показує по одній сторінці за вкладками
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Реактивні значення](../04-reactive.md)
