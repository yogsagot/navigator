<!-- source: 150e2eb92d86 -->
# Spacer

Ҷои холӣ: виҷете, ки майдони худро бо заминаи худ пур мекунад ва бо дигар ҳеҷ чиз. Дар ҷойгиркунӣ он ҷои боқимондаро
мегирад ва ҳамсояҳояшро аз ҳам дур мекунад. Дар ин ҷо он *Help*-ро дар чапи қатори тугмаҳо ва *OK* ва *Cancel*-ро дар
рост нигоҳ медорад.

![Равзанаи гуфтугӯ, ки тугмаҳояш аз ҳам ҷудо меистанд: Help дар чап, OK ва Cancel дар рост](../../en/widgets/shots/spacer.svg)

## Дар нишонагузорӣ

Тугмаҳо паҳнои худро (`basis`) мехоҳанд ва ҳеҷ ҳиссае аз боқимонда намехоҳанд (`grow: 0`); ҷудокунанда ҳеҷ чиз
намегӯяд, бинобар ин калон мешавад.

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

## Дар Python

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

## Хосиятҳо

Хосиятҳои худ надорад. Он бо заминаи услуби ҳалшудаи худ кашида мешавад, бинобар ин қоидаи ҷадвали услубҳо ё
`inline_style` метавонад онро ранг кунад; дар ҷойгиркунӣ он ишораҳои `basis` ва `grow`-ро мегирад, ки ҳар фарзанд
мегирад (`grow` 1 аст, агар худаш дигар нагӯяд).

`Spacer` танҳо бо Python навишта шудааст: зерсинфи оддии `Widget` бо `render`, бе нимаи нишонагузорӣ. Он хурдтарин
мисоли компонентест, ки танҳо Python аст.

## Инчунин нигаред

- [`Spacer` дар маълумотномаи китобхона](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компонентҳо](../08-components.md)
