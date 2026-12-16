<!-- source: 150e2eb92d86 -->
# Spacer

Празен простор: виџет што својата површина ја пополнува со својата позадина и ништо друго. Во распоред го зема преостанатиот простор и ги турка соседите настрана. Тука го држи *Help* лево во редот копчиња, а *OK* и *Cancel* десно.

![Дијалог чии копчиња стојат раздвоени: Help лево, OK и Cancel десно](../../en/widgets/shots/spacer.svg)

## Во јазикот за означување

Копчињата ја бараат својата ширина (`basis`) и никаков дел од остатокот (`grow: 0`); пополнувачот не кажува ништо, па расте.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Во Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Својства

Нема свои. Се исцртува во позадината на својот разрешен стил, па правило од листот со стилови или `inline_style` може да го обои; во распоред ги прима советите `basis` и `grow` што ги прима секое дете (`grow` е 1, освен ако не е речено поинаку).

`Spacer` е напишан само во Python: обична подкласа на `Widget` со `render`, без половина со означување. Тоа е најмалиот пример за компонента што е само Python.

## Видете исто така

- [`Spacer` во референцата за библиотеката](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компоненти](../08-components.md)
